import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/baseline-v2/random/seed-4/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 324999, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 324999

def test_case_0001():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 377743, 'quantity': 35}, {'price': 181050, 'quantity': 13}, {'price': 274431, 'quantity': 27}, {'price': 26884, 'quantity': 82}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'local', 'weight': 10, 'category': 'exempt'}}) == 23881841

def test_case_0002():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 868107, 'returned_amount': 444313, 'days_since_delivery': 37, 'damaged': False}) == 0

def test_case_0003():
    assert getattr(subject, 'calculate_tax')(**{'amount': 97143, 'category': 'exempt'}) == 0

def test_case_0004():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1171319, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 1017754

def test_case_0005():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1462326, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 1389210

def test_case_0006():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 93946, 'returned_amount': 59608, 'days_since_delivery': 9, 'damaged': False}) == 53648

def test_case_0007():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 889091, 'region': 'local', 'weight': 3}) == 0

def test_case_0008():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'remote', 'weight': 2, 'category': 'standard'}})

def test_case_0009():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 883364, 'returned_amount': 465044, 'days_since_delivery': 14, 'damaged': False}) == 418540

def test_case_0010():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1102423, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 972351

def test_case_0011():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 42469, 'quantity': 63}, {'price': 406293, 'quantity': 11}, {'price': 450999, 'quantity': 26}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'remote', 'weight': 30, 'category': 'exempt'}}) == 18012207

def test_case_0012():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1608138, 'returned_amount': 565058, 'days_since_delivery': 41, 'damaged': True}) == 0

def test_case_0013():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 442907, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 398617

def test_case_0014():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 21, 'category': 'INVALID'}})

def test_case_0015():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0016():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 799345, 'region': 'remote', 'weight': 14}) == 100000

def test_case_0017():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 383654, 'quantity': 65}, {'price': 455031, 'quantity': 53}, {'price': 465817, 'quantity': 8}, {'price': 205365, 'quantity': 81}]}) == 69415254

def test_case_0018():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1359172, 'region': 'INVALID', 'weight': 7})

def test_case_0019():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 22, 'category': 'reduced'}})

def test_case_0020():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1285553, 'returned_amount': 927077, 'days_since_delivery': 24, 'damaged': True}) == 927077

def test_case_0021():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1696641, 'region': 'remote', 'weight': 12}) == 90000

def test_case_0022():
    assert getattr(subject, 'calculate_tax')(**{'amount': 779916, 'category': 'standard'}) == 77991

def test_case_0023():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1203480, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 1203480

def test_case_0024():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 513628, 'quantity': 90}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'local', 'weight': 20, 'category': 'INVALID'}})

def test_case_0025():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 385649, 'region': 'remote', 'weight': 24}) == 150000

def test_case_0026():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 627496, 'returned_amount': 139084, 'days_since_delivery': 2, 'damaged': True}) == 139084

def test_case_0027():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1575606, 'category': 'standard'}) == 157560

def test_case_0028():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 156443, 'quantity': 83}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 23, 'category': 'standard'}})

def test_case_0029():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1064499, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0030():
    assert getattr(subject, 'calculate_tax')(**{'amount': 58827, 'category': 'standard'}) == 5882

def test_case_0031():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 999718, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0032():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 374116, 'quantity': 39}, {'price': 433491, 'quantity': 76}, {'price': 39033, 'quantity': 80}]}) == 50658480

def test_case_0033():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1496338, 'returned_amount': 90504, 'days_since_delivery': 30, 'damaged': True}) == 90504

def test_case_0034():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 74809, 'quantity': 43}]}) == 3216787

def test_case_0035():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'remote', 'weight': 9, 'category': 'reduced'}}) == 0

def test_case_0036():
    assert getattr(subject, 'calculate_tax')(**{'amount': 626569, 'category': 'exempt'}) == 0

def test_case_0037():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1945504, 'category': 'exempt'}) == 0

def test_case_0038():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1590224, 'category': 'reduced'}) == 79511

def test_case_0039():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1672563, 'returned_amount': 662907, 'days_since_delivery': 17, 'damaged': True}) == 662907

def test_case_0040():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 73096, 'returned_amount': 42521, 'days_since_delivery': 39, 'damaged': False}) == 0

def test_case_0041():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1775996, 'returned_amount': 418545, 'days_since_delivery': 7, 'damaged': False}) == 376691

def test_case_0042():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1590723, 'category': 'reduced'}) == 79536

def test_case_0043():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 402330, 'quantity': 46}, {'price': 561589, 'quantity': 90}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'remote', 'weight': 11, 'category': 'reduced'}}) == 70310769

def test_case_0044():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1678500, 'region': 'local', 'weight': 24}) == 0

def test_case_0045():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1253261, 'returned_amount': 1170823, 'days_since_delivery': 2, 'damaged': True}) == 1170823

def test_case_0046():
    assert getattr(subject, 'calculate_tax')(**{'amount': 379796, 'category': 'standard'}) == 37979

def test_case_0047():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'local', 'weight': 27, 'category': 'exempt'}}) == 0

def test_case_0048():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1851973, 'returned_amount': 1316277, 'days_since_delivery': 37, 'damaged': True}) == 0

