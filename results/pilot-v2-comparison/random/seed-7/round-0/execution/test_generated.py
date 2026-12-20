import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/baseline-v2/random/seed-7/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 101262, 'region': 'remote', 'weight': 3}) == 45000

def test_case_0001():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 95118, 'quantity': 70}]}) == 6658260

def test_case_0002():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1711540, 'region': 'INVALID', 'weight': 12})

def test_case_0003():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 27, 'category': 'exempt'}})

def test_case_0004():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1635420, 'region': 'INVALID', 'weight': 19})

def test_case_0005():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1957208, 'region': 'local', 'weight': 4}) == 0

def test_case_0006():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 72102, 'quantity': 11}, {'price': 283050, 'quantity': 60}, {'price': 68156, 'quantity': 7}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 24, 'category': 'exempt'}})

def test_case_0007():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'remote', 'weight': 8, 'category': 'reduced'}}) == 0

def test_case_0008():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 583890, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0009():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1742928, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 1560782

def test_case_0010():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1009825, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0011():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 6, 'category': 'exempt'}})

def test_case_0012():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 155765, 'quantity': 81}, {'price': 264510, 'quantity': 44}, {'price': 381852, 'quantity': 60}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 30, 'category': 'INVALID'}})

def test_case_0013():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1348294, 'returned_amount': 190861, 'days_since_delivery': 43, 'damaged': False}) == 0

def test_case_0014():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 175155, 'quantity': 45}, {'price': 233614, 'quantity': 68}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 12, 'category': 'reduced'}})

def test_case_0015():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 372833, 'quantity': 93}, {'price': 30386, 'quantity': 3}, {'price': 292990, 'quantity': 60}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'remote', 'weight': 22, 'category': 'exempt'}}) == 49771826

def test_case_0016():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1012196, 'category': 'standard'}) == 101219

def test_case_0017():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 841769, 'returned_amount': 779460, 'days_since_delivery': 4, 'damaged': True}) == 779460

def test_case_0018():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1239022, 'coupon': 'INVALID', 'customer_tier': 'silver'})

def test_case_0019():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0020():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 341823, 'quantity': 33}], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'local', 'weight': 22, 'category': 'INVALID'}})

def test_case_0021():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 557657, 'quantity': 19}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 0, 'category': 'reduced'}})

def test_case_0022():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 3, 'category': 'reduced'}})

def test_case_0023():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 589014, 'quantity': 3}, {'price': 66446, 'quantity': 56}, {'price': 341429, 'quantity': 78}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'remote', 'weight': 30, 'category': 'reduced'}}) == 32119431

def test_case_0024():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 822846, 'category': 'INVALID'})

def test_case_0025():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 383970, 'quantity': 18}]}) == 6911460

def test_case_0026():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 667995, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 634596

def test_case_0027():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 570257, 'region': 'remote', 'weight': 8}) == 70000

def test_case_0028():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1676855, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0029():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 69857, 'quantity': 33}], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 21, 'category': 'INVALID'}})

def test_case_0030():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 250017, 'quantity': 14}, {'price': 169290, 'quantity': 33}, {'price': 52825, 'quantity': 23}, {'price': 211568, 'quantity': 39}]}) == 18552935

def test_case_0031():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 531297, 'quantity': 39}, {'price': 225632, 'quantity': 29}, {'price': 359350, 'quantity': 25}], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 3, 'category': 'reduced'}})

def test_case_0032():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1395082, 'category': 'exempt'}) == 0

def test_case_0033():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 512640, 'region': 'local', 'weight': 22}) == 0

def test_case_0034():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1058506, 'category': 'reduced'}) == 52925

def test_case_0035():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 319022, 'quantity': 80}, {'price': 244117, 'quantity': 10}]}) == 27962930

def test_case_0036():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 789825, 'returned_amount': 473311, 'days_since_delivery': 34, 'damaged': True}) == 0

def test_case_0037():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1672893, 'returned_amount': 147033, 'days_since_delivery': 31, 'damaged': True}) == 0

def test_case_0038():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1773207, 'returned_amount': 802286, 'days_since_delivery': 3, 'damaged': False}) == 722058

def test_case_0039():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 26149, 'returned_amount': 15806, 'days_since_delivery': 2, 'damaged': False}) == 14226

def test_case_0040():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1451616, 'region': 'remote', 'weight': 18}) == 120000

def test_case_0041():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1963466, 'region': 'remote', 'weight': 29}) == 175000

def test_case_0042():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1219434, 'category': 'exempt'}) == 0

def test_case_0043():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 633237, 'returned_amount': 147541, 'days_since_delivery': 25, 'damaged': False}) == 132787

def test_case_0044():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1574402, 'category': 'standard'}) == 157440

def test_case_0045():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 823968, 'region': 'remote', 'weight': 27}) == 165000

def test_case_0046():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 156147, 'quantity': 31}, {'price': 278635, 'quantity': 55}]}) == 20165482

def test_case_0047():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 213316, 'quantity': 92}, {'price': 84490, 'quantity': 6}, {'price': 430844, 'quantity': 57}, {'price': 145302, 'quantity': 82}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 8, 'category': 'reduced'}})

def test_case_0048():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1013305, 'region': 'local', 'weight': 10}) == 0

def test_case_0049():
    assert getattr(subject, 'calculate_tax')(**{'amount': 403505, 'category': 'standard'}) == 40350

def test_case_0050():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 21056, 'quantity': 95}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 13, 'category': 'INVALID'}})

def test_case_0051():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 806481, 'region': 'remote', 'weight': 19}) == 125000

