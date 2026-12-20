import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/baseline-v2/random/seed-5/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 375950, 'quantity': 101}, {'price': 555786, 'quantity': 3}], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 3, 'category': 'reduced'}})

def test_case_0001():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1921714, 'category': 'INVALID'})

def test_case_0002():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 606715, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 540014

def test_case_0003():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 757469, 'region': 'local', 'weight': 16}) == 0

def test_case_0004():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 69228, 'quantity': 39}, {'price': 372611, 'quantity': 39}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'remote', 'weight': 30, 'category': 'reduced'}}) == 17679583

def test_case_0005():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1151473, 'category': 'INVALID'})

def test_case_0006():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 484656, 'quantity': 44}]}) == 21324864

def test_case_0007():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 357291, 'quantity': 65}]}) == 23223915

def test_case_0008():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 324327, 'quantity': 61}]}) == 19783947

def test_case_0009():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 700836, 'region': 'INVALID', 'weight': 8})

def test_case_0010():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1771534, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0011():
    assert getattr(subject, 'calculate_tax')(**{'amount': 236055, 'category': 'exempt'}) == 0

def test_case_0012():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 527248, 'quantity': 46}, {'price': 66173, 'quantity': 100}, {'price': 372976, 'quantity': 88}, {'price': 35984, 'quantity': 97}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'remote', 'weight': 16, 'category': 'exempt'}}) == 63886392

def test_case_0013():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 17, 'category': 'INVALID'}})

def test_case_0014():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1934271, 'region': 'remote', 'weight': 21}) == 135000

def test_case_0015():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1293481, 'category': 'standard'}) == 129348

def test_case_0016():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 229677, 'quantity': 97}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 14, 'category': 'reduced'}}) == 23387602

def test_case_0017():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 797543, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 773617

def test_case_0018():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 392040, 'quantity': 4}, {'price': 576645, 'quantity': 78}, {'price': 316021, 'quantity': 12}, {'price': 309623, 'quantity': 69}]}) == 71702709

def test_case_0019():
    assert getattr(subject, 'calculate_tax')(**{'amount': 802676, 'category': 'exempt'}) == 0

def test_case_0020():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 593295, 'quantity': 78}, {'price': 565625, 'quantity': 18}]}) == 56458260

def test_case_0021():
    assert getattr(subject, 'calculate_tax')(**{'amount': 630827, 'category': 'exempt'}) == 0

def test_case_0022():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1639355, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0023():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 995373, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 995373

def test_case_0024():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 901084, 'returned_amount': 816192, 'days_since_delivery': 26, 'damaged': False}) == 734573

def test_case_0025():
    assert getattr(subject, 'calculate_tax')(**{'amount': 138524, 'category': 'exempt'}) == 0

def test_case_0026():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1228620, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 1228620

def test_case_0027():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 459762, 'region': 'remote', 'weight': 28}) == 170000

def test_case_0028():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1305276, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 1205276

def test_case_0029():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 124102, 'quantity': 95}, {'price': 417888, 'quantity': 79}, {'price': 140857, 'quantity': 1}, {'price': 452638, 'quantity': 11}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 23, 'category': 'standard'}})

def test_case_0030():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 231305, 'quantity': 33}, {'price': 66254, 'quantity': 70}, {'price': 247077, 'quantity': 32}, {'price': 297209, 'quantity': 66}], 'coupon': 'SAVE10', 'customer_tier': 'gold', 'region': 'remote', 'weight': 24, 'category': 'reduced'}}) == 39743870

def test_case_0031():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 37691, 'quantity': 11}, {'price': 130852, 'quantity': 64}, {'price': 475529, 'quantity': 30}, {'price': 408788, 'quantity': 59}]}) == 47173491

def test_case_0032():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1752835, 'returned_amount': 492869, 'days_since_delivery': 17, 'damaged': False}) == 443583

def test_case_0033():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 404485, 'quantity': 48}, {'price': 143051, 'quantity': 92}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 27, 'category': 'exempt'}})

def test_case_0034():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 82739, 'returned_amount': 64228, 'days_since_delivery': 29, 'damaged': False}) == 57806

def test_case_0035():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 493025, 'quantity': 38}, {'price': 449465, 'quantity': 41}, {'price': 488188, 'quantity': 59}]}) == 65966107

def test_case_0036():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 115590, 'quantity': 35}, {'price': 169383, 'quantity': 96}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'remote', 'weight': 2, 'category': 'exempt'}}) == 20246418

def test_case_0037():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0038():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1911916, 'returned_amount': 1482082, 'days_since_delivery': 22, 'damaged': False}) == 1333874

def test_case_0039():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1627057, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 1481246

def test_case_0040():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 63822, 'quantity': 57}, {'price': 430092, 'quantity': 21}, {'price': 47130, 'quantity': 4}]}) == 12858306

def test_case_0041():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1431915, 'category': 'standard'}) == 143191

def test_case_0042():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1835183, 'region': 'local', 'weight': 25}) == 0

def test_case_0043():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 941708, 'category': 'INVALID'})

def test_case_0044():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 989036, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 890133

def test_case_0045():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 299910, 'quantity': 47}]}) == 14095770

def test_case_0046():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 223424, 'returned_amount': 212879, 'days_since_delivery': 23, 'damaged': True}) == 212879

def test_case_0047():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 642660, 'region': 'remote', 'weight': 31})