def test_case_0049():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 293358, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 278691

def test_case_0050():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1449026, 'region': 'remote', 'weight': 26}) == 160000

def test_case_0051():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 454430, 'quantity': 86}]}) == 39080980

def test_case_0052():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 284154, 'returned_amount': 54535, 'days_since_delivery': 32, 'damaged': False}) == 0

def test_case_0053():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 290542, 'quantity': 17}, {'price': 123930, 'quantity': 74}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'local', 'weight': 2, 'category': 'exempt'}}) == 14110034

def test_case_0054():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1216676, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 1180176

def test_case_0055():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 612494, 'region': 'INVALID', 'weight': 10})

def test_case_0056():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1818443, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 1763890

def test_case_0057():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 823024, 'returned_amount': 171897, 'days_since_delivery': 26, 'damaged': True}) == 171897

def test_case_0058():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 392126, 'quantity': 43}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'local', 'weight': 22, 'category': 'exempt'}}) == 16307076

def test_case_0059():
    assert getattr(subject, 'calculate_tax')(**{'amount': 330659, 'category': 'standard'}) == 33065

def test_case_0060():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 841661, 'coupon': 'FLAT50', 'customer_tier': 'INVALID'})

def test_case_0061():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1287991, 'returned_amount': 387019, 'days_since_delivery': 29, 'damaged': True}) == 387019

def test_case_0062():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 442445, 'quantity': 56}, {'price': 438188, 'quantity': 68}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 27, 'category': 'exempt'}})

def test_case_0063():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1503513, 'coupon': 'INVALID', 'customer_tier': 'silver'})

def test_case_0064():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 94210, 'returned_amount': 266, 'days_since_delivery': 13, 'damaged': False}) == 240

def test_case_0065():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1665645, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 1665645

def test_case_0066():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1668894, 'category': 'exempt'}) == 0

def test_case_0067():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 354790, 'quantity': 84}], 'coupon': 'NONE', 'customer_tier': 'gold', 'region': 'remote', 'weight': 6, 'category': 'standard'}}) == 31203466

def test_case_0068():
    assert getattr(subject, 'calculate_tax')(**{'amount': 433840, 'category': 'exempt'}) == 0

def test_case_0069():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 518011, 'returned_amount': 448429, 'days_since_delivery': 39, 'damaged': False}) == 0

def test_case_0070():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1943455, 'region': 'INVALID', 'weight': 12})

def test_case_0071():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1059969, 'returned_amount': 966458, 'days_since_delivery': 42, 'damaged': True}) == 0

def test_case_0072():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 760231, 'returned_amount': 627802, 'days_since_delivery': 9, 'damaged': False}) == 565022

def test_case_0073():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 199593, 'quantity': 62}, {'price': 256732, 'quantity': 21}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 2, 'category': 'reduced'}})

def test_case_0074():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 134106, 'quantity': 78}, {'price': 180039, 'quantity': 46}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 20, 'category': 'standard'}})

def test_case_0075():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1378767, 'region': 'INVALID', 'weight': 31})

def test_case_0076():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 9569, 'quantity': 20}, {'price': 401649, 'quantity': 65}], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 11, 'category': 'standard'}})

def test_case_0077():
    assert getattr(subject, 'calculate_tax')(**{'amount': 700109, 'category': 'standard'}) == 70010

def test_case_0078():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 350130, 'quantity': 32}, {'price': 59899, 'quantity': 16}, {'price': 392608, 'quantity': 6}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 15, 'category': 'exempt'}})

def test_case_0079():
    assert getattr(subject, 'calculate_tax')(**{'amount': 853612, 'category': 'exempt'}) == 0

def test_case_0080():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1034213, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 982503

def test_case_0081():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 229012, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0082():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1833280, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 1694116

def test_case_0083():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 216659, 'category': 'INVALID'})

def test_case_0084():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1785073, 'category': 'exempt'}) == 0

def test_case_0085():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 783424, 'returned_amount': 574492, 'days_since_delivery': 21, 'damaged': True}) == 574492

def test_case_0086():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 159365, 'coupon': 'FLAT50', 'customer_tier': 'INVALID'})

def test_case_0087():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 922298, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 805167

def test_case_0088():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 23, 'category': 'reduced'}})

def test_case_0089():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 761919, 'category': 'INVALID'})

def test_case_0090():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1818432, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 1632511

def test_case_0091():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1453162, 'returned_amount': 898398, 'days_since_delivery': 5, 'damaged': True}) == 898398

def test_case_0092():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 358513, 'region': 'local', 'weight': 1}) == 20000

def test_case_0093():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 992313, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 893082

def test_case_0094():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 4821, 'quantity': 68}, {'price': 465648, 'quantity': 85}, {'price': 270761, 'quantity': 101}, {'price': 1196, 'quantity': 67}]})

def test_case_0095():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1187631, 'category': 'INVALID'})

def test_case_0096():
    assert getattr(subject, 'calculate_tax')(**{'amount': 569374, 'category': 'exempt'}) == 0

def test_case_0097():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 377694, 'region': 'INVALID', 'weight': 30})

def test_case_0098():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1479404, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 1386522
