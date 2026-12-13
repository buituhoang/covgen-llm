"""Auditable HTTP generation with persistent caching and a shared request cap.

No SDK or provider tools are used. Transport is one POST per attempt, without
automatic retries. Failed, truncated and malformed responses remain auditable.
"""

import fcntl
import hashlib
import json
import math
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from contextlib import contextmanager
from pathlib import Path

from covgen.io import ROOT, read_json, write_json


class BudgetExhausted(ValueError):
    pass


def _fingerprint(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def load_config(path):
    config = read_json(path)
    required = {"provider", "protocol", "base_url", "model", "api_key_env", "max_output_tokens", "max_calls"}
    optional = {"timeout_s", "max_prompt_bytes", "json_mode", "request_options", "pricing"}
    if not isinstance(config, dict) or not required <= config.keys() or config.keys() - required - optional:
        raise ValueError("API config requires provider/protocol/base_url/model/api_key_env/max_output_tokens/max_calls; unknown fields rejected")
    for key in ("provider", "base_url", "model", "api_key_env"):
        if not isinstance(config[key], str) or not config[key].strip():
            raise ValueError(f"API config requires nonempty {key}")
    if "REPLACE" in config["model"] or "<" in config["model"]:
        raise ValueError("replace the model placeholder with the exact console model/endpoint ID")
    if config["protocol"] not in ("responses", "chat_completions"):
        raise ValueError("API protocol must be responses or chat_completions")
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", config["api_key_env"]):
        raise ValueError("api_key_env must name an environment variable, not contain a key")
    address = urllib.parse.urlsplit(config["base_url"])
    local = address.hostname in ("localhost", "127.0.0.1", "::1")
    if (not address.hostname or address.username or address.password or address.query or address.fragment
            or (address.scheme != "https" and not (address.scheme == "http" and local))):
        raise ValueError("base_url must be HTTPS without credentials/query/fragment (HTTP allowed only on loopback)")
    config = {"timeout_s": 180, "max_prompt_bytes": 150000,
              "json_mode": True, "request_options": {}, "pricing": None, **config}
    for key in ("max_output_tokens", "max_calls", "timeout_s", "max_prompt_bytes"):
        if type(config[key]) is not int or config[key] < 1:
            raise ValueError(f"API config {key} must be a positive integer")
    if type(config["json_mode"]) is not bool:
        raise ValueError("json_mode must be boolean")
    allowed = ({"reasoning", "temperature", "top_p", "service_tier"} if config["protocol"] == "responses"
               else {"thinking", "reasoning_effort", "temperature", "top_p", "service_tier"})
    options = config["request_options"]
    if not isinstance(options, dict) or options.keys() - allowed:
        raise ValueError("unsupported API request_options; model/input/tools/headers cannot be overridden")
    for key in ("temperature", "top_p"):
        if key in options and (type(options[key]) not in (int, float) or not math.isfinite(options[key])
                               or not 0 <= options[key] <= (2 if key == "temperature" else 1)):
            raise ValueError(f"invalid sampling option {key}")
    if "reasoning" in options and (not isinstance(options["reasoning"], dict)
                                    or set(options["reasoning"]) != {"effort"}
                                    or options["reasoning"]["effort"] not in ("none", "minimal", "low", "medium", "high", "xhigh", "max")):
        raise ValueError("reasoning must contain only a supported effort value")
    if "thinking" in options and options["thinking"] not in (
            {"type": "enabled"}, {"type": "disabled"}, {"type": "auto"}):
        raise ValueError("thinking must contain only type enabled/disabled/auto")
    for key in ("reasoning_effort", "service_tier"):
        if key in options and (not isinstance(options[key], str) or not options[key].strip()):
            raise ValueError(f"{key} must be nonempty text")
    pricing = config["pricing"]
    if pricing is not None:
        rates = {"input_per_million_usd", "output_per_million_usd", "cached_input_per_million_usd"}
        write_rates = {"cache_write_30m_per_million_usd", "cache_write_12h_per_million_usd"}
        if not isinstance(pricing, dict) or not rates <= pricing.keys() or pricing.keys() - rates - write_rates:
            raise ValueError("pricing requires input/output/cached_input_per_million_usd")
        if any(type(v) not in (int, float) or not math.isfinite(v) or v < 0 for v in pricing.values()):
            raise ValueError("pricing rates must be finite and nonnegative")
    return config


def generation_config(config):
    """Only generation-affecting fields identify cached model responses."""
    return {key: config[key] for key in ("provider", "protocol", "base_url", "model",
                                        "max_output_tokens", "json_mode", "request_options")}


def payload_for(config, prompt):
    if len(prompt.encode()) > config["max_prompt_bytes"]:
        raise ValueError("prompt exceeds max_prompt_bytes; no API request sent")
    payload = {"model": config["model"], "stream": False, **config["request_options"]}
    if config["protocol"] == "responses":
        payload.update(input=prompt, max_output_tokens=config["max_output_tokens"], store=False)
        if config["json_mode"]:
            payload["text"] = {"format": {"type": "json_object"}}
    else:
        payload.update(messages=[{"role": "user", "content": prompt}],
                       max_completion_tokens=config["max_output_tokens"])
        if config["json_mode"]:
            payload["response_format"] = {"type": "json_object"}
    return payload


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def post_json(url, payload, key, timeout):
    """Return bytes; never log request headers or server error bodies."""
    request = urllib.request.Request(url, data=json.dumps(payload).encode(), method="POST",
                                     headers={"Content-Type": "application/json", "Authorization": "Bearer " + key})
    try:
        with urllib.request.build_opener(_NoRedirect).open(request, timeout=timeout) as response:
            body = response.read(8 * 1024 * 1024 + 1)
    except urllib.error.HTTPError as exc:
        raise ValueError(f"API HTTP {exc.code}; inspect provider access/quota; no automatic retry") from None
    except (urllib.error.URLError, TimeoutError, OSError):
        raise ValueError("API connection failed or timed out; billing may be unknown; no automatic retry") from None
    if len(body) > 8 * 1024 * 1024:
        raise ValueError("API response exceeds 8 MiB")
    return body


@contextmanager
def _ledger_lock(path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.with_suffix(path.suffix + ".lock").open("a") as lock:
        fcntl.flock(lock.fileno(), fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(lock.fileno(), fcntl.LOCK_UN)


def _usage(raw, protocol):
    usage = raw.get("usage") or {}
    inputs = usage.get("input_tokens" if protocol == "responses" else "prompt_tokens")
    outputs = usage.get("output_tokens" if protocol == "responses" else "completion_tokens")
    details = usage.get("input_tokens_details" if protocol == "responses" else "prompt_tokens_details") or {}
    cached = details.get("cached_tokens")
    writes = details.get("cache_write_tokens", 0 if protocol == "chat_completions" else None)
    write_parts = details.get("cache_write_tokens_details")
    for value in (inputs, outputs, cached, writes):
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError("API returned invalid token usage")
    if inputs is not None and cached is not None and cached + (writes or 0) > inputs:
        raise ValueError("cached/read/write token usage exceeds input tokens")
    if write_parts is not None:
        if (not isinstance(write_parts, dict) or set(write_parts) != {"ttl_30m_tokens", "ttl_12h_tokens"}
                or any(type(v) is not int or v < 0 for v in write_parts.values())
                or sum(write_parts.values()) != writes):
            raise ValueError("invalid cache-write token breakdown")
    return inputs, outputs, cached, writes, write_parts


def decode_cases(raw, protocol):
    if protocol == "responses":
        if raw.get("status") != "completed":
            raise ValueError("API response incomplete/refused/failed; raw response retained; no automatic retry")
        content = [part for item in raw.get("output", []) if item.get("type") == "message"
                   for part in item.get("content", [])]
        if any(p.get("type") == "refusal" for p in content):
            raise ValueError("API response refused; raw response retained")
        text = "".join(part["text"] for part in content if part.get("type") == "output_text")
    else:
        choices = raw.get("choices") or []
        if len(choices) != 1 or choices[0].get("finish_reason") != "stop":
            raise ValueError("API completion truncated/refused/invalid; raw response retained; no automatic retry")
        text = choices[0].get("message", {}).get("content")
    if not isinstance(text, str):
        raise ValueError("API returned no text content")
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        raise ValueError("model output is not JSON; raw response retained; no automatic repair/retry") from None
    if not isinstance(data, dict) or set(data) != {"cases"} or not isinstance(data["cases"], list):
        raise ValueError("model output must be exactly an object with a cases array")
    return data["cases"]


def _estimate_cost(config, inputs, outputs, cached, writes, write_parts):
    rates = config["pricing"]
    if rates is None or any(value is None for value in (inputs, outputs, cached, writes)):
        return None
    write_cost = 0
    if writes:
        if write_parts is None:
            return None
        for token_key, rate_key in (("ttl_30m_tokens", "cache_write_30m_per_million_usd"),
                                    ("ttl_12h_tokens", "cache_write_12h_per_million_usd")):
            if write_parts[token_key] and rate_key not in rates:
                return None
            write_cost += write_parts[token_key] * rates.get(rate_key, 0)
    return ((inputs - cached - writes) * rates["input_per_million_usd"]
            + cached * rates["cached_input_per_million_usd"]
            + write_cost + outputs * rates["output_per_million_usd"]) / 1_000_000


def _credential(name):
    """Environment first, then a single literal value in the ignored root .env.

    Deliberately no shell evaluation or interpolation. This also lets an IDE
    user configure a key without expecting terminal exports to reach this agent.
    """
    if os.environ.get(name):
        return os.environ[name]
    env_file = ROOT / ".env"
    if env_file.exists():
        pattern = re.compile(r"^\s*(?:export\s+)?" + re.escape(name) + r"\s*=\s*(.*?)\s*$")
        for line in env_file.read_text(encoding="utf-8").splitlines():
            match = pattern.match(line)
            if not match:
                continue
            value = match[1]
            if value.startswith(("'", '"')):
                if len(value) < 2 or value[-1] != value[0]:
                    raise ValueError("API credential in .env must be a single literal line")
                value = value[1:-1]
            else:
                value = value.partition(" #")[0].rstrip()
            if value:
                return value
    raise ValueError(f"set {name} in the environment or root .env before API generation")


def fetch_response(prompt, response_dir, round_index, config, ledger_path):
    """Cache round 0 once for paired P3/P4; count even failed paid attempts."""
    response_dir = Path(response_dir).resolve()
    response_dir.mkdir(parents=True, exist_ok=True)
    response_file = response_dir / f"round-{round_index}.json"
    raw_path = response_dir / f"round-{round_index}.api-raw.json"
    request_path = response_dir / f"round-{round_index}.api-request.json"
    prompt_hash = hashlib.sha256(prompt.encode()).hexdigest()
    generation = generation_config(config)
    generation_hash = _fingerprint(generation)
    request_key = _fingerprint({"prompt": prompt_hash, "generation": generation_hash,
                                "cache": str(response_file)})
    payload = payload_for(config, prompt)
    suffix = "/responses" if config["protocol"] == "responses" else "/chat/completions"
    url = config["base_url"].rstrip("/") + suffix
    with _ledger_lock(ledger_path):
        if response_file.exists():
            envelope = read_json(response_file)
            metadata = envelope.get("metadata", {})
            if (metadata.get("api_generation_sha256") != generation_hash
                    or metadata.get("prompt_sha256") != prompt_hash):
                raise ValueError("cached response belongs to another API config/prompt; choose a fresh response directory")
            return
        ledger = read_json(ledger_path) if Path(ledger_path).exists() else {
            "generation_sha256": generation_hash, "attempts": []}
        if ledger.get("generation_sha256") != generation_hash:
            raise ValueError("API ledger belongs to another model/config; choose another ledger")
        previous = next((a for a in ledger["attempts"] if a["request_key"] == request_key), None)
        if previous is not None:
            if previous["status"] != "received" or not raw_path.exists():
                raise ValueError("previous API attempt failed or has uncertain outcome; inspect ledger before retrying in a fresh cache path")
            record = previous
            raw = read_json(raw_path)
        else:
            if len(ledger["attempts"]) >= config["max_calls"]:
                raise BudgetExhausted("API max_calls reached (including failures); no request sent")
            key = _credential(config["api_key_env"])
            write_json(request_path, {"url": url, "payload": payload, "prompt_sha256": prompt_hash,
                                      "generation_sha256": generation_hash})
            record = {"request_key": request_key, "status": "in_flight",
                      "prompt_sha256": prompt_hash, "raw_response": str(raw_path)}
            ledger["attempts"].append(record)
            write_json(ledger_path, ledger)  # Reserve before sending, including crash/timeout cases.
            started = time.perf_counter()
            try:
                body = post_json(url, payload, key, config["timeout_s"])
                raw_path.write_bytes(body)
                raw = json.loads(body)
                if not isinstance(raw, dict):
                    raise ValueError("API returned non-object JSON")
                record.update(status="received", generation_time_s=time.perf_counter() - started,
                              response_id=raw.get("id"))
            except (ValueError, OSError):
                record.update(status="failed", generation_time_s=time.perf_counter() - started)
                write_json(ledger_path, ledger)
                raise
            write_json(ledger_path, ledger)
        inputs, outputs, cached, writes, write_parts = _usage(raw, config["protocol"])
        record.update(input_tokens=inputs, output_tokens=outputs, cached_input_tokens=cached,
                      cache_write_tokens=writes, cache_write_tokens_details=write_parts,
                      estimated_cost_usd=_estimate_cost(config, inputs, outputs, cached, writes, write_parts))
        write_json(ledger_path, ledger)
        # Decode only after retaining raw response, latency and charged usage.
        cases = decode_cases(raw, config["protocol"])
        metadata = {"origin": "llm", "model": config["model"], "resolved_model": raw.get("model"),
                    "provider_response_id": raw.get("id"), "prompt_sha256": prompt_hash,
                    "api_generation_sha256": generation_hash, "model_config": generation,
                    "generation_time_s": record["generation_time_s"],
                    "input_tokens": inputs, "output_tokens": outputs, "cached_input_tokens": cached,
                    "cache_write_tokens": writes, "cache_write_tokens_details": write_parts,
                    "cost_usd": None, "estimated_cost_usd": record["estimated_cost_usd"],
                    "pricing": config["pricing"], "raw_response_path": str(raw_path)}
        write_json(response_file, {"metadata": metadata, "cases": cases})
