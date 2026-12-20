import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/baseline-v2/random/seed-9/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1883866, 'category': 'INVALID'})

def test_case_0001():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 232672, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 209405

def test_case_0002():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 114901, 'returned_amount': 49651, 'days_since_delivery': 30, 'damaged': True}) == 49651

def test_case_0003():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 445355, 'quantity': 94}]}) == 41863370

def test_case_0004():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 12, 'category': 'INVALID'}})

def test_case_0005():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 339192, 'returned_amount': 320405, 'days_since_delivery': 31, 'damaged': True}) == 0

def test_case_0006():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 440466, 'returned_amount': 210852, 'days_since_delivery': 11, 'damaged': True}) == 210852

def test_case_0007():
    assert getattr(subject, 'calculate_tax')(**{'amount': 680964, 'category': 'standard'}) == 68096

def test_case_0008():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 521487, 'quantity': 44}, {'price': 260319, 'quantity': 72}, {'price': 69498, 'quantity': 54}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 23, 'category': 'exempt'}}) == 45486288

def test_case_0009():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0010():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1008554, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 929798

def test_case_0011():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1674389, 'returned_amount': 1320541, 'days_since_delivery': 4, 'damaged': True}) == 1320541

def test_case_0012():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 425498, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0013():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 19, 'category': 'standard'}})

def test_case_0014():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 144128, 'quantity': 13}]}) == 1873664

def test_case_0015():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1251913, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 1251913

def test_case_0016():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 190119, 'quantity': 10}, {'price': 68026, 'quantity': 3}, {'price': 372027, 'quantity': 79}, {'price': 493083, 'quantity': 70}]}) == 66011211

def test_case_0017():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1635745, 'category': 'standard'}) == 163574

def test_case_0018():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1554106, 'region': 'INVALID', 'weight': 12})

def test_case_0019():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 542980, 'quantity': 87}, {'price': 206943, 'quantity': 1}]}) == 47446203

def test_case_0020():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 61455, 'quantity': 87}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'local', 'weight': 11, 'category': 'exempt'}}) == 4984256

def test_case_0021():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 579627, 'coupon': 'FLAT50', 'customer_tier': 'INVALID'})

def test_case_0022():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 96285, 'quantity': 21}, {'price': 332936, 'quantity': 69}]}) == 24994569

def test_case_0023():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1158593, 'category': 'standard'}) == 115859

def test_case_0024():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 74893, 'quantity': 28}], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'local', 'weight': 9, 'category': 'exempt'}}) == 2047004

def test_case_0025():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1189743, 'returned_amount': 382584, 'days_since_delivery': 38, 'damaged': True}) == 0

def test_case_0026():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 9908, 'quantity': 39}], 'coupon': 'NONE', 'customer_tier': 'gold', 'region': 'remote', 'weight': 27, 'category': 'standard'}}) == 568801

def test_case_0027():
    assert getattr(subject, 'calculate_tax')(**{'amount': 307588, 'category': 'exempt'}) == 0

def test_case_0028():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1568318, 'category': 'INVALID'})

def test_case_0029():
    assert getattr(subject, 'calculate_tax')(**{'amount': 917252, 'category': 'exempt'}) == 0

def test_case_0030():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'local', 'weight': 1, 'category': 'standard'}}) == 0

def test_case_0031():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 952172, 'returned_amount': 486854, 'days_since_delivery': 43, 'damaged': True}) == 0

def test_case_0032():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1491026, 'region': 'INVALID', 'weight': 9})

def test_case_0033():
    assert getattr(subject, 'calculate_tax')(**{'amount': 547356, 'category': 'standard'}) == 54735

def test_case_0034():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 432463, 'region': 'remote', 'weight': 7}) == 65000

def test_case_0035():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1159483, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 1124699

def test_case_0036():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1200455, 'returned_amount': 325781, 'days_since_delivery': 31, 'damaged': False}) == 0

def test_case_0037():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1080869, 'region': 'local', 'weight': 20}) == 0

def test_case_0038():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 108888, 'quantity': 7}, {'price': 376344, 'quantity': 93}, {'price': 233603, 'quantity': 52}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 4, 'category': 'INVALID'}})

def test_case_0039():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 354217, 'returned_amount': 318758, 'days_since_delivery': 0, 'damaged': True}) == 318758

def test_case_0040():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1087897, 'region': 'local', 'weight': 28}) == 0

def test_case_0041():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 549894, 'quantity': 84}, {'price': 322982, 'quantity': 18}, {'price': 441561, 'quantity': 23}, {'price': 207721, 'quantity': 39}]}) == 70261794

def test_case_0042():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 122135, 'quantity': 73}, {'price': 534142, 'quantity': 1}, {'price': 298710, 'quantity': 56}], 'coupon': 'NONE', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 10, 'category': 'exempt'}})

def test_case_0043():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 339822, 'quantity': 98}, {'price': 184276, 'quantity': 20}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'remote', 'weight': 30, 'category': 'standard'}}) == 38780290

def test_case_0044():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 268156, 'quantity': 38}, {'price': 62850, 'quantity': 77}, {'price': 412654, 'quantity': 60}, {'price': 72887, 'quantity': 39}]}) == 42631211

def test_case_0045():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1010529, 'returned_amount': 932480, 'days_since_delivery': 17, 'damaged': True}) == 932480

def test_case_0046():
    assert getattr(subject, 'calculate_tax')(**{'amount': 558272, 'category': 'exempt'}) == 0

def test_case_0047():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1460291, 'category': 'reduced'}) == 73014

def test_case_0048():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1145106, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 1062253

