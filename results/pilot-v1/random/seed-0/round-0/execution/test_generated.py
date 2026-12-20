import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/api-gpt61-check/random/seed-0/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1740326, 'category': 'reduced'}) == 87016

def test_case_0001():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 154099, 'quantity': 39}, {'price': 103559, 'quantity': 93}, {'price': 77323, 'quantity': 87}, {'price': 346235, 'quantity': 60}], 'coupon': 'NONE', 'customer_tier': 'gold', 'region': 'remote', 'weight': 20, 'category': 'reduced'}}) == 43164194

def test_case_0002():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 14722, 'quantity': 11}, {'price': 418195, 'quantity': 90}, {'price': 1197, 'quantity': 78}, {'price': 517552, 'quantity': 42}]}) == 59630042

def test_case_0003():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0004():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 301629, 'quantity': 56}, {'price': 96082, 'quantity': 76}, {'price': 403597, 'quantity': 40}, {'price': 253866, 'quantity': 37}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'local', 'weight': 16, 'category': 'INVALID'}})

def test_case_0005():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1766766, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0006():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 472448, 'quantity': 63}, {'price': 374726, 'quantity': 10}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 21, 'category': 'reduced'}})

def test_case_0007():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 390132, 'quantity': 101}]})

def test_case_0008():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 77590, 'quantity': 3}, {'price': 130487, 'quantity': 81}, {'price': 197677, 'quantity': 77}, {'price': 125508, 'quantity': 50}], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'local', 'weight': 1, 'category': 'reduced'}}) == 33861183

def test_case_0009():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1964965, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0010():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 211646, 'region': 'remote', 'weight': 22}) == 140000

def test_case_0011():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 169820, 'quantity': 43}]}) == 7302260

def test_case_0012():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 326573, 'quantity': 83}, {'price': 374499, 'quantity': 49}, {'price': 263120, 'quantity': 19}, {'price': 587830, 'quantity': 88}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'remote', 'weight': 2, 'category': 'exempt'}})

def test_case_0013():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 376648, 'quantity': 75}, {'price': 138772, 'quantity': 91}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 5, 'category': 'standard'}})

def test_case_0014():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 939806, 'coupon': 'INVALID', 'customer_tier': 'INVALID'})

def test_case_0015():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1904296, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 1904296

def test_case_0016():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 7114, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 7114

def test_case_0017():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1316253, 'region': 'remote', 'weight': 28}) == 170000

def test_case_0018():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 291932, 'quantity': 2}]}) == 583864

def test_case_0019():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 569111, 'returned_amount': 349603, 'days_since_delivery': 20, 'damaged': False}) == 314643

def test_case_0020():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1223585, 'returned_amount': 607189, 'days_since_delivery': 22, 'damaged': False}) == 546471

def test_case_0021():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 307658, 'quantity': 14}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 11, 'category': 'standard'}}) == 4712933

def test_case_0022():
    assert getattr(subject, 'calculate_tax')(**{'amount': 208456, 'category': 'standard'}) == 20845

def test_case_0023():
    assert getattr(subject, 'calculate_tax')(**{'amount': 633135, 'category': 'standard'}) == 63313

def test_case_0024():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 8231, 'quantity': 12}, {'price': 412936, 'quantity': 71}, {'price': 544213, 'quantity': 37}]}) == 49553109

def test_case_0025():
    assert getattr(subject, 'calculate_tax')(**{'amount': 133918, 'category': 'standard'}) == 13391

def test_case_0026():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 792790, 'returned_amount': 379208, 'days_since_delivery': 33, 'damaged': True}) == 0

def test_case_0027():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 511600, 'quantity': 18}, {'price': 591295, 'quantity': 51}, {'price': 443797, 'quantity': 66}, {'price': 519469, 'quantity': 86}]}) == 113329781

def test_case_0028():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1101229, 'region': 'INVALID', 'weight': 9})

def test_case_0029():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1059060, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0030():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 438136, 'quantity': 61}, {'price': 407443, 'quantity': 77}, {'price': 244916, 'quantity': 2}, {'price': 251, 'quantity': 94}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'remote', 'weight': 4, 'category': 'INVALID'}})

def test_case_0031():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1740510, 'category': 'INVALID'})

def test_case_0032():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 987526, 'returned_amount': 815946, 'days_since_delivery': 8, 'damaged': True}) == 815946

def test_case_0033():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 139147, 'quantity': 80}, {'price': 339644, 'quantity': 13}, {'price': 575817, 'quantity': 83}, {'price': 363506, 'quantity': 24}]}) == 72064087

def test_case_0034():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1640211, 'coupon': 'INVALID', 'customer_tier': 'INVALID'})

def test_case_0035():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 267790, 'quantity': 3}, {'price': 545324, 'quantity': 85}, {'price': 596907, 'quantity': 73}]}) == 90730121

def test_case_0036():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 88112, 'quantity': 13}, {'price': 435830, 'quantity': 8}, {'price': 104029, 'quantity': 53}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 27, 'category': 'INVALID'}})

def test_case_0037():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 73744, 'quantity': 15}, {'price': 376703, 'quantity': 88}]}) == 34256024

def test_case_0038():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 429476, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 429476

def test_case_0039():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 58585, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 55656

def test_case_0040():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1983230, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 1826734

def test_case_0041():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1805593, 'category': 'standard'}) == 180559

def test_case_0042():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1335979, 'returned_amount': 1109827, 'days_since_delivery': 2, 'damaged': False}) == 998845

