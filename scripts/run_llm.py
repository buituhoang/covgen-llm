"""Export/resume P3 and P4 for each replicate using real response files."""

import argparse
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="artifacts/pilot")
    parser.add_argument("--responses", default="responses")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--mutation", action="store_true")
    parser.add_argument("--backend", choices=["file", "api"], default="file")
    parser.add_argument("--api-config")
    parser.add_argument("--api-ledger")
    parser.add_argument("--case-limit", type=int, default=30)
    parser.add_argument("--max-rounds", type=int, default=5)
    parser.add_argument("--target", type=float, default=95)
    args = parser.parse_args()
    if args.runs < 1:
        parser.error("runs must be positive")
    if args.backend == "api" and not args.api_config:
        parser.error("API mode requires --api-config")
    if args.backend == "file" and (args.api_config or args.api_ledger):
        parser.error("API options require --backend api")
    for seed in range(args.runs):
        for method in ("direct", "guided"):
            command = [sys.executable, "-m", "covgen.cli", "run", "--method", method,
                       "--seed", str(seed), "--out", args.out,
                       "--responses", str(Path(args.responses) / f"seed-{seed}"),
                       "--backend", args.backend, "--case-limit", str(args.case_limit),
                       "--max-rounds", str(args.max_rounds), "--target", str(args.target)]
            if args.api_config:
                command.extend(["--api-config", args.api_config])
            if args.api_ledger:
                command.extend(["--api-ledger", args.api_ledger])
            if args.mutation:
                command.append("--mutation")
            subprocess.run(command, check=True)
    print("File mode pauses on missing responses; API mode pauses when its shared max_calls is reached.")


if __name__ == "__main__":
    main()
