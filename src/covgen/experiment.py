import importlib.metadata
import platform
import sys
import time
from pathlib import Path

from covgen.api import BudgetExhausted, fetch_response, load_config
from covgen.cases import validate_batch
from covgen.generators import random_cases
from covgen.io import ROOT, digest, read_json, write_json
from covgen.llm import AwaitingResponse, build_prompt, obtain_response
from covgen.mutation import evaluate
from covgen.runner import run_suite


def snapshot():
    inputs = sorted((ROOT / "src/covgen").glob("*.py"))
    inputs += sorted((ROOT / "prompts").glob("*.txt"))
    inputs += sorted((ROOT / "scripts").glob("*.py"))
    inputs += [ROOT / "data/manual.json", ROOT / "data/manual_provenance.json",
               ROOT / "docs/SUBJECT_SPEC.md", ROOT / "pyproject.toml", ROOT / "requirements.lock",
               ROOT / "experiments/mutation_review.json", ROOT / "experiments/pilot-v2.json",
               ROOT / "experiments/formal-v2.draft.json"]
    return {"files": {str(p.relative_to(ROOT)): digest(p) for p in inputs},
            "environment": {"python": sys.version, "platform": platform.platform(),
                            "pytest": importlib.metadata.version("pytest"),
                            "coverage": importlib.metadata.version("coverage")}}


def _sum_known(metadata, field):
    values = [m.get(field) for m in metadata]
    return sum(values) if values and all(v is not None for v in values) else None


