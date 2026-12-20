import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/baseline-v2/random/seed-6/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'local', 'weight': 9, 'category': 'INVALID'}})

def test_case_0001():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 512586, 'quantity': 25}, {'price': 434116, 'quantity': 68}]}) == 42334538

def test_case_0002():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1331520, 'region': 'local', 'weight': 12}) == 0

def test_case_0003():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1275505, 'returned_amount': 561793, 'days_since_delivery': 18, 'damaged': True}) == 561793

def test_case_0004():
    assert getattr(subject, 'calculate_tax')(**{'amount': 395829, 'category': 'exempt'}) == 0

def test_case_0005():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 388703, 'region': 'local', 'weight': 28}) == 150000

def test_case_0006():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1712391, 'category': 'INVALID'})

def test_case_0007():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 129493, 'quantity': 32}, {'price': 378586, 'quantity': 24}, {'price': 268761, 'quantity': 64}, {'price': 473465, 'quantity': 42}]}) == 50316074

def test_case_0008():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 641042, 'category': 'INVALID'})

def test_case_0009():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1430459, 'returned_amount': 777839, 'days_since_delivery': 22, 'damaged': False}) == 700056

def test_case_0010():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'remote', 'weight': 0, 'category': 'INVALID'}})

def test_case_0011():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 243338, 'quantity': 12}, {'price': 388929, 'quantity': 46}, {'price': 151999, 'quantity': 87}]}) == 34034703

def test_case_0012():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1319521, 'category': 'reduced'}) == 65976

def test_case_0013():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1659543, 'category': 'INVALID'})

def test_case_0014():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 931623, 'returned_amount': 389497, 'days_since_delivery': 1, 'damaged': True}) == 389497

def test_case_0015():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 109189, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0016():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 486591, 'quantity': 95}], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'local', 'weight': 22, 'category': 'standard'}}) == 49323297

def test_case_0017():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1670751, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 1523629

def test_case_0018():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 4994, 'quantity': 100}, {'price': 596549, 'quantity': 49}, {'price': 197284, 'quantity': 97}, {'price': 341062, 'quantity': 48}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'remote', 'weight': 8, 'category': 'reduced'}})

def test_case_0019():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 83616, 'returned_amount': 61891, 'days_since_delivery': 2, 'damaged': True}) == 61891

def test_case_0020():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 987861, 'returned_amount': 81053, 'days_since_delivery': 45, 'damaged': True}) == 0

def test_case_0021():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1763210, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0022():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1226577, 'region': 'remote', 'weight': 7}) == 65000

def test_case_0023():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 5411, 'returned_amount': 3797, 'days_since_delivery': 15, 'damaged': True}) == 3797

def test_case_0024():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 530922, 'returned_amount': 143416, 'days_since_delivery': 18, 'damaged': True}) == 143416

def test_case_0025():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 251472, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0026():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 599327, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 521861

def test_case_0027():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1091104, 'returned_amount': 1023524, 'days_since_delivery': 22, 'damaged': False}) == 921172

def test_case_0028():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1746476, 'returned_amount': 1394388, 'days_since_delivery': 6, 'damaged': True}) == 1394388

def test_case_0029():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 385943, 'region': 'remote', 'weight': 29}) == 175000

def test_case_0030():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 3214, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 3214

def test_case_0031():
    assert getattr(subject, 'calculate_tax')(**{'amount': 848129, 'category': 'exempt'}) == 0

def test_case_0032():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1002904, 'region': 'INVALID', 'weight': 12})

def test_case_0033():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1304509, 'region': 'INVALID', 'weight': 16})

def test_case_0034():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1849791, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 1745798

def test_case_0035():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 462983, 'region': 'INVALID', 'weight': 22})

def test_case_0036():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 213694, 'quantity': 77}, {'price': 460418, 'quantity': 34}, {'price': 229508, 'quantity': 81}, {'price': 59136, 'quantity': 61}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 23, 'category': 'exempt'}})

def test_case_0037():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 170339, 'quantity': 35}, {'price': 63990, 'quantity': 83}, {'price': 528582, 'quantity': 40}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 7, 'category': 'standard'}})

def test_case_0038():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1499291, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 1376827

def test_case_0039():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1625569, 'category': 'standard'}) == 162556

def test_case_0040():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 269747, 'quantity': 62}, {'price': 222972, 'quantity': 8}, {'price': 289052, 'quantity': 97}]}) == 46546134

def test_case_0041():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 511497, 'quantity': 57}, {'price': 338573, 'quantity': 78}, {'price': 476110, 'quantity': 24}, {'price': 185952, 'quantity': 68}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'remote', 'weight': 14, 'category': 'exempt'}}) == 77249338

def test_case_0042():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 201990, 'quantity': 72}, {'price': 236789, 'quantity': 94}, {'price': 28398, 'quantity': 52}, {'price': 255897, 'quantity': 50}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'remote', 'weight': 23, 'category': 'INVALID'}})

def test_case_0043():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1897880, 'region': 'INVALID', 'weight': 11})

def test_case_0044():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 907753, 'category': 'INVALID'})

def test_case_0045():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1739672, 'returned_amount': 1275966, 'days_since_delivery': 32, 'damaged': False}) == 0

def test_case_0046():
    assert getattr(subject, 'calculate_tax')(**{'amount': 628878, 'category': 'standard'}) == 62887

def test_case_0047():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 107833, 'quantity': 71}, {'price': 435625, 'quantity': 61}, {'price': 342490, 'quantity': 60}]}) == 54778668

def test_case_0048():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1455046, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 1362895

def test_case_0049():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1855429, 'returned_amount': 1402770, 'days_since_delivery': 10, 'damaged': False}) == 1262493

