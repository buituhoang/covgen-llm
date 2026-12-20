import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/api-gpt61-check/random/seed-1/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 440306, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0001():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 64150, 'region': 'INVALID', 'weight': 0})

def test_case_0002():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 459157, 'quantity': 63}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'local', 'weight': 14, 'category': 'INVALID'}})

def test_case_0003():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 21, 'category': 'INVALID'}})

def test_case_0004():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 529827, 'quantity': 50}, {'price': 36201, 'quantity': 61}, {'price': 254530, 'quantity': 95}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 11, 'category': 'exempt'}})

def test_case_0005():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 353567, 'returned_amount': 263316, 'days_since_delivery': 13, 'damaged': True}) == 263316

def test_case_0006():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1907893, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 1857893

def test_case_0007():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 209545, 'quantity': 64}, {'price': 433480, 'quantity': 62}, {'price': 374120, 'quantity': 53}, {'price': 362888, 'quantity': 0}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 1, 'category': 'reduced'}})

def test_case_0008():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 267694, 'quantity': 4}, {'price': 73874, 'quantity': 10}, {'price': 17500, 'quantity': 57}, {'price': 15266, 'quantity': 96}]}) == 4272552

def test_case_0009():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1492311, 'coupon': 'FLAT50', 'customer_tier': 'INVALID'})

def test_case_0010():
    assert getattr(subject, 'calculate_tax')(**{'amount': 228088, 'category': 'standard'}) == 22808

def test_case_0011():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 467316, 'quantity': 90}]}) == 42058440

def test_case_0012():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 872776, 'returned_amount': 592382, 'days_since_delivery': 15, 'damaged': True}) == 592382

def test_case_0013():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 39757, 'quantity': 75}, {'price': 228159, 'quantity': 72}, {'price': 483237, 'quantity': 21}, {'price': 533591, 'quantity': 4}]}) == 31691564

def test_case_0014():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1798384, 'returned_amount': 687321, 'days_since_delivery': 35, 'damaged': True}) == 0

def test_case_0015():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1917728, 'region': 'local', 'weight': 2}) == 0

def test_case_0016():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 713628, 'region': 'local', 'weight': 31})

def test_case_0017():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 76747, 'quantity': 48}, {'price': 154484, 'quantity': 16}, {'price': 357455, 'quantity': 14}]}) == 11159970

def test_case_0018():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 119868, 'quantity': 58}, {'price': 290646, 'quantity': 13}, {'price': 47973, 'quantity': 37}, {'price': 12982, 'quantity': 78}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'remote', 'weight': 7, 'category': 'standard'}}) == 14935172

def test_case_0019():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 945622, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 825529

def test_case_0020():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 500180, 'quantity': 40}, {'price': 104992, 'quantity': 26}], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'local', 'weight': 0, 'category': 'exempt'}})

def test_case_0021():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1261324, 'category': 'INVALID'})

def test_case_0022():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 322248, 'quantity': 25}], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'remote', 'weight': 5, 'category': 'INVALID'}})

def test_case_0023():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1776569, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 1674772

def test_case_0024():
    assert getattr(subject, 'calculate_tax')(**{'amount': 562169, 'category': 'exempt'}) == 0

def test_case_0025():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1051573, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 1001573

def test_case_0026():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1487559, 'region': 'local', 'weight': 9}) == 0

def test_case_0027():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1499094, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 1329140

def test_case_0028():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 11393, 'quantity': 50}, {'price': 355119, 'quantity': 21}, {'price': 270499, 'quantity': 62}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'local', 'weight': 22, 'category': 'reduced'}})

def test_case_0029():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1019207, 'region': 'INVALID', 'weight': 20})

def test_case_0030():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1494945, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0031():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1470695, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0032():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'gold', 'region': 'remote', 'weight': 10, 'category': 'standard'}})

def test_case_0033():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 291767, 'region': 'local', 'weight': 24}) == 130000

def test_case_0034():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 619656, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 552567

def test_case_0035():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 254005, 'quantity': 33}, {'price': 216640, 'quantity': 22}, {'price': 298614, 'quantity': 18}, {'price': 568683, 'quantity': 25}]}) == 32740372

def test_case_0036():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 598258, 'quantity': 49}]}) == 29314642

def test_case_0037():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 391880, 'quantity': 73}, {'price': 326369, 'quantity': 55}, {'price': 527466, 'quantity': 86}, {'price': 374150, 'quantity': 97}]}) == 128212161

def test_case_0038():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1332808, 'region': 'INVALID', 'weight': 26})

def test_case_0039():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1225633, 'region': 'INVALID', 'weight': 15})

def test_case_0040():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 969032, 'returned_amount': 873436, 'days_since_delivery': 15, 'damaged': False}) == 786093

def test_case_0041():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1238652, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0042():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1858129, 'returned_amount': 700333, 'days_since_delivery': 16, 'damaged': True}) == 700333

def test_case_0043():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 386093, 'quantity': 59}, {'price': 536365, 'quantity': 71}, {'price': 52157, 'quantity': 21}, {'price': 311296, 'quantity': 83}]}) == 87794267

def test_case_0044():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 844309, 'region': 'local', 'weight': 17}) == 0

def test_case_0045():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 274709, 'quantity': 58}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'local', 'weight': 28, 'category': 'exempt'}}) == 15358129

def test_case_0046():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 391666, 'returned_amount': 23581, 'days_since_delivery': 2, 'damaged': True}) == 23581

def test_case_0047():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1036957, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0048():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 792500, 'category': 'INVALID'})

