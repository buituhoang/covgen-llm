"""Synthetic aggregation fixtures stay in tmp_path; no provider is called."""

import csv
import shutil

import pytest

from covgen.analysis import summarize
from covgen.io import read_json, write_json


def _fixture(root, method, *, mutation=True):
    directory = root / method / "seed-0"
    guided = method == "guided"
    result = {
        "method": method, "seed": 0, "phase": "pilot", "status": "complete",
        "revision": {"files": {"subject.py": "fixture"}}, "origins": ["llm"],
        "model_metadata": [{"model": "synthetic-analysis-fixture"}],
        "test_count": 2 if guided else 1, "candidate_count": 4 if guided else 2,
        "validation_counts": {"accepted": 2 if guided else 1, "oracle_mismatch": 1,
                              "duplicate": 1 if guided else 0},
        "statement_coverage": 100 if guided else 50,
        "branch_coverage": 100 if guided else 50, "function_coverage": 100,
        "mutation_score_conservative": (100 if guided else 50) if mutation else None,
        "cost_usd": None, "estimated_cost_usd": 0.01,
    }
    write_json(directory / "result.json", result)
    write_json(directory / "manifest.json", {"config": {"method": method, "seed": 0}})
    write_json(directory / "round-0/response.json", {"cases": ["shared-fixture"]})
    initial = {"round": 0, "new_cases": 1, "total_cases": 1,
               "metrics": {"branch_coverage": 50, "missing_branches": [[4, 5], [4, 6]]}}
    history = [initial]
    if guided:
        history.append({"round": 1, "new_cases": 1, "total_cases": 2,
                        "metrics": {"branch_coverage": 100, "missing_branches": []}})
    write_json(directory / "history.json", history)
    if mutation:
        write_json(directory / "mutation/mutation.json", {
            "source_sha256": "fixture", "score_policy": "fixture policy",
            "mutants": [{"id": "first", "line": 4, "operator": "Gt", "original": ">",
                         "replacement": ">=", "status": "killed", "killing_tests": ["test_0"]},
                        {"id": "second", "line": 5, "operator": "Lt", "original": "<",
                         "replacement": "<=", "status": "killed" if guided else "survived"}]})
    return directory


def _csv(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def test_exports_coverage_gains_validation_and_paired_mutant_evidence(tmp_path):
    root, output = tmp_path / "runs", tmp_path / "analysis"
    _fixture(root, "direct")
    _fixture(root, "guided")
    summarize(root, output, "pilot")
    pair = read_json(output / "summary.json")["paired_deltas"][0]
    assert pair["branch_coverage_delta"] == 50
    assert pair["additional_killed_mutants"] == ["second"]
    assert pair["lost_killed_mutants"] == []
    rounds = _csv(output / "rounds.csv")
    assert rounds[0]["newly_covered_branches"] == ""
    assert rounds[-1]["newly_covered_branches"] == "[[4, 5], [4, 6]]"
    validation = _csv(output / "validation.csv")
    assert next(r for r in validation if r["method"] == "guided" and
                r["status"] == "oracle_mismatch")["rate_percent"] == "25.0"
    assert len(_csv(output / "mutants.csv")) == 4
    assert all(row["cost_usd"] == "" for row in _csv(output / "runs.csv"))


@pytest.mark.parametrize("change", ["catalog", "equivalence", "response", "config"])
def test_incompatible_inputs_produce_no_comparison_files(tmp_path, change):
    root, output = tmp_path / "runs", tmp_path / "analysis"
    _fixture(root, "direct")
    directory = _fixture(root, "guided")
    if change in ("catalog", "equivalence"):
        path = directory / "mutation/mutation.json"
        data = read_json(path)
        if change == "catalog":
            data["mutants"][0]["replacement"] = "!="
        else:
            data["mutants"][0]["status"] = "equivalent"
    elif change == "response":
        path, data = directory / "round-0/response.json", {"cases": ["different"]}
    else:
        # A second replicate with another budget must not enter method means.
        directory = _fixture(root, "direct")
        replica = directory.parent / "seed-1"
        shutil.copytree(directory, replica)
        result = read_json(replica / "result.json")
        result["seed"] = 1
        write_json(replica / "result.json", result)
        path, data = replica / "manifest.json", {"config": {"method": "direct", "case_limit": 99}}
    write_json(path, data)
    with pytest.raises(ValueError):
        summarize(root, output, "pilot")
    assert not output.exists()


def test_unmeasured_mutation_is_unknown_not_zero_gain(tmp_path):
    root, output = tmp_path / "runs", tmp_path / "analysis"
    _fixture(root, "direct", mutation=False)
    _fixture(root, "guided", mutation=False)
    summarize(root, output, "pilot")
    pair = read_json(output / "summary.json")["paired_deltas"][0]
    assert pair["additional_killed_mutants"] is None
    assert pair["mutation_score_conservative_delta"] is None
    assert _csv(output / "mutants.csv") == []


def test_statistics_do_not_claim_significance_from_one_llm_pair(tmp_path):
    root, output = tmp_path / 'runs', tmp_path / 'analysis'
    _fixture(root, 'direct')
    _fixture(root, 'guided')
    summarize(root, output, 'pilot')
    stats = read_json(output / 'statistics.json')['comparisons']
    assert stats['guided_minus_direct']['branch_coverage']['wilcoxon'] is None
    assert stats['direct_minus_random']['branch_coverage']['p_value'] is None


def test_control_comparison_requires_equal_fixed_budgets(tmp_path):
    root, output = tmp_path / 'runs', tmp_path / 'analysis'
    guided_dir = _fixture(root, 'guided')
    control_dir = _fixture(root, 'unguided')
    config = {'fixed_rounds': True, 'case_limit': 6, 'max_rounds': 1}
    for directory in (guided_dir, control_dir):
        write_json(directory / 'manifest.json', {'config': config})
        result = read_json(directory / 'result.json')
        result['rounds'] = 2
        write_json(directory / 'result.json', result)
    summarize(root, output, 'pilot')
    pair = read_json(output / 'summary.json')['control_paired_deltas'][0]
    assert pair['branch_coverage_delta'] == 50
    write_json(control_dir / 'manifest.json', {'config': {**config, 'max_rounds': 2}})
    with pytest.raises(ValueError, match='matching fixed round'):
        summarize(root, tmp_path / 'rejected', 'pilot')
