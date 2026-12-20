import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/pilot-v2-ablation/guided/seed-1/round-2/execution/subject.py')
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
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': -1, 'quantity': 1}]})

def test_case_0007():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 199999, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 199999

def test_case_0008():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'local', 'weight': 30}) == 0

def test_case_0009():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 0, 'category': 'unknown'})

def test_case_0010():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'remote', 'weight': 2, 'category': 'exempt'}}) == 0

def test_case_0011():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 109, 'returned_amount': 109, 'days_since_delivery': 30, 'damaged': True}) == 109

def test_case_0012():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 499999, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 499999

def test_case_0013():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 0, 'coupon': 'UNKNOWN', 'customer_tier': 'regular'})

def test_case_0014():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 500000, 'region': 'international', 'weight': 1})

def test_case_0015():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': -1, 'category': 'exempt'})

def test_case_0016():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': 100, 'returned_amount': 101, 'days_since_delivery': 31, 'damaged': True})

def test_case_0017():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 100, 'returned_amount': 100, 'days_since_delivery': 31, 'damaged': True}) == 0
