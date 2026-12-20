"""Aggregate compatible completed runs; unknown values remain blank, never zero."""

import csv
import json
import statistics
from collections import defaultdict
from pathlib import Path

from covgen.io import digest, read_json, write_json
from covgen.statistics import compare_runs


METRICS = ["test_count", "statement_coverage", "branch_coverage", "function_coverage",
           "mutation_score_conservative", "generation_time_s", "final_execution_time_s",
           "total_execution_time_s", "cost_usd", "estimated_cost_usd", "input_tokens", "output_tokens",
           "candidate_count", "rounds", "validation_time_s"]


def _write_csv(path, fields, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def _mutation_artifacts(root, results):
    """Check the measured catalog and equivalence policy, independent of today's source."""
    artifacts, policies = {}, set()
    for result in results:
        if result.get("mutation_score_conservative") is None:
            continue
        key = (result["method"], result["seed"])
        artifact = read_json(root / key[0] / f"seed-{key[1]}" / "mutation/mutation.json")
        catalog = [{k: row.get(k) for k in ("id", "line", "operator", "original", "replacement")}
                   for row in artifact["mutants"]]
        equivalents = sorted(row["id"] for row in artifact["mutants"] if row["status"] == "equivalent")
        invalid = sorted(row["id"] for row in artifact["mutants"] if row["status"] == "invalid")
        policies.add(json.dumps([artifact["source_sha256"], sorted(catalog, key=lambda r: r["id"]),
                                 equivalents, invalid, artifact["score_policy"]], sort_keys=True))
        artifacts[key] = artifact
    if len(policies) > 1:
        raise ValueError("cannot compare different mutant catalogs or equivalence/score policies")
    return artifacts


def _round_rows(root, results):
    rows = []
    for result in results:
        run_dir = root / result["method"] / f"seed-{result['seed']}"
        previous_missing = None
        for item in read_json(run_dir / "history.json"):
            metrics = item["metrics"]
            missing = {tuple(arc) for arc in metrics["missing_branches"]}
            covered = sorted(previous_missing - missing) if previous_missing is not None else None
            rows.append({"method": result["method"], "seed": result["seed"], "round": item["round"],
                         "new_cases": item["new_cases"], "total_cases": item["total_cases"],
                         **{k: metrics.get(k) for k in
                            ("statement_coverage", "branch_coverage", "function_coverage", "execution_time_s")},
                         "newly_covered_branches": json.dumps(covered) if covered is not None else None,
                         "missing_branches": json.dumps(sorted(missing))})
            previous_missing = missing
    return rows


def summarize(root, destination, phase):
    root, destination = Path(root).resolve(), Path(destination).resolve()
    results = [read_json(p) for p in sorted(root.glob("*/seed-*/result.json"))]
    results = [r for r in results if r.get("status") == "complete" and r["phase"] == phase]
    if not results:
        raise ValueError(f"no completed {phase} runs under {root}")
    revisions = {json.dumps(r["revision"], sort_keys=True) for r in results}
    if len(revisions) != 1:
        raise ValueError("cannot aggregate different source/environment revisions")
    if any("pipeline_test" in r["origins"] for r in results):
        raise ValueError("pipeline-test fixtures cannot enter research comparison tables")
    grouped = defaultdict(list)
    for result in results:
        grouped[result["method"]].append(result)
    # A method's seeds are replicates only when budgets and model settings match.
    for method, runs in grouped.items():
        configs, models = set(), set()
        for result in runs:
            manifest = read_json(root / method / f"seed-{result['seed']}" / "manifest.json")
            config = {k: v for k, v in manifest["config"].items() if k not in ("seed", "responses")}
            configs.add(json.dumps(config, sort_keys=True))
            models.add(json.dumps([{k: m.get(k) for k in ("model", "resolved_model", "model_config")}
                                   for m in result["model_metadata"][:1]], sort_keys=True))
        if len(configs) != 1 or len(models) != 1:
            raise ValueError(f"cannot aggregate {method} runs with different budgets or model settings")
    mutations = _mutation_artifacts(root, results)
    round_rows = _round_rows(root, results)
    summary = {}
    for method, runs in grouped.items():
        summary[method] = {"run_count": len(runs)}
        for metric in METRICS:
            values = [r[metric] for r in runs if r.get(metric) is not None]
            summary[method][metric] = {
                "known_count": len(values),
                "mean": statistics.mean(values) if values else None,
                "median": statistics.median(values) if values else None,
                "stdev": statistics.stdev(values) if len(values) > 1 else None,
            }
    direct = {r["seed"]: r for r in grouped.get("direct", [])}
    pairs = []
    for guided in grouped.get("guided", []):
        if guided["seed"] in direct:
            base = direct[guided["seed"]]
            base_dir = root / "direct" / f"seed-{guided['seed']}" / "round-0"
            guided_dir = root / "guided" / f"seed-{guided['seed']}" / "round-0"
            if read_json(base_dir / "response.json") != read_json(guided_dir / "response.json"):
                raise ValueError("paired direct/guided runs have different initial responses")
            base_mutation = mutations.get(("direct", guided["seed"]))
            guided_mutation = mutations.get(("guided", guided["seed"]))
            added, lost = None, None
            if base_mutation is not None and guided_mutation is not None:
                base_kills = {m["id"] for m in base_mutation["mutants"] if m["status"] == "killed"}
                guided_kills = {m["id"] for m in guided_mutation["mutants"] if m["status"] == "killed"}
                added, lost = sorted(guided_kills - base_kills), sorted(base_kills - guided_kills)
            pairs.append({"seed": guided["seed"], "additional_killed_mutants": added,
                          "lost_killed_mutants": lost, **{
                metric + "_delta": guided[metric] - base[metric]
                if guided.get(metric) is not None and base.get(metric) is not None else None
                for metric in ("branch_coverage", "statement_coverage", "mutation_score_conservative")}})
    controls = {r["seed"]: r for r in grouped.get("unguided", [])}
    control_pairs = []
    for guided in grouped.get("guided", []):
        control = controls.get(guided["seed"])
        if control is None:
            continue
        guided_dir = root / "guided" / f"seed-{guided['seed']}"
        control_dir = root / "unguided" / f"seed-{guided['seed']}"
        guided_config = read_json(guided_dir / "manifest.json")["config"]
        control_config = read_json(control_dir / "manifest.json")["config"]
        keys = ("case_limit", "max_rounds", "spec_mode", "fixed_rounds", "backend", "api", "timeout")
        if (not guided_config.get("fixed_rounds") or not control_config.get("fixed_rounds") or
                any(guided_config.get(k) != control_config.get(k) for k in keys) or
                guided.get("rounds") != control.get("rounds")):
            raise ValueError("guided/unguided ablation requires matching fixed round budgets and configuration")
        if read_json(guided_dir / "round-0/response.json") != read_json(control_dir / "round-0/response.json"):
            raise ValueError("guided/unguided ablation requires the same initial response")
        control_pairs.append({"seed": guided["seed"], **{
            metric + "_delta": guided[metric] - control[metric]
            if guided.get(metric) is not None and control.get(metric) is not None else None
            for metric in ("branch_coverage", "statement_coverage", "mutation_score_conservative")}})
    statistics_result = compare_runs(grouped, {"guided_minus_direct": pairs,
                                              "guided_minus_unguided": control_pairs})
    # Validate all inputs before creating any comparison output.
    destination.mkdir(parents=True, exist_ok=True)
    fields = ["method", "seed", "phase"] + METRICS
    _write_csv(destination / "runs.csv", fields,
               [{key: result.get(key) for key in fields} for result in results])
    _write_csv(destination / "rounds.csv",
               ["method", "seed", "round", "new_cases", "total_cases", "statement_coverage",
                "branch_coverage", "function_coverage", "execution_time_s",
                "newly_covered_branches", "missing_branches"], round_rows)
    validation_rows = []
    for result in results:
        total = result.get("candidate_count")
        for status, count in result.get("validation_counts", {}).items():
            validation_rows.append({"method": result["method"], "seed": result["seed"],
                                    "status": status, "count": count,
                                    "candidate_count": total,
                                    "rate_percent": 100 * count / total if total else None})
    _write_csv(destination / "validation.csv",
               ["method", "seed", "status", "count", "candidate_count", "rate_percent"], validation_rows)
    mutation_rows = []
    for (method, seed), artifact in mutations.items():
        for mutant in artifact["mutants"]:
            mutation_rows.append({"method": method, "seed": seed,
                                  **{k: mutant.get(k) for k in ("id", "line", "operator", "status")},
                                  "killing_tests": json.dumps(mutant.get("killing_tests", []))})
    _write_csv(destination / "mutants.csv",
               ["method", "seed", "id", "line", "operator", "status", "killing_tests"], mutation_rows)
    write_json(destination / "summary.json", {"phase": phase, "methods": summary,
                                              "paired_deltas": pairs, "revision": results[0]["revision"],
                                              "control_paired_deltas": control_pairs,
                                              "analysis_sha256": digest(__file__),
                                              "statistics_sha256": digest(Path(__file__).with_name("statistics.py"))})
    write_json(destination / "statistics.json", {"phase": phase, **statistics_result})
    lines = [f"# Comparison ({phase})", "", "Actual measured runs only; missing values mean unknown/not measured.",
             "Manual is currently an assistant-authored draft, not an independently authored human baseline.", "",
             "| Method | n | Tests (mean) | SC % | BC % | FC % | Mutation conservative % |",
             "|---|---:|---:|---:|---:|---:|---:|"]
    for method, row in summary.items():
        def fmt(metric):
            value = row[metric]["mean"]
            return f"{value:.2f}" if value is not None else "—"
        lines.append(f"| {method} | {row['run_count']} | " + " | ".join(fmt(m) for m in METRICS[:5]) + " |")
    lines += ["", "Mutation score includes unreviewed possible equivalents in its denominator; "
              "it is a conservative estimate pending equivalence review.", "",
              "Evidence: runs.csv (counts, timing, tokens and cost), validation.csv (candidate decisions), "
              "rounds.csv (coverage trajectory and newly covered arcs), mutants.csv (states and killing tests).",
              "Paired deltas and added/lost mutant kills are in summary.json; null means unmeasured.",
              "Round coverage identifies arcs gained by the cumulative suite, not causal attribution to one test. "
              "Mutation is measured only on final suites, not on every feedback round.",
              "P3/P4 reuse their initial response: per-strategy token/cost totals must not be summed as actual billing. "
              "Estimated cost is separate from unknown actual cost.", ""]
    lines += ["statistics.json contains paired bootstrap intervals and exact signed-rank sign permutations "
              "for matched LLM strategies; Direct/Random uses independent resampling and label permutation. "
              "Fewer than two samples leaves inference null. Raw and Holm-adjusted p-values are separate. "
              "Pilot inference remains exploratory; intervals may degenerate at a coverage ceiling.", ""]
    (destination / "comparison.md").write_text("\n".join(lines), encoding="utf-8")
    _write_svg(results, destination / "coverage.svg")
    return summary


def _write_svg(results, path):
    # Standalone SVG: no plotting dependencies; labels are fixed method identifiers.
    rows = defaultdict(list)
    for result in results:
        rows[result["method"]].append(result["branch_coverage"])
    height = 70 + 55 * len(rows)
    parts = [f'<svg xmlns="http://www.w3.org/2000/svg" width="700" height="{height}" viewBox="0 0 700 {height}">',
             '<rect width="100%" height="100%" fill="white"/>',
             '<text x="20" y="25" font-family="sans-serif" font-size="18">Branch coverage (mean, %)</text>']
    for index, (method, values) in enumerate(sorted(rows.items())):
        y = 55 + index * 55
        mean = statistics.mean(values)
        parts.extend([f'<text x="20" y="{y+20}" font-family="sans-serif">{method}</text>',
                      f'<rect x="120" y="{y}" width="{mean*4.8:.2f}" height="28" fill="#2879ad"/>',
                      f'<text x="{130+mean*4.8:.2f}" y="{y+20}" font-family="sans-serif">{mean:.2f}</text>'])
    parts.append("</svg>")
    path.write_text("\n".join(parts), encoding="utf-8")