def test_case_0048():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 26099, 'region': 'INVALID', 'weight': 6})

def test_case_0049():
    assert getattr(subject, 'calculate_tax')(**{'amount': 966780, 'category': 'reduced'}) == 48339

def test_case_0050():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 439831, 'quantity': 87}]}) == 38265297

def test_case_0051():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 635911, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 568334

def test_case_0052():
    assert getattr(subject, 'calculate_tax')(**{'amount': 800215, 'category': 'standard'}) == 80021

def test_case_0053():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 21142, 'region': 'remote', 'weight': 1}) == 40000

def test_case_0054():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 525530, 'quantity': 60}, {'price': 572159, 'quantity': 90}, {'price': 418490, 'quantity': 57}], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'remote', 'weight': 23, 'category': 'standard'}}) == 114186002

def test_case_0055():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 57331, 'region': 'INVALID', 'weight': 26})

def test_case_0056():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1369635, 'region': 'remote', 'weight': 20}) == 130000

def test_case_0057():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 446080, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 423776

def test_case_0058():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1108910, 'returned_amount': 512429, 'days_since_delivery': 18, 'damaged': False}) == 461187

def test_case_0059():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1269548, 'region': 'remote', 'weight': 1}) == 40000

def test_case_0060():
    assert getattr(subject, 'calculate_tax')(**{'amount': 214565, 'category': 'reduced'}) == 10728

def test_case_0061():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1410030, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 1310030

def test_case_0062():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 432890, 'returned_amount': 169960, 'days_since_delivery': 22, 'damaged': True}) == 169960

def test_case_0063():
    assert getattr(subject, 'calculate_tax')(**{'amount': 515594, 'category': 'standard'}) == 51559

def test_case_0064():
    assert getattr(subject, 'calculate_tax')(**{'amount': 245045, 'category': 'exempt'}) == 0

def test_case_0065():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1088933, 'returned_amount': 906789, 'days_since_delivery': 2, 'damaged': True}) == 906789

def test_case_0066():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1510006, 'category': 'INVALID'})

def test_case_0067():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 948891, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 871925

def test_case_0068():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 401412, 'quantity': 66}, {'price': 82217, 'quantity': 6}, {'price': 229203, 'quantity': 24}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'remote', 'weight': 5, 'category': 'exempt'}})

def test_case_0069():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 411791, 'quantity': 98}]}) == 40355518

def test_case_0070():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1710550, 'category': 'reduced'}) == 85527

def test_case_0071():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 600851, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 600851

def test_case_0072():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1737050, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0073():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 17, 'category': 'reduced'}})

def test_case_0074():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1879654, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 1785672

def test_case_0075():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 464899, 'quantity': 30}, {'price': 596293, 'quantity': 17}, {'price': 275839, 'quantity': 2}, {'price': 571846, 'quantity': 1}], 'coupon': 'INVALID', 'customer_tier': 'silver', 'region': 'local', 'weight': 30, 'category': 'standard'}})

def test_case_0076():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 808427, 'coupon': 'FLAT50', 'customer_tier': 'regular'}) == 758427

def test_case_0077():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 941041, 'region': 'INVALID', 'weight': 24})

def test_case_0078():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 132456, 'category': 'INVALID'})

def test_case_0079():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 552183, 'region': 'local', 'weight': 7}) == 0

def test_case_0080():
    assert getattr(subject, 'calculate_tax')(**{'amount': 552370, 'category': 'standard'}) == 55237

def test_case_0081():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 45395, 'quantity': 88}, {'price': 518390, 'quantity': 86}, {'price': 41698, 'quantity': 3}]}) == 48701394

def test_case_0082():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 542432, 'returned_amount': 475454, 'days_since_delivery': 18, 'damaged': False}) == 427909

def test_case_0083():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 540805, 'quantity': 84}, {'price': 522229, 'quantity': 59}]}) == 76239131

def test_case_0084():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 459015, 'quantity': 79}, {'price': 543334, 'quantity': 83}, {'price': 413856, 'quantity': 22}]}) == 90463739

def test_case_0085():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1158189, 'region': 'remote', 'weight': 6}) == 60000

def test_case_0086():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1705824, 'category': 'standard'}) == 170582

def test_case_0087():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 402785, 'quantity': 22}, {'price': 350945, 'quantity': 92}, {'price': 273337, 'quantity': 12}, {'price': 428183, 'quantity': 42}]}) == 62411940

def test_case_0088():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 377788, 'region': 'INVALID', 'weight': 26})

def test_case_0089():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1969818, 'category': 'exempt'}) == 0

def test_case_0090():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 257990, 'quantity': 14}]}) == 3611860

def test_case_0091():
    assert getattr(subject, 'calculate_tax')(**{'amount': 438837, 'category': 'reduced'}) == 21941

def test_case_0092():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1795154, 'region': 'remote', 'weight': 16}) == 110000

def test_case_0093():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 490742, 'category': 'INVALID'})

def test_case_0094():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1340269, 'returned_amount': 1024896, 'days_since_delivery': 32, 'damaged': False}) == 0

def test_case_0095():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 60680, 'quantity': 36}, {'price': 139276, 'quantity': 67}], 'coupon': 'FLAT50', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 8, 'category': 'exempt'}})

def test_case_0096():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 167364, 'quantity': 39}, {'price': 437761, 'quantity': 84}, {'price': 295817, 'quantity': 53}]}) == 58977421
