import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/api-gpt61-check/manual/seed-0/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0001():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 12000, 'quantity': 2}, {'price': 5000, 'quantity': 1}]}) == 29000

def test_case_0002():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 0, 'quantity': 100}]}) == 0

def test_case_0003():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': -1, 'quantity': 1}]})

def test_case_0004():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 1, 'quantity': 0}]})

def test_case_0005():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 1, 'quantity': 101}]})

def test_case_0006():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': -1, 'coupon': 'NONE', 'customer_tier': 'regular'})

def test_case_0007():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 100, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0008():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 100, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0009():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 0, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 0

def test_case_0010():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 199999, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 199999

def test_case_0011():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 200000, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 180000

def test_case_0012():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 2000000, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 1805000

def test_case_0013():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 499999, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 499999

def test_case_0014():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 500000, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 436500

def test_case_0015():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': -1, 'region': 'local', 'weight': 1})

def test_case_0016():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 0, 'region': 'INVALID', 'weight': 1})

def test_case_0017():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'local', 'weight': 0})

def test_case_0018():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'local', 'weight': 31})

def test_case_0019():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'local', 'weight': 3}) == 0

def test_case_0020():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 499999, 'region': 'local', 'weight': 1}) == 20000

def test_case_0021():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'remote', 'weight': 3}) == 45000

def test_case_0022():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 0, 'region': 'remote', 'weight': 30}) == 180000

def test_case_0023():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': -1, 'category': 'standard'})

def test_case_0024():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 0, 'category': 'INVALID'})

def test_case_0025():
    assert getattr(subject, 'calculate_tax')(**{'amount': 101, 'category': 'standard'}) == 10

def test_case_0026():
    assert getattr(subject, 'calculate_tax')(**{'amount': 19, 'category': 'reduced'}) == 0

def test_case_0027():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1000, 'category': 'exempt'}) == 0

def test_case_0028():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'local', 'weight': 1, 'category': 'standard'}}) == 0

def test_case_0029():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 250000, 'quantity': 2}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'local', 'weight': 3, 'category': 'standard'}}) == 505150

def test_case_0030():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 1, 'category': 'standard'}})

def test_case_0031():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': -1, 'returned_amount': 0, 'days_since_delivery': 0, 'damaged': False})

def test_case_0032():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': 1000, 'returned_amount': -1, 'days_since_delivery': 0, 'damaged': False})

def test_case_0033():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': 1000, 'returned_amount': 1001, 'days_since_delivery': 0, 'damaged': False})

def test_case_0034():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': 1000, 'returned_amount': 999, 'days_since_delivery': -1, 'damaged': False})

def test_case_0035():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1000, 'returned_amount': 999, 'days_since_delivery': 30, 'damaged': False}) == 900

def test_case_0036():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1000, 'returned_amount': 999, 'days_since_delivery': 30, 'damaged': True}) == 999

def test_case_0037():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1000, 'returned_amount': 999, 'days_since_delivery': 31, 'damaged': True}) == 0
