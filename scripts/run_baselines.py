"""Run actual non-LLM pilot baselines. No synthetic LLM measurements are created."""

import argparse
import subprocess
import sys
from pathlib import Path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="artifacts/pilot")
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--count", type=int, default=100)
    parser.add_argument("--mutation", action="store_true")
    args = parser.parse_args()
    if args.runs < 1 or args.count < 1:
        parser.error("runs and count must be positive")
    for method, seeds in (("manual", [0]), ("random", range(args.runs))):
        for seed in seeds:
            command = [sys.executable, "-m", "covgen.cli", "run", "--method", method,
                       "--seed", str(seed), "--out", args.out, "--random-count", str(args.count)]
            if args.mutation:
                command.append("--mutation")
            subprocess.run(command, check=True)
    subprocess.run([sys.executable, "-m", "covgen.cli", "summarize", "--input", args.out,
                    "--out", str(Path(args.out) / "analysis")], check=True)


if __name__ == "__main__":
    main()
