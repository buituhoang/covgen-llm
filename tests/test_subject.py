import pytest

from covgen import subject
from covgen.cases import validate_batch
from covgen.io import ROOT, read_json
from covgen.oracle import expected


GOLDEN = read_json(ROOT / "data/manual.json")


@pytest.mark.parametrize("case", GOLDEN, ids=lambda case: case["function"])
def test_hand_calculated_golden_values(case):
    # Both implementations must agree with literal values, not each other alone.
    assert expected(case["function"], case["inputs"]) == case["expected"]
    function = getattr(subject, case["function"])
    if "exception" in case["expected"]:
        with pytest.raises(ValueError):
            function(**case["inputs"])
    else:
        assert function(**case["inputs"]) == case["expected"]["value"]


def test_manual_suite_is_valid_without_rewriting_assertions():
    accepted, decisions = validate_batch(GOLDEN)
    assert accepted == GOLDEN
    assert all(d["status"] == "accepted" for d in decisions)


def test_discount_shipping_integration_uses_discounted_threshold():
    order = {"items": [{"price": 500000, "quantity": 1}], "coupon": "SAVE10",
             "customer_tier": "regular", "region": "local", "weight": 1, "category": "exempt"}
    assert subject.calculate_total(order) == 470000


@pytest.mark.parametrize("amount,expected_tax", [(0, 0), (9, 0), (10, 1), (19, 1), (20, 2), (100, 10)])
def test_tax_rounding_at_boundaries(amount, expected_tax):
    assert subject.calculate_tax(amount, "standard") == expected_tax
