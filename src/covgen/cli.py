import argparse
import json
import sys

from covgen.analysis import summarize
from covgen.experiment import run, snapshot
from covgen.io import SUBJECT, digest, write_json
from covgen.mutation import generate_mutants


def positive(value):
    number = int(value)
    if number < 1:
        raise argparse.ArgumentTypeError("must be positive")
    return number


def nonnegative(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be nonnegative")
    return number


def parser():
    root = argparse.ArgumentParser(prog="covgen")
    commands = root.add_subparsers(dest="command", required=True)
    experiment = commands.add_parser("run", help="Run a baseline or resume LLM file exchange")
    experiment.add_argument("--method", choices=["manual", "random", "direct", "guided", "unguided"], required=True)
    experiment.add_argument("--out", default="artifacts/pilot")
    experiment.add_argument("--seed", type=nonnegative, default=0)
    experiment.add_argument("--phase", choices=["pilot", "formal"], default="pilot")
    experiment.add_argument("--lock")
    experiment.add_argument("--responses")
    experiment.add_argument("--backend", choices=["file", "api"], default="file")
    experiment.add_argument("--api-config", help="JSON provider/model config; credentials come from environment")
    experiment.add_argument("--api-ledger", help="Shared request ledger (default: OUT/api-usage.json)")
    experiment.add_argument("--random-count", type=positive, default=100)
    experiment.add_argument("--case-limit", type=positive, default=30)
    experiment.add_argument("--max-rounds", type=nonnegative, default=5)
    experiment.add_argument("--fixed-rounds", action="store_true",
                            help="Disable guided early stops for a fixed-budget feedback ablation")
    experiment.add_argument("--spec-mode", choices=["full", "contract"], default="full")
    experiment.add_argument("--target", type=float, default=95)
    experiment.add_argument("--patience", type=positive, default=2)
    experiment.add_argument("--timeout", type=positive, default=30)
    experiment.add_argument("--mutation", action="store_true")
    experiment.add_argument("--review", help="JSON containing reviewed equivalent IDs and rationales")
    aggregate = commands.add_parser("summarize")
    aggregate.add_argument("--input", default="artifacts/pilot")
    aggregate.add_argument("--out", default="artifacts/analysis")
    aggregate.add_argument("--phase", choices=["pilot", "formal"], default="pilot")
    freeze = commands.add_parser("freeze", help="Snapshot source and environment after human review/pilot")
    freeze.add_argument("--out", default="experiments/lock.json")
    review = commands.add_parser("review-template")
    review.add_argument("--out", default="artifacts/mutation-review.json")
    return root


def main(argv=None):
    root = parser()
    args = root.parse_args(argv)
    try:
        if args.command == "run":
            if not 0 <= args.target <= 100:
                raise ValueError("coverage target must be within 0..100")
            if args.backend == "api" and (args.method not in ("direct", "guided", "unguided") or not args.api_config):
                raise ValueError("API backend requires an LLM method and --api-config")
            if args.backend == "file" and (args.api_config or args.api_ledger):
                raise ValueError("--api-config/--api-ledger require --backend api")
            result = run(args)
            # Keep full raw metrics in artifacts instead of flooding the terminal.
            print(json.dumps({k: result[k] for k in (
                "status", "message", "method", "seed", "test_count", "branch_coverage",
                "mutation_score_conservative") if k in result}, ensure_ascii=False, indent=2))
        elif args.command == "summarize":
            result = summarize(args.input, args.out, args.phase)
            print(f"Summarized {len(result)} methods into {args.out}")
        elif args.command == "freeze":
            write_json(args.out, snapshot())
            print(f"Snapshot written to {args.out}; this is not a substitute for human review")
        else:
            mutants = generate_mutants(SUBJECT.read_text(encoding="utf-8"))
            write_json(args.out, {"source_sha256": digest(SUBJECT), "equivalent": {},
                                  "catalog": [{k: v for k, v in m.items() if k != "source"} for m in mutants]})
            print(f"Review template with {len(mutants)} mutants written to {args.out}")
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(f"covgen: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
