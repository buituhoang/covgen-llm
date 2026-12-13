"""Audit non-equivalence of surviving mutants; never add these to P1 or LLM prompts."""

import argparse
from pathlib import Path

from covgen.cases import validate_batch
from covgen.io import ROOT, SUBJECT, digest, read_json, write_json
from covgen.mutation import generate_mutants
from covgen.runner import run_suite


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="artifacts/survivor-review")
    args = parser.parse_args()
    destination = Path(args.out).resolve()
    witnesses = read_json(ROOT / "data/survivor_witnesses.json")
    cases = [w["case"] for w in witnesses]
    accepted, decisions = validate_batch(cases)
    if len(accepted) != len(cases):
        raise ValueError(f"invalid witness assertions: {decisions}")
    baseline = run_suite(cases, destination / "original")
    if baseline["status"] != "passed":
        raise ValueError("original subject failed a witness assertion")
    mutants = {m["id"]: m for m in generate_mutants(SUBJECT.read_text(encoding="utf-8"))}
    evidence = []
    for witness in witnesses:
        for mutant_id in witness["mutant_ids"]:
            mutant = mutants[mutant_id]
            source_path = destination / mutant_id / "subject.py"
            source_path.parent.mkdir(parents=True, exist_ok=True)
            source_path.write_text(mutant["source"], encoding="utf-8")
            result = run_suite([witness["case"]], source_path.parent, target=source_path, measure=False)
            if result.get("exit_code") != 1:
                raise ValueError(f"witness did not distinguish mutant {mutant_id}")
            evidence.append({"mutant_id": mutant_id, "case": witness["case"],
                             "original_passed": True, "mutant_failed": True})
    write_json(destination / "evidence.json", {"source_sha256": digest(SUBJECT), "evidence": evidence})
    print(f"Verified {len(evidence)} non-equivalent mutants with {len(cases)} witness cases")


if __name__ == "__main__":
    main()
