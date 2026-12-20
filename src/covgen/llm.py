"""Provider-independent file exchange for real web/API responses.

Never substitutes fake output when no response is available. A missing file
exports the exact prompt and pauses the experiment for the user to obtain it.
"""

import hashlib
import json
import math
from pathlib import Path

from covgen.io import ROOT, SUBJECT, read_json, write_json


class AwaitingResponse(Exception):
    pass


def build_prompt(seed, case_limit, round_index=0, metrics=None, existing=(), decisions=(),
                 spec_mode="full"):
    signatures = (
        "calculate_subtotal(items: list[{price:int, quantity:int}])\n"
        "apply_discount(subtotal:int, coupon:str, customer_tier:str)\n"
        "calculate_shipping(subtotal:int, region:str, weight:int)\n"
        "calculate_tax(amount:int, category:str)\n"
        "calculate_total(order:{items,coupon,customer_tier,region,weight,category})\n"
        "calculate_refund(paid_amount:int, returned_amount:int, days_since_delivery:int, damaged:bool)\n"
        "Input integers have absolute value <= 10^12; item arrays have at most 100 items."
    )
    source = SUBJECT.read_text(encoding="utf-8")
    spec = (ROOT / "docs/SUBJECT_SPEC.md").read_text(encoding="utf-8")
    if spec_mode == "contract":
        spec = spec.split("## Bảng ví dụ chuẩn", 1)[0]
    elif spec_mode != "full":
        raise ValueError("spec_mode must be full or contract")
    prompt = (ROOT / "prompts/direct.txt").read_text(encoding="utf-8").format(
        case_limit=case_limit, seed=seed, signatures=signatures, specification=spec, source=source)
    if round_index > 0 and metrics is None:
        prompt += (ROOT / "prompts/unguided.txt").read_text(encoding="utf-8").format(
            round_index=round_index, existing_cases=json.dumps(list(existing), ensure_ascii=False))
    if metrics is not None:
        lines = source.splitlines()
        contexts = []
        for origin, destination in metrics["missing_branches"]:
            context = "\n".join(f"{n}: {lines[n-1]}" for n in range(max(1, origin-2),
                                                                        min(len(lines), origin+2)+1))
            contexts.append({"from": origin, "to": destination, "context": context})
        prompt += (ROOT / "prompts/feedback.txt").read_text(encoding="utf-8").format(
            round_index=round_index, statement_coverage=metrics["statement_coverage"],
            branch_coverage=metrics["branch_coverage"], missing_lines=metrics["missing_lines"],
            branch_context=json.dumps(contexts, ensure_ascii=False),
            existing_cases=json.dumps(list(existing), ensure_ascii=False),
            # Validation may use the reference answer internally, but feedback
            # must not hand that answer to the model as a hidden oracle.
            decisions=json.dumps([{k: v for k, v in d.items() if k != "oracle_expected"}
                                  for d in decisions], ensure_ascii=False))
    return prompt


def obtain_response(prompt, response_dir, round_index, destination):
    destination = Path(destination)
    destination.mkdir(parents=True, exist_ok=True)
    prompt_hash = hashlib.sha256(prompt.encode()).hexdigest()
    (destination / "prompt.txt").write_text(prompt, encoding="utf-8")
    response_file = Path(response_dir) / f"round-{round_index}.json"
    request = {"prompt_sha256": prompt_hash, "response_file": str(response_file.resolve()),
               "round": round_index, "metadata_required": ["origin", "model", "prompt_sha256"],
               "metadata_optional": ["generation_time_s", "input_tokens", "output_tokens",
                                     "cost_usd", "model_config"]}
    write_json(destination / "request.json", request)
    if not response_file.exists():
        raise AwaitingResponse(f"Read {destination / 'prompt.txt'}; save real response to {response_file}")
    envelope = read_json(response_file)
    if not isinstance(envelope, dict) or set(envelope) != {"metadata", "cases"}:
        raise ValueError("response envelope requires exactly metadata and cases")
    metadata = envelope["metadata"]
    if not isinstance(metadata, dict) or metadata.get("origin") not in ("llm", "pipeline_test"):
        raise ValueError("response metadata.origin must be llm or pipeline_test")
    if not isinstance(metadata.get("model"), str) or not metadata["model"].strip():
        raise ValueError("response metadata requires model identifier")
    if metadata.get("prompt_sha256") != prompt_hash:
        raise ValueError("response does not match exported prompt hash")
    for key in ("generation_time_s", "input_tokens", "output_tokens", "cost_usd"):
        value = metadata.get(key)
        if value is not None and (type(value) not in (int, float) or not math.isfinite(value) or value < 0):
            raise ValueError(f"invalid nonnegative metadata field {key}")
    write_json(destination / "response.json", envelope)
    return envelope["cases"], metadata
