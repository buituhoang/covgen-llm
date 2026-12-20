"""All transports are mocked. These tests never contact or bill a provider."""

import json
import urllib.error

import pytest

from covgen.api import (BudgetExhausted, _credential, decode_cases, fetch_response,
                        load_config, payload_for, post_json)
from covgen.cases import make_case
from covgen.cli import parser
from covgen.experiment import run
from covgen.io import ROOT, read_json, write_json


def config_file(tmp_path, protocol="responses", max_calls=2):
    path = tmp_path / "api.json"
    write_json(path, {"provider": "fixture", "protocol": protocol,
                      "base_url": "https://fixture.invalid/v1", "model": "fixture-no-LLM-called",
                      "api_key_env": "COVGEN_TEST_KEY", "max_output_tokens": 1024,
                      "max_calls": max_calls, "pricing": {
                          "input_per_million_usd": 2, "output_per_million_usd": 10,
                          "cached_input_per_million_usd": 0.1}})
    return path


def response(cases=(), protocol="responses", complete=True):
    text = json.dumps({"cases": list(cases)})
    if protocol == "responses":
        return {"id": "fixture-response", "model": "fixture-version-1",
                "status": "completed" if complete else "incomplete",
                "output": [{"type": "message", "content": [{"type": "output_text", "text": text}]}],
                "usage": {"input_tokens": 100, "output_tokens": 20,
                          "input_tokens_details": {"cached_tokens": 40, "cache_write_tokens": 0}}}
    return {"id": "fixture-response", "model": "fixture-version-1",
            "choices": [{"finish_reason": "stop" if complete else "length",
                         "message": {"content": text}}],
            "usage": {"prompt_tokens": 100, "completion_tokens": 20,
                      "prompt_tokens_details": {"cached_tokens": 40}}}


@pytest.mark.parametrize("protocol", ["responses", "chat_completions"])
def test_protocol_payload_usage_and_paired_cache_do_not_repeat_paid_calls(tmp_path, monkeypatch, protocol):
    config = load_config(config_file(tmp_path, protocol))
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-secret-not-for-logs")
    calls = []

    def transport(url, payload, key, timeout):
        calls.append((url, payload, key))
        return json.dumps(response(protocol=protocol)).encode()

    monkeypatch.setattr("covgen.api.post_json", transport)
    cache, ledger = tmp_path / "responses", tmp_path / "usage.json"
    fetch_response("JSON initial", cache, 0, config, ledger)
    fetch_response("JSON initial", cache, 0, config, ledger)
    assert len(calls) == 1
    payload = calls[0][1]
    cap_field = "max_output_tokens" if protocol == "responses" else "max_completion_tokens"
    assert payload[cap_field] == 1024
    assert "temperature" not in payload and "tools" not in payload
    metadata = read_json(cache / "round-0.json")["metadata"]
    assert metadata["input_tokens"] == 100 and metadata["output_tokens"] == 20
    assert metadata["resolved_model"] == "fixture-version-1"
    assert metadata["estimated_cost_usd"] == pytest.approx(0.000324)
    assert metadata["cost_usd"] is None
    for path in (cache / "round-0.json", cache / "round-0.api-request.json", ledger):
        assert "test-secret-not-for-logs" not in path.read_text()


def test_shared_call_budget_stops_new_round_and_survives_restart(tmp_path, monkeypatch):
    config = load_config(config_file(tmp_path, max_calls=1))
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-key")
    calls = []
    monkeypatch.setattr("covgen.api.post_json", lambda *a: calls.append(a) or json.dumps(response()).encode())
    cache, ledger = tmp_path / "responses", tmp_path / "usage.json"
    fetch_response("JSON round 0", cache, 0, config, ledger)
    with pytest.raises(BudgetExhausted):
        fetch_response("JSON round 1", cache, 1, load_config(tmp_path / "api.json"), ledger)
    assert len(calls) == 1
    assert len(read_json(ledger)["attempts"]) == 1


def test_cost_estimate_accounts_for_both_cache_write_lifetimes_without_double_counting(tmp_path, monkeypatch):
    path = config_file(tmp_path)
    config = read_json(path)
    config["pricing"].update(cache_write_30m_per_million_usd=2.5, cache_write_12h_per_million_usd=5)
    write_json(path, config)
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-key")
    raw = response()
    raw["usage"]["input_tokens_details"].update(
        cache_write_tokens=30, cache_write_tokens_details={"ttl_30m_tokens": 10, "ttl_12h_tokens": 20})
    monkeypatch.setattr("covgen.api.post_json", lambda *a: json.dumps(raw).encode())
    fetch_response("JSON", tmp_path / "responses", 0, load_config(path), tmp_path / "usage.json")
    metadata = read_json(tmp_path / "responses/round-0.json")["metadata"]
    assert metadata["estimated_cost_usd"] == pytest.approx(0.000389)