def test_case_0043():
    assert getattr(subject, 'calculate_tax')(**{'amount': 874984, 'category': 'exempt'}) == 0

def test_case_0044():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 117605, 'quantity': 71}, {'price': 161352, 'quantity': 101}]})

def test_case_0045():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 372628, 'quantity': 59}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 18, 'category': 'standard'}})

def test_case_0046():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 313061, 'quantity': 14}]}) == 4382854

def test_case_0047():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 253401, 'region': 'local', 'weight': 16}) == 90000

def test_case_0048():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 247851, 'returned_amount': 138983, 'days_since_delivery': 14, 'damaged': True}) == 138983

def test_case_0049():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 303763, 'quantity': 36}, {'price': 545084, 'quantity': 17}, {'price': 548467, 'quantity': 80}]}) == 64079256

def test_case_0050():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1461780, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0051():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 109903, 'returned_amount': 81413, 'days_since_delivery': 12, 'damaged': True}) == 81413

def test_case_0052():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1990844, 'region': 'remote', 'weight': 2}) == 40000

def test_case_0053():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1502285, 'returned_amount': 692469, 'days_since_delivery': 23, 'damaged': True}) == 692469

def test_case_0054():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 662849, 'region': 'local', 'weight': 28}) == 0

def test_case_0055():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1971394, 'category': 'reduced'}) == 98569

def test_case_0056():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 244384, 'quantity': 78}]}) == 19061952

def test_case_0057():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 514013, 'quantity': 32}, {'price': 498756, 'quantity': 27}, {'price': 353572, 'quantity': 34}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'local', 'weight': 22, 'category': 'standard'}}) == 46129903

def test_case_0058():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1932297, 'category': 'standard'}) == 193229

def test_case_0059():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 340936, 'quantity': 32}, {'price': 30228, 'quantity': 66}, {'price': 46505, 'quantity': 24}], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 22, 'category': 'reduced'}})

def test_case_0060():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 151702, 'region': 'remote', 'weight': 28}) == 170000

def test_case_0061():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 322531, 'category': 'INVALID'})

def test_case_0062():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 224992, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 218243

def test_case_0063():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1289478, 'region': 'INVALID', 'weight': 26})

def test_case_0064():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1551618, 'returned_amount': 503600, 'days_since_delivery': 3, 'damaged': False}) == 453240

def test_case_0065():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1227737, 'returned_amount': 53028, 'days_since_delivery': 7, 'damaged': False}) == 47726

def test_case_0066():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 284332, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0067():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 955467, 'region': 'local', 'weight': 10}) == 0

def test_case_0068():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1647037, 'returned_amount': 611797, 'days_since_delivery': 23, 'damaged': True}) == 611797

def test_case_0069():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 660931, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 565097

def test_case_0070():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 565719, 'quantity': 7}, {'price': 158560, 'quantity': 45}]}) == 11095233

def test_case_0071():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_refund')(**{'paid_amount': 818516, 'returned_amount': 179636, 'days_since_delivery': -1, 'damaged': True})

def test_case_0072():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 155364, 'quantity': 10}, {'price': 346082, 'quantity': 30}, {'price': 184835, 'quantity': 31}, {'price': 23041, 'quantity': 21}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 6, 'category': 'INVALID'}})

def test_case_0073():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 187944, 'region': 'INVALID', 'weight': 9})

def test_case_0074():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 956128, 'returned_amount': 414254, 'days_since_delivery': 45, 'damaged': True}) == 0

def test_case_0075():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1551804, 'category': 'reduced'}) == 77590

def test_case_0076():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1687785, 'category': 'exempt'}) == 0

def test_case_0077():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 361318, 'quantity': 46}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'remote', 'weight': 25, 'category': 'INVALID'}})

def test_case_0078():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1989374, 'category': 'standard'}) == 198937

def test_case_0079():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 66360, 'quantity': 84}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 24, 'category': 'INVALID'}})

def test_case_0080():
    assert getattr(subject, 'calculate_tax')(**{'amount': 666746, 'category': 'reduced'}) == 33337

def test_case_0081():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 40142, 'returned_amount': 16330, 'days_since_delivery': 35, 'damaged': True}) == 0

def test_case_0082():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1201961, 'region': 'INVALID', 'weight': 28})

def test_case_0083():
    assert getattr(subject, 'calculate_tax')(**{'amount': 687365, 'category': 'standard'}) == 68736

def test_case_0084():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1740325, 'category': 'INVALID'})

def test_case_0085():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 26621, 'quantity': 40}, {'price': 411720, 'quantity': 16}]}) == 7652360

def test_case_0086():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1479147, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 1479147

def test_case_0087():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 278483, 'quantity': 25}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 16, 'category': 'exempt'}})

def test_case_0088():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 40475, 'quantity': 80}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 4, 'category': 'reduced'}}) == 3344900

def test_case_0089():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1139681, 'category': 'standard'}) == 113968

def test_case_0090():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 382937, 'region': 'remote', 'weight': 12}) == 90000

def test_case_0091():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1259231, 'category': 'standard'}) == 125923

def test_case_0092():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 749961, 'returned_amount': 100982, 'days_since_delivery': 6, 'damaged': True}) == 100982

def test_case_0093():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 371377, 'region': 'remote', 'weight': 29}) == 175000

def test_case_0094():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1358947, 'region': 'remote', 'weight': 22}) == 140000

def test_case_0095():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 25005, 'quantity': 61}, {'price': 417441, 'quantity': 5}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'remote', 'weight': 10, 'category': 'reduced'}}) == 3583729
