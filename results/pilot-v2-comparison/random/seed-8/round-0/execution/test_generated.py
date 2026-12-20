import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/baseline-v2/random/seed-8/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 91809, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 89055

def test_case_0001():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 491116, 'category': 'INVALID'})

def test_case_0002():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 491612, 'returned_amount': 362439, 'days_since_delivery': 4, 'damaged': False}) == 326196

def test_case_0003():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 599058, 'returned_amount': 584391, 'days_since_delivery': 21, 'damaged': False}) == 525952

def test_case_0004():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1447414, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 1327544

def test_case_0005():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'local', 'weight': 0, 'category': 'exempt'}})

def test_case_0006():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1378752, 'category': 'reduced'}) == 68937

def test_case_0007():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 358418, 'quantity': 21}, {'price': 596770, 'quantity': 55}, {'price': 242974, 'quantity': 17}]}) == 44479686

def test_case_0008():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1267609, 'returned_amount': 132064, 'days_since_delivery': 11, 'damaged': True}) == 132064

def test_case_0009():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 627909, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 549014

def test_case_0010():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 186433, 'quantity': 43}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'local', 'weight': 12, 'category': 'reduced'}})

def test_case_0011():
    assert getattr(subject, 'calculate_tax')(**{'amount': 227455, 'category': 'standard'}) == 22745

def test_case_0012():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 226875, 'region': 'INVALID', 'weight': 1})

def test_case_0013():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1558792, 'returned_amount': 673247, 'days_since_delivery': 24, 'damaged': True}) == 673247

def test_case_0014():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1366049, 'returned_amount': 229214, 'days_since_delivery': 11, 'damaged': False}) == 206293

def test_case_0015():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1098187, 'region': 'INVALID', 'weight': 27})

def test_case_0016():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1537481, 'region': 'local', 'weight': 17}) == 0

def test_case_0017():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1041547, 'returned_amount': 818691, 'days_since_delivery': 5, 'damaged': True}) == 818691

def test_case_0018():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1372986, 'category': 'standard'}) == 137298

def test_case_0019():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0020():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1752387, 'region': 'INVALID', 'weight': 23})

def test_case_0021():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 233128, 'quantity': 37}, {'price': 374855, 'quantity': 41}], 'coupon': 'NONE', 'customer_tier': 'gold', 'region': 'remote', 'weight': 10, 'category': 'reduced'}}) == 24014804

def test_case_0022():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1571617, 'returned_amount': 417180, 'days_since_delivery': 5, 'damaged': True}) == 417180

def test_case_0023():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 186314, 'quantity': 21}, {'price': 586654, 'quantity': 81}, {'price': 342633, 'quantity': 37}, {'price': 254018, 'quantity': 94}]}) == 87986681

def test_case_0024():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 354336, 'region': 'local', 'weight': 28}) == 150000

def test_case_0025():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1192271, 'returned_amount': 1104162, 'days_since_delivery': 24, 'damaged': True}) == 1104162

def test_case_0026():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1062425, 'category': 'reduced'}) == 53121

def test_case_0027():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1053541, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 1000864

def test_case_0028():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1540369, 'returned_amount': 295061, 'days_since_delivery': 44, 'damaged': False}) == 0

def test_case_0029():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 301794, 'quantity': 74}, {'price': 273466, 'quantity': 58}, {'price': 310858, 'quantity': 37}]}) == 49695530

def test_case_0030():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1146362, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 1014972

def test_case_0031():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1543668, 'returned_amount': 34843, 'days_since_delivery': 7, 'damaged': False}) == 31359

def test_case_0032():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1082709, 'returned_amount': 1071596, 'days_since_delivery': 11, 'damaged': False}) == 964437

def test_case_0033():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 859420, 'returned_amount': 727701, 'days_since_delivery': 41, 'damaged': True}) == 0

def test_case_0034():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 67378, 'quantity': 98}, {'price': 511971, 'quantity': 40}]}) == 27081884

def test_case_0035():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'local', 'weight': 7, 'category': 'INVALID'}})

def test_case_0036():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1823030, 'category': 'INVALID'})

def test_case_0037():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 582239, 'quantity': 30}], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 12, 'category': 'exempt'}})

def test_case_0038():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 339006, 'quantity': 73}, {'price': 147833, 'quantity': 84}, {'price': 248118, 'quantity': 92}]}) == 59992266

def test_case_0039():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1501982, 'category': 'exempt'}) == 0

def test_case_0040():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 119529, 'quantity': 6}], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 1, 'category': 'reduced'}})

def test_case_0041():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1269379, 'region': 'INVALID', 'weight': 17})

def test_case_0042():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'INVALID', 'weight': 30, 'category': 'reduced'}})

def test_case_0043():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 242307, 'region': 'remote', 'weight': 10}) == 80000

def test_case_0044():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 73988, 'quantity': 31}, {'price': 578726, 'quantity': 91}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 12, 'category': 'INVALID'}})

def test_case_0045():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1192273, 'returned_amount': 498201, 'days_since_delivery': 44, 'damaged': True}) == 0

def test_case_0046():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1090286, 'category': 'standard'}) == 109028

def test_case_0047():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 890090, 'region': 'INVALID', 'weight': 8})

def test_case_0048():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1629976, 'region': 'local', 'weight': 28}) == 0