@pytest.mark.parametrize("kind", ["truncated", "not_json", "connection_error"])
def test_failed_or_malformed_attempt_is_retained_and_never_automatically_retried(tmp_path, monkeypatch, kind):
    config = load_config(config_file(tmp_path))
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-key")
    calls = []

    def transport(*args):
        calls.append(args)
        if kind == "connection_error":
            raise ValueError("API connection failed")
        raw = response(complete=kind != "truncated")
        if kind == "not_json":
            raw["output"][0]["content"][0]["text"] = "invalid JSON"
        return json.dumps(raw).encode()

    monkeypatch.setattr("covgen.api.post_json", transport)
    for _ in range(2):
        with pytest.raises(ValueError):
            fetch_response("JSON", tmp_path / "responses", 0, config, tmp_path / "usage.json")
    assert len(calls) == 1
    ledger = read_json(tmp_path / "usage.json")
    assert len(ledger["attempts"]) == 1
    if kind != "connection_error":
        assert (tmp_path / "responses/round-0.api-raw.json").exists()
        assert ledger["attempts"][0]["output_tokens"] == 20
    assert not (tmp_path / "responses/round-0.json").exists()


def test_missing_credential_does_not_consume_request_budget(tmp_path, monkeypatch):
    config = load_config(config_file(tmp_path))
    monkeypatch.delenv("COVGEN_TEST_KEY", raising=False)
    monkeypatch.setattr("covgen.api.ROOT", tmp_path)
    monkeypatch.setattr("covgen.api.post_json", lambda *a: pytest.fail("transport must not run"))
    ledger = tmp_path / "usage.json"
    with pytest.raises(ValueError, match="environment or root .env"):
        fetch_response("JSON", tmp_path / "responses", 0, config, ledger)
    assert not ledger.exists()


def test_local_env_is_literal_and_environment_takes_precedence(tmp_path, monkeypatch):
    monkeypatch.setattr("covgen.api.ROOT", tmp_path)
    monkeypatch.delenv("COVGEN_TEST_KEY", raising=False)
    (tmp_path / ".env").write_text("export COVGEN_TEST_KEY='literal-$(must-not-execute)'\n")
    assert _credential("COVGEN_TEST_KEY") == "literal-$(must-not-execute)"
    monkeypatch.setenv("COVGEN_TEST_KEY", "environment-wins")
    assert _credential("COVGEN_TEST_KEY") == "environment-wins"


def test_model_or_prompt_change_cannot_silently_reuse_cached_cases(tmp_path, monkeypatch):
    path = config_file(tmp_path)
    config = load_config(path)
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-key")
    monkeypatch.setattr("covgen.api.post_json", lambda *a: json.dumps(response()).encode())
    fetch_response("JSON original", tmp_path / "responses", 0, config, tmp_path / "usage.json")
    with pytest.raises(ValueError, match="another API config/prompt"):
        fetch_response("JSON changed", tmp_path / "responses", 0, config, tmp_path / "usage.json")


@pytest.mark.parametrize("update", [
    {"api_key": "never-put-secrets-in-json"},
    {"max_calls": 0}, {"max_output_tokens": True},
    {"base_url": "http://remote.invalid/v1"},
    {"base_url": "https://username:password@remote.invalid/v1"},
    {"base_url": "https://remote.invalid/v1?api_key=secret"},
    {"request_options": {"tools": []}},
    {"request_options": {"temperature": float("nan")}},
    {"model": "REPLACE_WITH_MODEL_ID"},
])
def test_config_rejects_secrets_unsafe_urls_and_unbounded_overrides(tmp_path, update):
    path = config_file(tmp_path)
    write_json(path, {**read_json(path), **update})
    with pytest.raises(ValueError):
        load_config(path)


def test_provider_templates_load_with_expected_protocols():
    byteplus = load_config(ROOT / "experiments/api.byteplus-seed21.example.json")
    assert byteplus["model"] == "dola-seed-2-1-turbo-260628"
    assert "max_completion_tokens" in payload_for(byteplus, "JSON")
    config = load_config(ROOT / "experiments/api.openai-gpt61.example.json")
    assert payload_for(config, "JSON")["reasoning"] == {"effort": "medium"}


def test_http_error_never_exposes_key_or_server_error_body(monkeypatch):
    class Opener:
        def open(self, *args, **kwargs):
            raise urllib.error.HTTPError("https://fixture.invalid", 401, "bad-key-secret", {}, None)
    monkeypatch.setattr("urllib.request.build_opener", lambda *a: Opener())
    with pytest.raises(ValueError, match="HTTP 401") as exc:
        post_json("https://fixture.invalid", {}, "bad-key-secret", 1)
    assert "bad-key-secret" not in str(exc.value)