def test_case_0052():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 186, 'quantity': 9}, {'price': 410538, 'quantity': 67}, {'price': 490891, 'quantity': 57}], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'local', 'weight': 9, 'category': 'standard'}}) == 59206237

def test_case_0053():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 41466, 'quantity': 0}, {'price': 131754, 'quantity': 29}, {'price': 597039, 'quantity': 4}, {'price': 318537, 'quantity': 16}]})

def test_case_0054():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1127168, 'category': 'reduced'}) == 56358

def test_case_0055():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 322328, 'quantity': 7}, {'price': 22844, 'quantity': 24}, {'price': 522515, 'quantity': 86}]}) == 47740842

def test_case_0056():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 440984, 'quantity': 46}, {'price': 415610, 'quantity': 25}]}) == 30675514

def test_case_0057():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 392823, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0058():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 148803, 'quantity': 53}, {'price': 54357, 'quantity': 90}, {'price': 63055, 'quantity': 23}, {'price': 412426, 'quantity': 57}]}) == 37737236

def test_case_0059():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 397010, 'quantity': 47}, {'price': 347809, 'quantity': 56}]}) == 38136774

def test_case_0060():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1479029, 'category': 'reduced'}) == 73951

def test_case_0061():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1884399, 'returned_amount': 1270068, 'days_since_delivery': 20, 'damaged': False}) == 1143062

def test_case_0062():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 623704, 'region': 'local', 'weight': 14}) == 0

def test_case_0063():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 636096, 'region': 'remote', 'weight': 20}) == 130000

def test_case_0064():
    assert getattr(subject, 'calculate_tax')(**{'amount': 135753, 'category': 'reduced'}) == 6787

def test_case_0065():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'NONE', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 28, 'category': 'reduced'}})

def test_case_0066():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 564724, 'quantity': 99}], 'coupon': 'NONE', 'customer_tier': 'gold', 'region': 'remote', 'weight': 17, 'category': 'exempt'}}) == 53227293

def test_case_0067():
    assert getattr(subject, 'calculate_tax')(**{'amount': 493886, 'category': 'exempt'}) == 0

def test_case_0068():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 242619, 'quantity': 83}, {'price': 105425, 'quantity': 83}, {'price': 486449, 'quantity': 4}, {'price': 107302, 'quantity': 0}], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 2, 'category': 'exempt'}})

def test_case_0069():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 203592, 'quantity': 9}, {'price': 390317, 'quantity': 65}, {'price': 186392, 'quantity': 57}, {'price': 272574, 'quantity': 99}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 22, 'category': 'reduced'}})

def test_case_0070():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 267295, 'quantity': 4}]}) == 1069180

def test_case_0071():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1667824, 'coupon': 'INVALID', 'customer_tier': 'INVALID'})

def test_case_0072():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 873349, 'returned_amount': 19096, 'days_since_delivery': 22, 'damaged': True}) == 19096

def test_case_0073():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1720436, 'category': 'INVALID'})

def test_case_0074():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 149417, 'quantity': 82}, {'price': 415989, 'quantity': 11}, {'price': 388856, 'quantity': 94}, {'price': 528966, 'quantity': 21}]}) == 64488823

def test_case_0075():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 659607, 'region': 'local', 'weight': 10}) == 0

def test_case_0076():
    assert getattr(subject, 'calculate_tax')(**{'amount': 87476, 'category': 'standard'}) == 8747

def test_case_0077():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 39979, 'quantity': 85}, {'price': 339950, 'quantity': 15}, {'price': 408772, 'quantity': 76}, {'price': 477870, 'quantity': 70}]}) == 73015037

def test_case_0078():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 187446, 'quantity': 2}, {'price': 3677, 'quantity': 79}, {'price': 513278, 'quantity': 59}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 30, 'category': 'INVALID'}})

def test_case_0079():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1378028, 'category': 'standard'}) == 137802

def test_case_0080():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 396216, 'quantity': 83}, {'price': 142800, 'quantity': 3}, {'price': 69604, 'quantity': 78}, {'price': 114910, 'quantity': 24}]}) == 41501280

def test_case_0081():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1053226, 'coupon': 'INVALID', 'customer_tier': 'silver'})

def test_case_0082():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 353876, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 353876

def test_case_0083():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 693797, 'region': 'local', 'weight': 11}) == 0

def test_case_0084():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 276872, 'returned_amount': 256058, 'days_since_delivery': 13, 'damaged': True}) == 256058

def test_case_0085():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1964172, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 1808247

def test_case_0086():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1247226, 'category': 'standard'}) == 124722

def test_case_0087():
    assert getattr(subject, 'calculate_tax')(**{'amount': 122429, 'category': 'reduced'}) == 6121

def test_case_0088():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 533279, 'quantity': 39}], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 30, 'category': 'standard'}})

def test_case_0089():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 557816, 'returned_amount': 457233, 'days_since_delivery': 42, 'damaged': False}) == 0

def test_case_0090():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 31933, 'region': 'local', 'weight': 12}) == 70000

def test_case_0091():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 916903, 'region': 'local', 'weight': 25}) == 0

def test_case_0092():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1714550, 'returned_amount': 1119656, 'days_since_delivery': 41, 'damaged': True}) == 0

def test_case_0093():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 205231, 'returned_amount': 198537, 'days_since_delivery': 40, 'damaged': True}) == 0

def test_case_0094():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 735891, 'region': 'local', 'weight': 23}) == 0

def test_case_0095():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 983440, 'region': 'INVALID', 'weight': 5})

def test_case_0096():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 9146, 'region': 'local', 'weight': 31})
