import copy

import pytest

from covgen.analysis import summarize
from covgen.cases import make_case, validate_batch
from covgen.cli import parser
from covgen.experiment import run
from covgen.generators import random_cases
from covgen.io import ROOT, SUBJECT, read_json, write_json
from covgen.llm import build_prompt
from covgen.mutation import evaluate, generate_mutants
from covgen.runner import run_suite


def test_validation_preserves_wrong_assertion_and_classifies_rejections():
    good = make_case("calculate_tax", {"amount": 100, "category": "standard"}, "test")
    wrong = copy.deepcopy(good)
    wrong["expected"] = {"value": 999}
    bad_type = copy.deepcopy(good)
    bad_type["inputs"]["amount"] = True
    accepted, decisions = validate_batch([wrong, bad_type, good, good])
    assert [d["status"] for d in decisions] == ["oracle_mismatch", "schema_error", "accepted", "duplicate"]
    assert wrong["expected"] == {"value": 999}
    assert accepted == [good]


def test_random_seed_is_reproducible_and_all_cases_pass_independent_validation():
    cases = list(random_cases(12, 100))
    assert cases == list(random_cases(12, 100))
    assert cases != list(random_cases(13, 100))
    _, decisions = validate_batch(cases)
    assert all(d["status"] in {"accepted", "duplicate"} for d in decisions)


def test_function_coverage_measures_calls_not_import(tmp_path):
    empty = run_suite([], tmp_path / "empty")
    assert empty["status"] == "passed"
    assert empty["called_functions"] == []
    assert empty["function_coverage"] == 0
    one = run_suite([make_case("calculate_tax", {"amount": 100, "category": "standard"}, "call")],
                    tmp_path / "one")
    assert one["status"] == "passed"
    assert one["called_functions"] == ["calculate_tax"]
    assert one["function_coverage"] == pytest.approx(100 / 6)
    assert one["branch_coverage"] > empty["branch_coverage"]
    assert (tmp_path / "one/htmlcov/index.html").exists()


def test_manual_covers_subject_and_failing_assertion_is_detected(tmp_path):
    cases = read_json(ROOT / "data/manual.json")
    result = run_suite(cases, tmp_path / "manual")
    assert result["status"] == "passed"
    assert result["function_coverage"] == 100
    assert result["branch_coverage"] >= 95
    wrong = copy.deepcopy(cases[0])
    wrong["expected"] = {"value": 1}
    assert run_suite([wrong], tmp_path / "wrong")["exit_code"] == 1


def test_mutants_are_stable_single_edits_and_expose_killing_tests(tmp_path, monkeypatch):
    source = SUBJECT.read_text()
    mutants = generate_mutants(source)
    assert mutants == generate_mutants(source)
    assert len({m["id"] for m in mutants}) == len(mutants)
    selected = next(m for m in mutants if "if days_since_delivery >= 30:" in m["source"])
    cases = [make_case("calculate_refund", {"paid_amount": 1000, "returned_amount": 500,
                                           "days_since_delivery": 30, "damaged": True}, "boundary")]
    baseline = run_suite(cases, tmp_path / "baseline")
    monkeypatch.setattr("covgen.mutation.generate_mutants", lambda _: [selected])
    result = evaluate(cases, baseline, tmp_path / "mutation")
    assert result["counts"]["killed"] == 1
    assert result["mutants"][0]["killing_tests"]
    assert result["mutation_score_conservative"] == 100


def _args(tmp_path, method="guided"):
    return parser().parse_args(["run", "--method", method, "--out", str(tmp_path / "runs"),
                               "--responses", str(tmp_path / "responses"),
                               "--max-rounds", "1", "--target", "100"])


def _respond(response_dir, index, request_path, cases):
    request = read_json(request_path)
    write_json(response_dir / f"round-{index}.json", {
        "metadata": {"origin": "pipeline_test", "model": "fixture-no-LLM-called",
                     "prompt_sha256": request["prompt_sha256"]}, "cases": cases})


def test_guided_pauses_resumes_and_measures_last_round_without_fake_llm_results(tmp_path):
    args = _args(tmp_path)
    state = run(args)
    assert state["status"] == "awaiting_response" and state["round"] == 0
    base = tmp_path / "runs/guided/seed-0"
    _respond(tmp_path / "responses", 0, base / "round-0/request.json", [
        make_case("calculate_tax", {"amount": 100, "category": "standard"}, "initial")])
    assert run(args)["round"] == 1
    _respond(tmp_path / "responses", 1, base / "round-1/request.json", [
        make_case("calculate_refund", {"paid_amount": 1000, "returned_amount": 500,
                                      "days_since_delivery": 30, "damaged": True}, "extra")])
    result = run(args)
    assert result["status"] == "complete" and result["rounds"] == 2
    history = read_json(base / "history.json")
    assert history[1]["metrics"]["branch_coverage"] > history[0]["metrics"]["branch_coverage"]
    assert result["branch_coverage"] == history[1]["metrics"]["branch_coverage"]
    assert result["generation_time_s"] is None and result["cost_usd"] is None
    direct = run(_args(tmp_path, "direct"))
    assert direct["branch_coverage"] == history[0]["metrics"]["branch_coverage"]
    assert (read_json(tmp_path / "runs/direct/seed-0/round-0/request.json")["prompt_sha256"]
            == read_json(base / "round-0/request.json")["prompt_sha256"])
    assert run(args) == result
    with pytest.raises(ValueError, match="pipeline-test"):
        summarize(tmp_path / "runs", tmp_path / "analysis", "pilot")


def test_feedback_does_not_leak_the_reference_oracle_answer():
    metrics = {"statement_coverage": 1, "branch_coverage": 1, "missing_lines": [], "missing_branches": []}
    decisions = [{"status": "oracle_mismatch", "oracle_expected": {"value": 987654321}}]
    prompt = build_prompt(0, 30, 1, metrics, decisions=decisions)
    assert "oracle_mismatch" in prompt
    assert "987654321" not in prompt
    assert "oracle_expected" not in prompt


def test_formal_runs_require_matching_lock(tmp_path):
    args = _args(tmp_path, "random")
    args.phase = "formal"
    with pytest.raises(ValueError, match="require --lock"):
        run(args)