def test_case_0050():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 462172, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 448307

def test_case_0051():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 536802, 'quantity': 27}, {'price': 217784, 'quantity': 93}, {'price': 433071, 'quantity': 71}]}) == 65495607

def test_case_0052():
    assert getattr(subject, 'calculate_tax')(**{'amount': 450884, 'category': 'exempt'}) == 0

def test_case_0053():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 856930, 'region': 'INVALID', 'weight': 16})

def test_case_0054():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 815167, 'returned_amount': 130449, 'days_since_delivery': 21, 'damaged': False}) == 117405

def test_case_0055():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1637245, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 1460383

def test_case_0056():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 215, 'quantity': 31}, {'price': 321534, 'quantity': 79}, {'price': 218809, 'quantity': 26}, {'price': 72412, 'quantity': 55}]}) == 35079545

def test_case_0057():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 749638, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 664657

def test_case_0058():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0059():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 443694, 'quantity': 41}, {'price': 468036, 'quantity': 48}, {'price': 587626, 'quantity': 69}, {'price': 258832, 'quantity': 6}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 25, 'category': 'standard'}})

def test_case_0060():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 181489, 'quantity': 12}, {'price': 76234, 'quantity': 12}, {'price': 197034, 'quantity': 26}, {'price': 520999, 'quantity': 86}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 11, 'category': 'standard'}}) == 58298621

def test_case_0061():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1346846, 'category': 'INVALID'})

def test_case_0062():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1759708, 'returned_amount': 1129261, 'days_since_delivery': 45, 'damaged': True}) == 0

def test_case_0063():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 237351, 'quantity': 81}, {'price': 344692, 'quantity': 98}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'remote', 'weight': 25, 'category': 'INVALID'}})

def test_case_0064():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1228863, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0065():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1720195, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 1670195

def test_case_0066():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 219501, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 197551

def test_case_0067():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 470954, 'quantity': 18}], 'coupon': 'INVALID', 'customer_tier': 'gold', 'region': 'local', 'weight': 24, 'category': 'exempt'}})

def test_case_0068():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 747474, 'returned_amount': 118852, 'days_since_delivery': 44, 'damaged': True}) == 0

def test_case_0069():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 961208, 'region': 'remote', 'weight': 23}) == 145000

def test_case_0070():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 67721, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 67721

def test_case_0071():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1110940, 'region': 'local', 'weight': 5}) == 0

def test_case_0072():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 402655, 'quantity': 42}, {'price': 137479, 'quantity': 66}, {'price': 77772, 'quantity': 18}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'local', 'weight': 20, 'category': 'standard'}}) == 30013522

def test_case_0073():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 403414, 'returned_amount': 81654, 'days_since_delivery': 4, 'damaged': True}) == 81654

def test_case_0074():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1796629, 'category': 'exempt'}) == 0

def test_case_0075():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1863995, 'category': 'standard'}) == 186399

def test_case_0076():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 599060, 'quantity': 78}, {'price': 375897, 'quantity': 15}, {'price': 114022, 'quantity': 79}, {'price': 493174, 'quantity': 2}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 11, 'category': 'standard'}})

def test_case_0077():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 448406, 'region': 'remote', 'weight': 5}) == 55000

def test_case_0078():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1582815, 'category': 'reduced'}) == 79140

def test_case_0079():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1157224, 'returned_amount': 678737, 'days_since_delivery': 16, 'damaged': False}) == 610864

def test_case_0080():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 310962, 'quantity': 20}, {'price': 263230, 'quantity': 52}, {'price': 21807, 'quantity': 22}]}) == 20386954

def test_case_0081():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 64773, 'coupon': 'INVALID', 'customer_tier': 'silver'})

def test_case_0082():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 237488, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0083():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 508809, 'region': 'local', 'weight': 18}) == 0

def test_case_0084():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 521644, 'quantity': 82}, {'price': 280978, 'quantity': 76}, {'price': 226972, 'quantity': 63}, {'price': 236110, 'quantity': 5}]}) == 79608922

def test_case_0085():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 525161, 'quantity': 26}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 30, 'category': 'INVALID'}})

def test_case_0086():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1958672, 'region': 'remote', 'weight': 19}) == 125000

def test_case_0087():
    assert getattr(subject, 'calculate_tax')(**{'amount': 284456, 'category': 'standard'}) == 28445

def test_case_0088():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1986876, 'returned_amount': 877250, 'days_since_delivery': 42, 'damaged': True}) == 0

def test_case_0089():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 20, 'category': 'standard'}})

def test_case_0090():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 192844, 'quantity': 78}, {'price': 237716, 'quantity': 35}, {'price': 22384, 'quantity': 75}, {'price': 8061, 'quantity': 59}]}) == 25516291

def test_case_0091():
    assert getattr(subject, 'calculate_tax')(**{'amount': 246637, 'category': 'standard'}) == 24663

def test_case_0092():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 195159, 'quantity': 62}, {'price': 110030, 'quantity': 77}, {'price': 61193, 'quantity': 35}, {'price': 90359, 'quantity': 64}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'local', 'weight': 16, 'category': 'reduced'}}) == 28325907

def test_case_0093():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1434228, 'region': 'remote', 'weight': 11}) == 85000

def test_case_0094():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 21271, 'quantity': 58}, {'price': 64029, 'quantity': 47}, {'price': 47349, 'quantity': 17}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 21, 'category': 'INVALID'}})

def test_case_0095():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1002223, 'category': 'exempt'}) == 0

def test_case_0096():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1181123, 'returned_amount': 792750, 'days_since_delivery': 38, 'damaged': True}) == 0

def test_case_0097():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 632419, 'region': 'local', 'weight': 9}) == 0

def test_case_0098():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1413147, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 1413147