def test_case_0049():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1283150, 'region': 'local', 'weight': 1}) == 0

def test_case_0050():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'remote', 'weight': 17, 'category': 'INVALID'}})

def test_case_0051():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 158006, 'quantity': 18}, {'price': 500038, 'quantity': 67}, {'price': 272855, 'quantity': 0}, {'price': 385608, 'quantity': 12}]})

def test_case_0052():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 707883, 'region': 'local', 'weight': 12}) == 0

def test_case_0053():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 194569, 'returned_amount': 24641, 'days_since_delivery': 4, 'damaged': True}) == 24641

def test_case_0054():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 963695, 'region': 'INVALID', 'weight': 22})

def test_case_0055():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 85601, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 85601

def test_case_0056():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1214818, 'coupon': 'NONE', 'customer_tier': 'INVALID'})

def test_case_0057():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 333259, 'quantity': 93}, {'price': 469261, 'quantity': 75}, {'price': 518357, 'quantity': 28}], 'coupon': 'INVALID', 'customer_tier': 'gold', 'region': 'remote', 'weight': 3, 'category': 'INVALID'}})

def test_case_0058():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 974882, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 974882

def test_case_0059():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 289251, 'quantity': 56}, {'price': 432878, 'quantity': 27}, {'price': 416518, 'quantity': 27}, {'price': 306858, 'quantity': 82}]}) == 64294104

def test_case_0060():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1628160, 'returned_amount': 554341, 'days_since_delivery': 28, 'damaged': True}) == 554341

def test_case_0061():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 416647, 'quantity': 6}, {'price': 218034, 'quantity': 54}]}) == 14273718

def test_case_0062():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 993817, 'region': 'local', 'weight': 3}) == 0

def test_case_0063():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 28661, 'quantity': 80}, {'price': 436327, 'quantity': 43}, {'price': 507738, 'quantity': 2}, {'price': 329410, 'quantity': 24}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 24, 'category': 'standard'}})

def test_case_0064():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 890162, 'region': 'remote', 'weight': 12}) == 90000

def test_case_0065():
    assert getattr(subject, 'calculate_tax')(**{'amount': 709588, 'category': 'reduced'}) == 35479

def test_case_0066():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 360998, 'quantity': 7}, {'price': 175939, 'quantity': 37}, {'price': 128172, 'quantity': 64}, {'price': 134425, 'quantity': 1}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 25, 'category': 'reduced'}})

def test_case_0067():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 252178, 'quantity': 64}, {'price': 469025, 'quantity': 28}]}) == 29272092

def test_case_0068():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1785376, 'category': 'standard'}) == 178537

def test_case_0069():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1269617, 'returned_amount': 456280, 'days_since_delivery': 36, 'damaged': False}) == 0

def test_case_0070():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 914570, 'returned_amount': 86362, 'days_since_delivery': 0, 'damaged': False}) == 77726

def test_case_0071():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 122882, 'quantity': 48}, {'price': 166913, 'quantity': 15}, {'price': 102760, 'quantity': 93}, {'price': 167908, 'quantity': 8}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'local', 'weight': 21, 'category': 'standard'}}) == 20488507

def test_case_0072():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 190337, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 190337

def test_case_0073():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1913557, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 1817880

def test_case_0074():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1277805, 'category': 'standard'}) == 127780

def test_case_0075():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1846697, 'returned_amount': 415579, 'days_since_delivery': 8, 'damaged': False}) == 374022

def test_case_0076():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 182854, 'quantity': 91}, {'price': 158597, 'quantity': 101}, {'price': 446796, 'quantity': 30}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'local', 'weight': 6, 'category': 'reduced'}})

def test_case_0077():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 161577, 'quantity': 79}]}) == 12764583

def test_case_0078():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1731011, 'returned_amount': 712932, 'days_since_delivery': 31, 'damaged': False}) == 0

def test_case_0079():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 72360, 'returned_amount': 51872, 'days_since_delivery': 36, 'damaged': True}) == 0

def test_case_0080():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 353266, 'quantity': 45}, {'price': 17222, 'quantity': 35}, {'price': 97408, 'quantity': 19}, {'price': 481146, 'quantity': 83}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 2, 'category': 'INVALID'}})

def test_case_0081():
    assert getattr(subject, 'calculate_tax')(**{'amount': 517099, 'category': 'standard'}) == 51709

def test_case_0082():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1412293, 'category': 'reduced'}) == 70614

def test_case_0083():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 53317, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 51718

def test_case_0084():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 732401, 'returned_amount': 289988, 'days_since_delivery': 40, 'damaged': True}) == 0

def test_case_0085():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1995259, 'returned_amount': 912914, 'days_since_delivery': 43, 'damaged': True}) == 0

def test_case_0086():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1962411, 'region': 'local', 'weight': 26}) == 0

def test_case_0087():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 250488, 'quantity': 51}]}) == 12774888

def test_case_0088():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1901072, 'returned_amount': 608277, 'days_since_delivery': 26, 'damaged': False}) == 547450

def test_case_0089():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 933294, 'category': 'INVALID'})

def test_case_0090():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 31723, 'quantity': 52}, {'price': 495706, 'quantity': 29}, {'price': 121370, 'quantity': 6}]}) == 16753290

def test_case_0091():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1710636, 'returned_amount': 100788, 'days_since_delivery': 40, 'damaged': True}) == 0

def test_case_0092():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 161480, 'quantity': 95}, {'price': 318531, 'quantity': 31}, {'price': 53375, 'quantity': 76}, {'price': 472858, 'quantity': 35}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 28, 'category': 'INVALID'}})
