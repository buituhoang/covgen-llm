import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/api-gpt61-check/random/seed-2/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0001():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 451588, 'quantity': 81}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 17, 'category': 'standard'}})

def test_case_0002():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 483607, 'region': 'remote', 'weight': 11}) == 85000

def test_case_0003():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1801382, 'category': 'reduced'}) == 90069

def test_case_0004():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1621065, 'returned_amount': 1006141, 'days_since_delivery': 18, 'damaged': False}) == 905527

def test_case_0005():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1561922, 'returned_amount': 222626, 'days_since_delivery': 2, 'damaged': True}) == 222626

def test_case_0006():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1729619, 'region': 'remote', 'weight': 2}) == 40000

def test_case_0007():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 782441, 'returned_amount': 268109, 'days_since_delivery': 7, 'damaged': True}) == 268109

def test_case_0008():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 8799, 'returned_amount': 5638, 'days_since_delivery': 38, 'damaged': True}) == 0

def test_case_0009():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1156585, 'region': 'remote', 'weight': 9}) == 75000

def test_case_0010():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 18908, 'quantity': 89}, {'price': 585052, 'quantity': 17}, {'price': 59538, 'quantity': 32}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'local', 'weight': 6, 'category': 'INVALID'}})

def test_case_0011():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 525924, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 510147

def test_case_0012():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 806884, 'coupon': 'INVALID', 'customer_tier': 'silver'})

def test_case_0013():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 455822, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0014():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1391023, 'category': 'exempt'}) == 0

def test_case_0015():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 11174, 'returned_amount': 4657, 'days_since_delivery': 0, 'damaged': False}) == 4192

def test_case_0016():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 459621, 'region': 'local', 'weight': 23}) == 125000

def test_case_0017():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 533015, 'category': 'INVALID'})

def test_case_0018():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 45276, 'quantity': 92}, {'price': 522136, 'quantity': 37}, {'price': 374953, 'quantity': 58}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'remote', 'weight': 30, 'category': 'INVALID'}})

def test_case_0019():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1251066, 'category': 'standard'}) == 125106

def test_case_0020():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1674722, 'category': 'INVALID'})

def test_case_0021():
    assert getattr(subject, 'calculate_tax')(**{'amount': 235027, 'category': 'reduced'}) == 11751

def test_case_0022():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 925227, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0023():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1148353, 'category': 'reduced'}) == 57417

def test_case_0024():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 35938, 'region': 'INVALID', 'weight': 24})

def test_case_0025():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1187185, 'region': 'INVALID', 'weight': 13})

def test_case_0026():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 351157, 'quantity': 58}, {'price': 279911, 'quantity': 64}, {'price': 482680, 'quantity': 3}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'remote', 'weight': 16, 'category': 'reduced'}}) == 40523520

def test_case_0027():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 980191, 'category': 'INVALID'})

def test_case_0028():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 699834, 'returned_amount': 677702, 'days_since_delivery': 18, 'damaged': False}) == 609932

def test_case_0029():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 9, 'category': 'standard'}})

def test_case_0030():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 548018, 'quantity': 35}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 24, 'category': 'exempt'}})

def test_case_0031():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1876054, 'region': 'INVALID', 'weight': 13})

def test_case_0032():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 746790, 'category': 'INVALID'})

def test_case_0033():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 366528, 'returned_amount': 135224, 'days_since_delivery': 21, 'damaged': False}) == 121702

def test_case_0034():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1873940, 'category': 'standard'}) == 187394

def test_case_0035():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 8792, 'quantity': 69}, {'price': 335954, 'quantity': 30}, {'price': 408850, 'quantity': 69}]}) == 38895918

def test_case_0036():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 524656, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 498424

def test_case_0037():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 673138, 'region': 'INVALID', 'weight': 25})

def test_case_0038():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 571086, 'quantity': 79}, {'price': 94944, 'quantity': 75}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 29, 'category': 'reduced'}})

def test_case_0039():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1402353, 'region': 'local', 'weight': 1}) == 0

def test_case_0040():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': 418606, 'returned_amount': 286341, 'days_since_delivery': -1, 'damaged': False})

def test_case_0041():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1313606, 'returned_amount': 795095, 'days_since_delivery': 20, 'damaged': False}) == 715586

def test_case_0042():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 897014, 'returned_amount': 136735, 'days_since_delivery': 24, 'damaged': False}) == 123062

def test_case_0043():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1179568, 'region': 'remote', 'weight': 18}) == 120000

def test_case_0044():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1473550, 'returned_amount': 996461, 'days_since_delivery': 33, 'damaged': True}) == 0

def test_case_0045():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1599874, 'returned_amount': 193528, 'days_since_delivery': 42, 'damaged': False}) == 0

def test_case_0046():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 954958, 'returned_amount': 311864, 'days_since_delivery': 41, 'damaged': True}) == 0

def test_case_0047():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1648857, 'returned_amount': 938831, 'days_since_delivery': 28, 'damaged': False}) == 844948

def test_case_0048():
    assert getattr(subject, 'calculate_tax')(**{'amount': 402925, 'category': 'reduced'}) == 20146

def test_case_0049():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1654556, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 1604920

def test_case_0050():
    assert getattr(subject, 'calculate_tax')(**{'amount': 879443, 'category': 'reduced'}) == 43972

def test_case_0051():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1004119, 'returned_amount': 839685, 'days_since_delivery': 14, 'damaged': True}) == 839685

