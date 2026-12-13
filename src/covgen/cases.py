"""Strict JSON case validation; preserve rejection reasons and original assertions."""

import json

from covgen.oracle import expected


ITEM = {"price": int, "quantity": int}
ORDER = {"items": [ITEM], "coupon": str, "customer_tier": str,
         "region": str, "weight": int, "category": str}
SIGNATURES = {
    "calculate_subtotal": {"items": [ITEM]},
    "apply_discount": {"subtotal": int, "coupon": str, "customer_tier": str},
    "calculate_shipping": {"subtotal": int, "region": str, "weight": int},
    "calculate_tax": {"amount": int, "category": str},
    "calculate_total": {"order": ORDER},
    "calculate_refund": {"paid_amount": int, "returned_amount": int,
                         "days_since_delivery": int, "damaged": bool},
}


def _check(value, schema):
    if isinstance(schema, dict):
        if not isinstance(value, dict) or value.keys() != schema.keys():
            raise ValueError("object fields do not match signature")
        for key, child in schema.items():
            _check(value[key], child)
    elif isinstance(schema, list):
        if not isinstance(value, list) or len(value) > 100:
            raise ValueError("expected array with at most 100 items")
        for item in value:
            _check(item, schema[0])
    elif type(value) is not schema:
        raise ValueError(f"expected {schema.__name__}, got {type(value).__name__}")
    elif schema is int and abs(value) > 10**12:
        raise ValueError("integer exceeds declared experiment input envelope")


def validate_shape(case):
    if not isinstance(case, dict):
        raise ValueError("case must be an object")
    required = {"function", "inputs", "expected"}
    if not required <= case.keys() or case.keys() - required - {"objective", "branch"}:
        raise ValueError("case requires function, inputs, expected; optional objective, branch")
    function = case["function"]
    if not isinstance(function, str) or function not in SIGNATURES:
        raise ValueError("unknown target function")
    _check(case["inputs"], SIGNATURES[function])
    outcome = case["expected"]
    if isinstance(outcome, dict) and outcome.keys() == {"value"}:
        if type(outcome["value"]) is not int:
            raise ValueError("expected value must be an integer")
    elif outcome != {"exception": "ValueError"}:
        raise ValueError("expected must contain integer value or exception ValueError")
    for key in ("objective", "branch"):
        if key in case and not isinstance(case[key], str):
            raise ValueError(f"{key} must be text")


def identity(case):
    return json.dumps({k: case[k] for k in ("function", "inputs", "expected")}, sort_keys=True)


def validate_batch(candidates, existing=()):
    if not isinstance(candidates, list) or len(candidates) > 1000:
        raise ValueError("response must be a list of at most 1000 cases")
    accepted, decisions = [], []
    seen = {identity(c) for c in existing}
    for index, case in enumerate(candidates):
        decision = {"index": index, "case": case}
        try:
            validate_shape(case)
        except ValueError as exc:
            decision.update(status="schema_error", reason=str(exc))
        else:
            answer = expected(case["function"], case["inputs"])
            if answer != case["expected"]:
                decision.update(status="oracle_mismatch", oracle_expected=answer)
            elif identity(case) in seen:
                decision.update(status="duplicate")
            else:
                seen.add(identity(case))
                accepted.append(case)
                decision.update(status="accepted")
        decisions.append(decision)
    return accepted, decisions


def make_case(function, inputs, objective):
    return {"function": function, "inputs": inputs,
            "expected": expected(function, inputs), "objective": objective}
