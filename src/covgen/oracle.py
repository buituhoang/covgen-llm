"""Specification oracle: no imports or calls to the subject implementation.

Same-author reference implementations can share misunderstandings: golden values
and independent human review are still required before freezing experiments.
"""

from fractions import Fraction


def _require(condition):
    if not condition:
        raise ValueError("outside specification domain")


def _subtotal(items):
    _require(all(x["price"] >= 0 and 1 <= x["quantity"] <= 100 for x in items))
    return sum(x["price"] * x["quantity"] for x in items)


def _discount(subtotal, coupon, customer_tier):
    rates = {"regular": 0, "silver": 3, "gold": 5}
    _require(subtotal >= 0 and customer_tier in rates)
    _require(coupon in {"NONE", "SAVE10", "FLAT50"})
    discounts = {
        "NONE": 0,
        "SAVE10": min(int(Fraction(subtotal, 10)), 100000) if subtotal >= 200000 else 0,
        "FLAT50": 50000 if subtotal >= 500000 else 0,
    }
    after_coupon = subtotal - discounts[coupon]
    tier_discount = int(Fraction(after_coupon * rates[customer_tier], 100))
    return max(0, after_coupon - tier_discount)


def _shipping(subtotal, region, weight):
    base = {"local": 20000, "remote": 40000}
    _require(subtotal >= 0 and region in base and 1 <= weight <= 30)
    free = (region, subtotal >= 500000) == ("local", True)
    return 0 if free else base[region] + max(0, weight - 2) * 5000


def _tax(amount, category):
    rates = {"standard": 10, "reduced": 5, "exempt": 0}
    _require(amount >= 0 and category in rates)
    return int(Fraction(amount * rates[category], 100))


def _total(order):
    value = _discount(_subtotal(order["items"]), order["coupon"], order["customer_tier"])
    fee = _shipping(value, order["region"], order["weight"])
    tax = _tax(value, order["category"])
    return value + fee + tax if len(order["items"]) != 0 else 0


def _refund(paid_amount, returned_amount, days_since_delivery, damaged):
    _require(paid_amount >= 0 and 0 <= returned_amount <= paid_amount)
    _require(days_since_delivery >= 0)
    eligible = days_since_delivery <= 30
    deduction = 0 if damaged else int(Fraction(returned_amount, 10))
    return (returned_amount - deduction) * int(eligible)


FUNCTIONS = {
    "calculate_subtotal": _subtotal,
    "apply_discount": _discount,
    "calculate_shipping": _shipping,
    "calculate_tax": _tax,
    "calculate_total": _total,
    "calculate_refund": _refund,
}


def expected(function, inputs):
    """Call only after schema validation; business-domain errors are expected."""
    try:
        return {"value": FUNCTIONS[function](**inputs)}
    except ValueError:
        return {"exception": "ValueError"}