def test_case_0052():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 238170, 'quantity': 25}, {'price': 351173, 'quantity': 75}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 13, 'category': 'standard'}})

def test_case_0053():
    assert getattr(subject, 'calculate_tax')(**{'amount': 955850, 'category': 'exempt'}) == 0

def test_case_0054():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 94897, 'quantity': 77}, {'price': 569934, 'quantity': 86}, {'price': 3755, 'quantity': 6}, {'price': 406051, 'quantity': 90}], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 17, 'category': 'standard'}})

def test_case_0055():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'remote', 'weight': 1, 'category': 'standard'}})

def test_case_0056():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 303787, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 303787

def test_case_0057():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1934791, 'region': 'local', 'weight': 22}) == 0

def test_case_0058():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1410256, 'region': 'INVALID', 'weight': 27})

def test_case_0059():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'remote', 'weight': 1, 'category': 'standard'}}) == 0

def test_case_0060():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 116244, 'quantity': 76}, {'price': 70881, 'quantity': 31}]}) == 11031855

def test_case_0061():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 542572, 'quantity': 67}, {'price': 422724, 'quantity': 54}, {'price': 132780, 'quantity': 19}, {'price': 447626, 'quantity': 16}]}) == 68864256

def test_case_0062():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 392510, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0063():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1303464, 'category': 'INVALID'})

def test_case_0064():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 516410, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0065():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 347227, 'returned_amount': 77019, 'days_since_delivery': 13, 'damaged': True}) == 77019

def test_case_0066():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1196093, 'category': 'exempt'}) == 0

def test_case_0067():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 664430, 'coupon': 'INVALID', 'customer_tier': 'silver'})

def test_case_0068():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1265116, 'category': 'INVALID'})

def test_case_0069():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 700401, 'category': 'INVALID'})

def test_case_0070():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 253483, 'quantity': 46}, {'price': 389832, 'quantity': 23}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'local', 'weight': 29, 'category': 'reduced'}}) == 20906092

def test_case_0071():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 1633, 'quantity': 51}], 'coupon': 'INVALID', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 11, 'category': 'reduced'}})

def test_case_0072():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1633292, 'category': 'standard'}) == 163329

def test_case_0073():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 382778, 'quantity': 60}, {'price': 398920, 'quantity': 15}, {'price': 79825, 'quantity': 59}, {'price': 184389, 'quantity': 18}]}) == 36979157

def test_case_0074():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1147055, 'region': 'remote', 'weight': 8}) == 70000

def test_case_0075():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 481577, 'quantity': 100}, {'price': 65477, 'quantity': 19}]}) == 49401763

def test_case_0076():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 108648, 'quantity': 47}, {'price': 75128, 'quantity': 64}]}) == 9914648

def test_case_0077():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1579627, 'region': 'INVALID', 'weight': 31})

def test_case_0078():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1867554, 'region': 'local', 'weight': 5}) == 0

def test_case_0079():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 599362, 'quantity': 92}]}) == 55141304

def test_case_0080():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 246596, 'region': 'INVALID', 'weight': 24})

def test_case_0081():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 129929, 'quantity': 11}, {'price': 539426, 'quantity': 73}, {'price': 185913, 'quantity': 25}, {'price': 75827, 'quantity': 68}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 15, 'category': 'reduced'}})

def test_case_0082():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 657738, 'category': 'INVALID'})

def test_case_0083():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1955202, 'region': 'local', 'weight': 6}) == 0

def test_case_0084():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 1540, 'quantity': 88}, {'price': 100645, 'quantity': 4}, {'price': 199091, 'quantity': 55}]}) == 11488105

def test_case_0085():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 323985, 'quantity': 72}, {'price': 436554, 'quantity': 63}], 'coupon': 'INVALID', 'customer_tier': 'gold', 'region': 'remote', 'weight': 11, 'category': 'INVALID'}})

def test_case_0086():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 565421, 'quantity': 9}, {'price': 590655, 'quantity': 1}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 5, 'category': 'INVALID'}})

def test_case_0087():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1540552, 'region': 'remote', 'weight': 8}) == 70000

def test_case_0088():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 390142, 'region': 'remote', 'weight': 2}) == 40000

def test_case_0089():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 117222, 'returned_amount': 102632, 'days_since_delivery': 30, 'damaged': True}) == 102632

def test_case_0090():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 306782, 'quantity': 93}, {'price': 48623, 'quantity': 59}], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 13, 'category': 'exempt'}})

def test_case_0091():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 11794, 'quantity': 53}, {'price': 237124, 'quantity': 23}]}) == 6078934

def test_case_0092():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 160462, 'quantity': 2}, {'price': 31858, 'quantity': 46}, {'price': 224362, 'quantity': 87}, {'price': 593514, 'quantity': 97}]}) == 78876744

def test_case_0093():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 552659, 'quantity': 3}, {'price': 162446, 'quantity': 3}, {'price': 309656, 'quantity': 32}, {'price': 125728, 'quantity': 2}]}) == 12305763

def test_case_0094():
    assert getattr(subject, 'calculate_tax')(**{'amount': 495862, 'category': 'standard'}) == 49586

def test_case_0095():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 49461, 'quantity': 27}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 0, 'category': 'reduced'}})

def test_case_0096():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 276364, 'region': 'remote', 'weight': 31})