def run(args):
    config = {key: getattr(args, key) for key in (
        "method", "seed", "phase", "random_count", "case_limit", "max_rounds",
        "target", "patience", "timeout", "mutation", "fixed_rounds", "spec_mode")}
    config["responses"] = str(Path(args.responses).resolve()) if args.responses else None
    config["mutation_review_sha256"] = digest(args.review) if args.review else None
    config["backend"] = args.backend
    api_config = load_config(args.api_config) if args.backend == "api" else None
    config["api"] = api_config
    api_ledger = Path(args.api_ledger or (Path(args.out) / "api-usage.json")).resolve()
    config["api_ledger"] = str(api_ledger) if api_config else None
    revision = snapshot()
    if args.phase == "formal":
        if not args.lock or read_json(args.lock) != revision:
            raise ValueError("formal runs require --lock matching the current source/environment snapshot")
    destination = Path(args.out).resolve() / args.method / f"seed-{args.seed}"
    destination.mkdir(parents=True, exist_ok=True)
    manifest = {"config": config, "revision": revision}
    manifest_path = destination / "manifest.json"
    if manifest_path.exists() and read_json(manifest_path) != manifest:
        raise ValueError("run directory contains different configuration/source; choose another --out")
    write_json(manifest_path, manifest)
    if (destination / "result.json").exists():
        return read_json(destination / "result.json")

    cases, history, metadata, decisions_all = [], [], [], []
    validation_time = 0.0
    metrics = None
    stagnant = 0
    start = time.perf_counter()
    iterative = args.method in ("guided", "unguided")
    total_rounds = 1 + args.max_rounds if iterative else 1
    stop_reason = "round_budget" if iterative else "direct_generation"
    for round_index in range(total_rounds):
        round_dir = destination / f"round-{round_index}"
        round_dir.mkdir(parents=True, exist_ok=True)
        if args.method in ("direct", "guided", "unguided"):
            if not args.responses:
                raise ValueError("LLM methods require --responses directory")
            prompt = build_prompt(args.seed, args.case_limit, round_index,
                                  metrics if args.method == "guided" else None, cases,
                                  history[-1]["validation"] if history else [], args.spec_mode)
            # Share only the initial response; continuation prompts differ by strategy.
            response_dir = Path(args.responses)
            if args.method == "unguided" and round_index > 0:
                response_dir /= "unguided"
            try:
                if api_config:
                    # Export prompt before any paid request, including budget stops.
                    (round_dir / "prompt.txt").write_text(prompt, encoding="utf-8")
                    fetch_response(prompt, response_dir, round_index, api_config, api_ledger)
                candidates, generation = obtain_response(prompt, response_dir, round_index, round_dir)
            except (AwaitingResponse, BudgetExhausted) as exc:
                state = {"status": "budget_exhausted" if isinstance(exc, BudgetExhausted) else "awaiting_response",
                         "message": str(exc),
                         "round": round_index, "completed_rounds": history}
                write_json(destination / "state.json", state)
                return state
            if not isinstance(candidates, list):
                raise ValueError("LLM cases must be an array")
            if len(candidates) > args.case_limit:
                raise ValueError("LLM returned more cases than the declared per-round limit")
            if args.phase == "formal" and generation["origin"] != "llm":
                raise ValueError("pipeline_test responses cannot enter formal LLM experiments")
            if metadata and any(generation.get(k) != metadata[0].get(k)
                                for k in ("origin", "model", "resolved_model", "model_config")):
                raise ValueError("model, model_config and data origin must remain fixed across rounds")
        elif args.method == "manual":
            candidates = read_json(ROOT / "data/manual.json")
            provenance = read_json(ROOT / "data/manual_provenance.json")
            if args.phase == "formal" and not provenance.get("reviewed_by"):
                raise ValueError("formal manual baseline requires actual human review recorded in manual_provenance.json")
            generation = {"origin": provenance["origin"], "provenance": provenance,
                          "generation_time_s": provenance.get("design_time_s"), "cost_usd": 0}
        else:
            generation_start = time.perf_counter()
            candidates = list(random_cases(args.seed, args.random_count))
            generation = {"origin": "random_with_reference_oracle",
                          "generation_time_s": time.perf_counter() - generation_start,
                          "cost_usd": 0}
        metadata.append(generation)
        validation_start = time.perf_counter()
        accepted, decisions = validate_batch(candidates, cases)
        validation_time += time.perf_counter() - validation_start
        decisions_all.extend(decisions)
        write_json(round_dir / "candidates.json", candidates)
        write_json(round_dir / "validation.json", decisions)
        cases.extend(accepted)
        previous = metrics["branch_coverage"] if metrics else 0.0
        metrics = run_suite(cases, round_dir / "execution", timeout=args.timeout)
        if metrics["status"] != "passed":
            state = {"status": "execution_failed", "round": round_index, "metrics": metrics}
            write_json(destination / "state.json", state)
            raise ValueError(f"original suite failed: inspect {round_dir / 'execution/pytest.log'}")
        history.append({"round": round_index, "new_cases": len(accepted), "total_cases": len(cases),
                        "metrics": metrics, "generation": generation, "validation": decisions})
        write_json(destination / "history.json", history)
        if args.method == "guided" and not args.fixed_rounds:
            if metrics["branch_coverage"] >= args.target:
                stop_reason = "coverage_target"
                break
            if round_index > 0:
                stagnant = stagnant + 1 if metrics["branch_coverage"] <= previous else 0
                if stagnant >= args.patience:
                    stop_reason = "no_improvement"
                    break

    mutation = evaluate(cases, metrics, destination / "mutation", args.timeout, args.review) if args.mutation else None
    statuses = {status: sum(d["status"] == status for d in decisions_all)
                for status in ("accepted", "duplicate", "schema_error", "oracle_mismatch")}
    result = {"status": "complete", "phase": args.phase, "method": args.method, "seed": args.seed,
              "origins": sorted({m["origin"] for m in metadata}), "model_metadata": metadata,
              "test_count": len(cases), "candidate_count": len(decisions_all),
              "validation_counts": statuses, "rounds": len(history), "stop_reason": stop_reason,
              "statement_coverage": metrics["statement_coverage"],
              "branch_coverage": metrics["branch_coverage"],
              "function_coverage": metrics["function_coverage"],
              "missing_branches": metrics["missing_branches"],
              "generation_time_s": _sum_known(metadata, "generation_time_s"),
              "final_execution_time_s": metrics["execution_time_s"],
              "total_execution_time_s": sum(h["metrics"]["execution_time_s"] for h in history),
              "validation_time_s": validation_time,
              "controller_time_s": time.perf_counter() - start,
              "input_tokens": _sum_known(metadata, "input_tokens"),
              "output_tokens": _sum_known(metadata, "output_tokens"),
              "cost_usd": _sum_known(metadata, "cost_usd"),
              "estimated_cost_usd": _sum_known(metadata, "estimated_cost_usd"),
              "mutation_score_conservative": mutation["mutation_score_conservative"] if mutation else None,
              "mutation_counts": mutation["counts"] if mutation else None,
              "revision": revision}
    write_json(destination / "final_suite.json", cases)
    write_json(destination / "result.json", result)
    write_json(destination / "state.json", {"status": "complete"})
    return result