def test_case_0049():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1178635, 'region': 'local', 'weight': 14}) == 0

def test_case_0050():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 334442, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0051():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1892044, 'category': 'INVALID'})

def test_case_0052():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 68161, 'quantity': 69}]}) == 4703109

def test_case_0053():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 376278, 'quantity': 10}, {'price': 252936, 'quantity': 82}, {'price': 198072, 'quantity': 65}, {'price': 250473, 'quantity': 35}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'local', 'weight': 1, 'category': 'standard'}})

def test_case_0054():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 237228, 'quantity': 7}, {'price': 343704, 'quantity': 45}], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 20, 'category': 'exempt'}})

def test_case_0055():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1860652, 'returned_amount': 1139108, 'days_since_delivery': 37, 'damaged': True}) == 0

def test_case_0056():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 44711, 'quantity': 92}]}) == 4113412

def test_case_0057():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1315393, 'region': 'INVALID', 'weight': 16})

def test_case_0058():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 510, 'region': 'INVALID', 'weight': 12})

def test_case_0059():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 789210, 'region': 'remote', 'weight': 18}) == 120000

def test_case_0060():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1763682, 'category': 'INVALID'})

def test_case_0061():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1679068, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 1595115

def test_case_0062():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 240299, 'quantity': 73}, {'price': 181577, 'quantity': 45}, {'price': 177161, 'quantity': 93}]}) == 42188765

def test_case_0063():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 317212, 'region': 'remote', 'weight': 6}) == 60000

def test_case_0064():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 287335, 'returned_amount': 31796, 'days_since_delivery': 40, 'damaged': True}) == 0

def test_case_0065():
    assert getattr(subject, 'calculate_tax')(**{'amount': 50445, 'category': 'reduced'}) == 2522

def test_case_0066():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 900703, 'region': 'local', 'weight': 21}) == 0

def test_case_0067():
    assert getattr(subject, 'calculate_tax')(**{'amount': 857634, 'category': 'standard'}) == 85763

def test_case_0068():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 140599, 'quantity': 23}, {'price': 463103, 'quantity': 63}, {'price': 78477, 'quantity': 3}]}) == 32644697

def test_case_0069():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1776711, 'category': 'INVALID'})

def test_case_0070():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1739750, 'returned_amount': 823230, 'days_since_delivery': 20, 'damaged': False}) == 740907

def test_case_0071():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 518750, 'region': 'local', 'weight': 3}) == 0

def test_case_0072():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 468509, 'quantity': 37}, {'price': 215522, 'quantity': 11}, {'price': 302732, 'quantity': 71}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'remote', 'weight': 9, 'category': 'INVALID'}})

def test_case_0073():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1516971, 'category': 'reduced'}) == 75848

def test_case_0074():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 518969, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0075():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 372646, 'quantity': 95}]}) == 35401370

def test_case_0076():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1049026, 'category': 'INVALID'})

def test_case_0077():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 32945, 'region': 'remote', 'weight': 19}) == 125000

def test_case_0078():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 315270, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0079():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 536799, 'quantity': 97}, {'price': 169618, 'quantity': 100}, {'price': 487593, 'quantity': 10}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'local', 'weight': 7, 'category': 'reduced'}}) == 77497594

def test_case_0080():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1603685, 'category': 'standard'}) == 160368

def test_case_0081():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 240799, 'quantity': 47}, {'price': 480377, 'quantity': 33}, {'price': 82652, 'quantity': 56}]}) == 31798506

def test_case_0082():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 37127, 'coupon': 'FLAT50', 'customer_tier': 'INVALID'})

def test_case_0083():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 337620, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 327492

def test_case_0084():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1464170, 'coupon': 'INVALID', 'customer_tier': 'INVALID'})

def test_case_0085():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 588492, 'quantity': 15}, {'price': 449758, 'quantity': 90}, {'price': 108832, 'quantity': 27}, {'price': 41441, 'quantity': 87}]}) == 55849431

def test_case_0086():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1662601, 'category': 'INVALID'})

def test_case_0087():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 360804, 'quantity': 8}, {'price': 579550, 'quantity': 60}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 8, 'category': 'standard'}})

def test_case_0088():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 606901, 'returned_amount': 34673, 'days_since_delivery': 37, 'damaged': False}) == 0

def test_case_0089():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 183474, 'quantity': 68}, {'price': 485190, 'quantity': 25}, {'price': 384028, 'quantity': 6}, {'price': 559067, 'quantity': 99}]}) == 82257783

def test_case_0090():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 183642, 'quantity': 67}, {'price': 366743, 'quantity': 12}]}) == 16704930

def test_case_0091():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1333601, 'returned_amount': 533656, 'days_since_delivery': 33, 'damaged': False}) == 0

def test_case_0092():
    assert getattr(subject, 'calculate_tax')(**{'amount': 560598, 'category': 'standard'}) == 56059

def test_case_0093():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 316261, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 316261

def test_case_0094():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 765549, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0095():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 306416, 'quantity': 37}], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 12, 'category': 'reduced'}})

def test_case_0096():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 822299, 'returned_amount': 103978, 'days_since_delivery': 36, 'damaged': True}) == 0

def test_case_0097():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 554743, 'quantity': 53}]}) == 29401379

def test_case_0098():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1834945, 'returned_amount': 678390, 'days_since_delivery': 43, 'damaged': True}) == 0
