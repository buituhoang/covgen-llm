"""Copy a fixed allowlist of measured artifacts for offline review, without API credentials."""

import argparse
import shutil
from pathlib import Path

from covgen.analysis import summarize
from covgen.io import digest, read_json, write_json


def export(root, destination, phase="pilot"):
    root, destination = Path(root).resolve(), Path(destination).resolve()
    if destination.exists():
        raise ValueError("choose a new evidence directory; existing evidence is never overwritten")
    if destination == root or root in destination.parents:
        raise ValueError("evidence destination must be outside the measured run root")
    # Validate compatibility before copying anything. Analysis never calls a provider.
    import tempfile
    with tempfile.TemporaryDirectory() as temporary:
        summarize(root, temporary, phase)
    paths = []
    for result_path in sorted(root.glob("*/seed-*/result.json")):
        result = read_json(result_path)
        if result.get("status") != "complete" or result.get("phase") != phase:
            continue
        run_dir = result_path.parent
        for pattern in ("result.json", "manifest.json", "history.json", "final_suite.json",
                        "round-*/prompt.txt", "round-*/request.json", "round-*/response.json",
                        "round-*/candidates.json", "round-*/validation.json",
                        "round-*/execution/execution.json", "round-*/execution/coverage.json",
                        "round-*/execution/test_generated.py", "round-*/execution/pytest.log",
                        "mutation/mutation.json"):
            paths.extend(run_dir.glob(pattern))
    # Only whitelisted run files; never traverse metadata paths, .env or API headers.
    for path in paths:
        if path.is_symlink() or root not in path.resolve().parents:
            raise ValueError("evidence paths must stay inside the measured root without symlinks")
    files = {}
    for path in sorted(set(paths)):
        relative = path.relative_to(root)
        target = destination / relative
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(path, target)
        files[str(relative)] = digest(target)
    write_json(destination / "evidence_manifest.json", {
        "phase": phase, "files": files,
        "scope": "Measured normalized responses, suites, execution/coverage and mutation summaries. "
                 "Reaggregation is supported. Provider raw responses, ledger, HTML and per-mutant logs "
                 "are not included; this is not a full experiment archive."})
    summarize(destination, destination / "analysis", phase)
    return len(files)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--out", required=True)
    parser.add_argument("--phase", choices=["pilot", "formal"], default="pilot")
    args = parser.parse_args()
    print(f"Exported {export(args.input, args.out, args.phase)} measured evidence files")


if __name__ == "__main__":
    main()
