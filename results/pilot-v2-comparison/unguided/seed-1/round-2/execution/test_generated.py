import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/pilot-v2-mutation/unguided/seed-1/round-2/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 0, 'quantity': 100}, {'price': 1, 'quantity': 101}]})

def test_case_0001():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1234567, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 1077839

def test_case_0002():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'local', 'weight': 31})

def test_case_0003():
    assert getattr(subject, 'calculate_tax')(**{'amount': 119, 'category': 'reduced'}) == 5

def test_case_0004():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 250000, 'quantity': 2}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'local', 'weight': 3, 'category': 'standard'}}) == 505150

def test_case_0005():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 109, 'returned_amount': 109, 'days_since_delivery': 30, 'damaged': False}) == 99

def test_case_0006():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 1000000000000, 'quantity': 100}, {'price': 0, 'quantity': 1}, {'price': 7, 'quantity': 3}]}) == 100000000000021

def test_case_0007():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 199999, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 194000

def test_case_0008():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'remote', 'weight': 30}) == 180000

def test_case_0009():
    assert getattr(subject, 'calculate_tax')(**{'amount': 999999999999, 'category': 'standard'}) == 99999999999

def test_case_0010():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'local', 'weight': 1, 'category': 'unknown'}})

def test_case_0011():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1000, 'returned_amount': 1000, 'days_since_delivery': 31, 'damaged': True}) == 0

def test_case_0012():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 10, 'quantity': 1}, {'price': -1, 'quantity': 2}]})

def test_case_0013():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 499999, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 475000

def test_case_0014():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'local', 'weight': 30}) == 0

def test_case_0015():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': -1, 'category': 'exempt'})

def test_case_0016():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'remote', 'weight': 30, 'category': 'standard'}}) == 0

def test_case_0017():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 200, 'returned_amount': 123, 'days_since_delivery': 0, 'damaged': True}) == 123