def test_api_guided_full_loop_uses_new_feedback_and_direct_reuses_initial_response(tmp_path, monkeypatch):
    path = config_file(tmp_path)
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-key")
    prompts = []
    initial = make_case("calculate_tax", {"amount": 100, "category": "standard"}, "initial")
    extra = make_case("calculate_refund", {"paid_amount": 1000, "returned_amount": 500,
                                         "days_since_delivery": 30, "damaged": True}, "feedback")

    def transport(url, payload, key, timeout):
        prompts.append(payload["input"])
        return json.dumps(response([initial if len(prompts) == 1 else extra])).encode()

    monkeypatch.setattr("covgen.api.post_json", transport)
    common = ["--out", str(tmp_path / "runs"), "--responses", str(tmp_path / "responses"),
              "--backend", "api", "--api-config", str(path), "--max-rounds", "1", "--target", "100"]
    guided = run(parser().parse_args(["run", "--method", "guided", *common]))
    direct = run(parser().parse_args(["run", "--method", "direct", *common]))
    assert len(prompts) == 2 and "COVERAGE FEEDBACK" in prompts[1]
    assert guided["branch_coverage"] > direct["branch_coverage"]
    assert guided["input_tokens"] == 200 and direct["input_tokens"] == 100
    assert guided["estimated_cost_usd"] == pytest.approx(2 * direct["estimated_cost_usd"])
    assert guided["cost_usd"] is None


def test_guided_budget_stop_keeps_completed_round_without_claiming_complete_result(tmp_path, monkeypatch):
    path = config_file(tmp_path, max_calls=1)
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-key")
    monkeypatch.setattr("covgen.api.post_json", lambda *a: json.dumps(response()).encode())
    args = parser().parse_args(["run", "--method", "guided", "--out", str(tmp_path / "runs"),
                               "--responses", str(tmp_path / "responses"), "--backend", "api",
                               "--api-config", str(path), "--max-rounds", "1", "--target", "100"])
    state = run(args)
    assert state["status"] == "budget_exhausted" and state["round"] == 1
    assert len(state["completed_rounds"]) == 1
    assert not (tmp_path / "runs/guided/seed-0/result.json").exists()


def test_fixed_budget_ablation_shares_initial_response_without_leaking_coverage(tmp_path, monkeypatch):
    path = config_file(tmp_path, max_calls=3)
    monkeypatch.setenv("COVGEN_TEST_KEY", "test-key")
    prompts = []
    case = make_case("calculate_tax", {"amount": 100, "category": "standard"}, "fixture")

    def transport(url, payload, key, timeout):
        prompts.append(payload['input'])
        return json.dumps(response([case])).encode()

    monkeypatch.setattr('covgen.api.post_json', transport)
    common = ['--out', str(tmp_path / 'runs'), '--responses', str(tmp_path / 'responses'),
              '--backend', 'api', '--api-config', str(path), '--fixed-rounds',
              '--max-rounds', '1', '--target', '0', '--spec-mode', 'contract', '--case-limit', '6']
    direct = run(parser().parse_args(['run', '--method', 'direct', *common]))
    guided = run(parser().parse_args(['run', '--method', 'guided', *common]))
    control = run(parser().parse_args(['run', '--method', 'unguided', *common]))
    assert len(prompts) == 3
    assert direct['rounds'] == 1 and guided['rounds'] == control['rounds'] == 2
    assert guided['stop_reason'] == control['stop_reason'] == 'round_budget'
    assert 'COVERAGE FEEDBACK' in prompts[1]
    assert 'COVERAGE FEEDBACK' not in prompts[2]
    assert 'ADDITIONAL GENERATION ROUND' in prompts[2]
    assert 'Bảng ví dụ chuẩn' not in prompts[0]
    assert not (tmp_path / 'responses/unguided/round-0.json').exists()
    assert (tmp_path / 'responses/unguided/round-1.json').exists()


@pytest.mark.parametrize("protocol", ["responses", "chat_completions"])
def test_decode_does_not_accept_extra_metadata_in_generated_cases(protocol):
    raw = response(protocol=protocol)
    text = json.dumps({"cases": [], "metadata": {"model": "fabricated"}})
    if protocol == "responses":
        raw["output"][0]["content"][0]["text"] = text
    else:
        raw["choices"][0]["message"]["content"] = text
    with pytest.raises(ValueError, match="exactly an object"):
        decode_cases(raw, protocol)