def test_case_0049():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1864011, 'returned_amount': 803517, 'days_since_delivery': 36, 'damaged': False}) == 0

def test_case_0050():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 812166, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 730950

def test_case_0051():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0052():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1713661, 'category': 'exempt'}) == 0

def test_case_0053():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 183789, 'quantity': 44}, {'price': 449286, 'quantity': 77}, {'price': 587471, 'quantity': 81}, {'price': 547535, 'quantity': 7}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 12, 'category': 'INVALID'}})

def test_case_0054():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1050941, 'returned_amount': 776476, 'days_since_delivery': 5, 'damaged': False}) == 698829

def test_case_0055():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 557280, 'quantity': 4}]}) == 2229120

def test_case_0056():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 121974, 'region': 'INVALID', 'weight': 8})

def test_case_0057():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 257309, 'quantity': 64}, {'price': 584241, 'quantity': 26}, {'price': 346141, 'quantity': 43}]}) == 46542105

def test_case_0058():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 816291, 'region': 'remote', 'weight': 22}) == 140000

def test_case_0059():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1645649, 'returned_amount': 686951, 'days_since_delivery': 35, 'damaged': True}) == 0

def test_case_0060():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 798023, 'category': 'INVALID'})

def test_case_0061():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 713977, 'region': 'local', 'weight': 16}) == 0

def test_case_0062():
    assert getattr(subject, 'calculate_tax')(**{'amount': 548818, 'category': 'reduced'}) == 27440

def test_case_0063():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 892219, 'category': 'INVALID'})

def test_case_0064():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1566116, 'coupon': 'INVALID', 'customer_tier': 'INVALID'})

def test_case_0065():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1074772, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 973534

def test_case_0066():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1229491, 'region': 'remote', 'weight': 0})

def test_case_0067():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 804081, 'region': 'remote', 'weight': 23}) == 145000

def test_case_0068():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 371715, 'quantity': 18}, {'price': 435361, 'quantity': 18}, {'price': 19044, 'quantity': 22}]}) == 14946336

def test_case_0069():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 135142, 'returned_amount': 33938, 'days_since_delivery': 12, 'damaged': True}) == 33938

def test_case_0070():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 216561, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 210065

def test_case_0071():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1942043, 'category': 'exempt'}) == 0

def test_case_0072():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 617082, 'returned_amount': 532485, 'days_since_delivery': 30, 'damaged': False}) == 479237

def test_case_0073():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 502466, 'quantity': 13}, {'price': 156376, 'quantity': 49}, {'price': 210972, 'quantity': 21}, {'price': 546037, 'quantity': 32}]}) == 36098078

def test_case_0074():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1481137, 'returned_amount': 516631, 'days_since_delivery': 25, 'damaged': True}) == 516631

def test_case_0075():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1255132, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 1217479

def test_case_0076():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1256207, 'category': 'reduced'}) == 62810

def test_case_0077():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 60986, 'quantity': 64}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'remote', 'weight': 31, 'category': 'INVALID'}})

def test_case_0078():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': 885552, 'returned_amount': 343555, 'days_since_delivery': -1, 'damaged': True})

def test_case_0079():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 48495, 'region': 'remote', 'weight': 8}) == 70000

def test_case_0080():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 192559, 'region': 'remote', 'weight': 15}) == 105000

def test_case_0081():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 418723, 'quantity': 47}]}) == 19679981

def test_case_0082():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1883912, 'returned_amount': 460098, 'days_since_delivery': 39, 'damaged': False}) == 0

def test_case_0083():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 56558, 'quantity': 76}], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'local', 'weight': 13, 'category': 'INVALID'}})

def test_case_0084():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 555897, 'quantity': 33}, {'price': 496220, 'quantity': 16}], 'coupon': 'NONE', 'customer_tier': 'gold', 'region': 'local', 'weight': 23, 'category': 'standard'}}) == 27466906

def test_case_0085():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1915690, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 1761220

def test_case_0086():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1440647, 'category': 'INVALID'})

def test_case_0087():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 442790, 'quantity': 35}, {'price': 388123, 'quantity': 52}, {'price': 425861, 'quantity': 77}]}) == 68471343

def test_case_0088():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 373594, 'quantity': 70}, {'price': 284061, 'quantity': 100}, {'price': 595825, 'quantity': 83}, {'price': 373730, 'quantity': 60}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'local', 'weight': 22, 'category': 'reduced'}}) == 128672152

def test_case_0089():
    assert getattr(subject, 'calculate_tax')(**{'amount': 911993, 'category': 'exempt'}) == 0

def test_case_0090():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1007169, 'returned_amount': 940892, 'days_since_delivery': 12, 'damaged': False}) == 846803

def test_case_0091():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1645265, 'returned_amount': 1419346, 'days_since_delivery': 28, 'damaged': False}) == 1277412

def test_case_0092():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1198371, 'region': 'local', 'weight': 9}) == 0

def test_case_0093():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 323566, 'returned_amount': 275042, 'days_since_delivery': 5, 'damaged': False}) == 247538

def test_case_0094():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 415809, 'quantity': 81}, {'price': 239458, 'quantity': 68}, {'price': 409774, 'quantity': 0}]})

def test_case_0095():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 84840, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 84840

def test_case_0096():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1174325, 'category': 'standard'}) == 117432

def test_case_0097():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1464955, 'returned_amount': 815977, 'days_since_delivery': 11, 'damaged': False}) == 734380

def test_case_0098():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1771764, 'region': 'INVALID', 'weight': 23})

def test_case_0099():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 28243, 'region': 'remote', 'weight': 14}) == 100000
