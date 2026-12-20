import importlib.util
import pytest
spec = importlib.util.spec_from_file_location('experiment_subject', '/home/hoangbui/Odoo/covgen-llm/artifacts/baseline-v2/random/seed-3/round-0/execution/subject.py')
subject = importlib.util.module_from_spec(spec)
spec.loader.exec_module(subject)

def test_case_0000():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 27614, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0001():
    assert getattr(subject, 'calculate_tax')(**{'amount': 317974, 'category': 'reduced'}) == 15898

def test_case_0002():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 495712, 'quantity': 76}, {'price': 406436, 'quantity': 91}]}) == 74659788

def test_case_0003():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1063764, 'coupon': 'INVALID', 'customer_tier': 'gold'})

def test_case_0004():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1374705, 'region': 'remote', 'weight': 7}) == 65000

def test_case_0005():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 69846, 'quantity': 52}, {'price': 158087, 'quantity': 2}]}) == 3948166

def test_case_0006():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 529970, 'quantity': 30}, {'price': 37761, 'quantity': 39}], 'coupon': 'NONE', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 2, 'category': 'reduced'}})

def test_case_0007():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1819863, 'coupon': 'FLAT50', 'customer_tier': 'gold'}) == 1681370

def test_case_0008():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1653387, 'returned_amount': 870758, 'days_since_delivery': 36, 'damaged': False}) == 0

def test_case_0009():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 139741, 'quantity': 7}, {'price': 348598, 'quantity': 59}, {'price': 370058, 'quantity': 86}]}) == 53370457

def test_case_0010():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 763268, 'region': 'remote', 'weight': 16}) == 110000

def test_case_0011():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 325075, 'quantity': 64}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'remote', 'weight': 11, 'category': 'INVALID'}})

def test_case_0012():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 167662, 'region': 'INVALID', 'weight': 28})

def test_case_0013():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 330448, 'quantity': 73}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'INVALID', 'weight': 5, 'category': 'exempt'}})

def test_case_0014():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 487294, 'quantity': 44}, {'price': 437156, 'quantity': 37}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'remote', 'weight': 9, 'category': 'reduced'}})

def test_case_0015():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 33887, 'quantity': 95}], 'coupon': 'FLAT50', 'customer_tier': 'gold', 'region': 'local', 'weight': 4, 'category': 'exempt'}}) == 3010802

def test_case_0016():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 208108, 'quantity': 55}, {'price': 51753, 'quantity': 1}, {'price': 504414, 'quantity': 95}, {'price': 126681, 'quantity': 21}]}) == 62077324

def test_case_0017():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 463056, 'coupon': 'SAVE10', 'customer_tier': 'regular'}) == 416751

def test_case_0018():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 598626, 'quantity': 51}, {'price': 52356, 'quantity': 96}, {'price': 284579, 'quantity': 31}]}) == 44378051

def test_case_0019():
    assert getattr(subject, 'calculate_subtotal')(**{'items': []}) == 0

def test_case_0020():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 689492, 'region': 'local', 'weight': 0})

def test_case_0021():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 483201, 'quantity': 77}, {'price': 567618, 'quantity': 48}]}) == 64452141

def test_case_0022():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1844800, 'returned_amount': 58917, 'days_since_delivery': 19, 'damaged': False}) == 53026

def test_case_0023():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 127349, 'quantity': 59}, {'price': 129126, 'quantity': 93}], 'coupon': 'INVALID', 'customer_tier': 'regular', 'region': 'INVALID', 'weight': 20, 'category': 'standard'}})

def test_case_0024():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 815106, 'category': 'INVALID'})

def test_case_0025():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 104765, 'quantity': 70}, {'price': 64108, 'quantity': 70}, {'price': 339996, 'quantity': 72}, {'price': 189185, 'quantity': 9}]}) == 38003487

def test_case_0026():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 87303, 'quantity': 48}, {'price': 524611, 'quantity': 30}, {'price': 432884, 'quantity': 95}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 25, 'category': 'reduced'}})

def test_case_0027():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1248277, 'returned_amount': 1225939, 'days_since_delivery': 36, 'damaged': False}) == 0

def test_case_0028():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 420738, 'coupon': 'SAVE10', 'customer_tier': 'gold'}) == 359732

def test_case_0029():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 455861, 'returned_amount': 447678, 'days_since_delivery': 15, 'damaged': True}) == 447678

def test_case_0030():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 355905, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 338110

def test_case_0031():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1539505, 'region': 'local', 'weight': 21}) == 0

def test_case_0032():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1395513, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0033():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1187086, 'category': 'standard'}) == 118708

def test_case_0034():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1352616, 'returned_amount': 1252906, 'days_since_delivery': 25, 'damaged': False}) == 1127616

def test_case_0035():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 753343, 'returned_amount': 104704, 'days_since_delivery': 16, 'damaged': False}) == 94234

def test_case_0036():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1829848, 'category': 'reduced'}) == 91492

def test_case_0037():
    assert getattr(subject, 'calculate_tax')(**{'amount': 317890, 'category': 'standard'}) == 31789

def test_case_0038():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1639266, 'returned_amount': 614500, 'days_since_delivery': 0, 'damaged': False}) == 553050

def test_case_0039():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1439966, 'category': 'standard'}) == 143996

def test_case_0040():
    assert getattr(subject, 'calculate_tax')(**{'amount': 965807, 'category': 'standard'}) == 96580

def test_case_0041():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 297011, 'quantity': 84}, {'price': 160021, 'quantity': 17}, {'price': 489935, 'quantity': 101}, {'price': 93044, 'quantity': 79}]})

def test_case_0042():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1799966, 'region': 'INVALID', 'weight': 21})

def test_case_0043():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 821022, 'returned_amount': 521288, 'days_since_delivery': 29, 'damaged': True}) == 521288

def test_case_0044():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 218510, 'quantity': 83}, {'price': 512772, 'quantity': 38}, {'price': 24503, 'quantity': 59}], 'coupon': 'INVALID', 'customer_tier': 'INVALID', 'region': 'local', 'weight': 29, 'category': 'standard'}})

def test_case_0045():
    assert getattr(subject, 'calculate_tax')(**{'amount': 775169, 'category': 'reduced'}) == 38758

def test_case_0046():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 28816, 'quantity': 17}], 'coupon': 'SAVE10', 'customer_tier': 'INVALID', 'region': 'remote', 'weight': 11, 'category': 'standard'}})

def test_case_0047():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 831748, 'region': 'local', 'weight': 15}) == 0

def test_case_0048():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1652217, 'region': 'remote', 'weight': 15}) == 105000

def test_case_0049():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 118950, 'region': 'INVALID', 'weight': 0})

def test_case_0050():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1000084, 'coupon': 'FLAT50', 'customer_tier': 'INVALID'})

def test_case_0051():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 193052, 'quantity': 52}, {'price': 120243, 'quantity': 64}]}) == 17734256

def test_case_0052():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1473749, 'category': 'INVALID'})

def test_case_0053():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1725527, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0054():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [], 'coupon': 'INVALID', 'customer_tier': 'gold', 'region': 'remote', 'weight': 0, 'category': 'standard'}})

def test_case_0055():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 115480, 'quantity': 57}, {'price': 84817, 'quantity': 83}], 'coupon': 'SAVE10', 'customer_tier': 'regular', 'region': 'local', 'weight': 9, 'category': 'standard'}}) == 14874388

def test_case_0056():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 394598, 'coupon': 'INVALID', 'customer_tier': 'silver'})

def test_case_0057():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 267422, 'quantity': 10}]}) == 2674220

def test_case_0058():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1130745, 'category': 'exempt'}) == 0

def test_case_0059():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 443391, 'quantity': 100}, {'price': 70258, 'quantity': 77}], 'coupon': 'SAVE10', 'customer_tier': 'silver', 'region': 'remote', 'weight': 3, 'category': 'exempt'}}) == 48204498

def test_case_0060():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 1571890, 'region': 'INVALID', 'weight': 29})

def test_case_0061():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1871558, 'category': 'exempt'}) == 0

def test_case_0062():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 217408, 'quantity': 35}]}) == 7609280

def test_case_0063():
    assert getattr(subject, 'calculate_tax')(**{'amount': 321306, 'category': 'reduced'}) == 16065

def test_case_0064():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 233426, 'quantity': 46}, {'price': 302411, 'quantity': 36}, {'price': 30841, 'quantity': 59}, {'price': 391631, 'quantity': 45}], 'coupon': 'FLAT50', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 0, 'category': 'standard'}})

def test_case_0065():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 4058, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0066():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 548869, 'region': 'remote', 'weight': 16}) == 110000

def test_case_0067():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 586349, 'returned_amount': 17424, 'days_since_delivery': 9, 'damaged': True}) == 17424

def test_case_0068():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 63359, 'quantity': 58}, {'price': 490194, 'quantity': 66}, {'price': 540270, 'quantity': 53}]}) == 64661936

def test_case_0069():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_shipping')(**{'subtotal': 325696, 'region': 'INVALID', 'weight': 2})

def test_case_0070():
    assert getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 286666, 'quantity': 3}, {'price': 331876, 'quantity': 73}, {'price': 576451, 'quantity': 14}, {'price': 511271, 'quantity': 16}], 'coupon': 'FLAT50', 'customer_tier': 'regular', 'region': 'remote', 'weight': 4, 'category': 'exempt'}}) == 41337596

def test_case_0071():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 663110, 'coupon': 'NONE', 'customer_tier': 'gold'}) == 629955

def test_case_0072():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 437634, 'quantity': 32}]}) == 14004288

def test_case_0073():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 968392, 'returned_amount': 280873, 'days_since_delivery': 17, 'damaged': True}) == 280873

def test_case_0074():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 302443, 'coupon': 'SAVE10', 'customer_tier': 'silver'}) == 264034

def test_case_0075():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 184707, 'quantity': 39}]}) == 7203573

def test_case_0076():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 588811, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 571147

def test_case_0077():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 1969871, 'coupon': 'FLAT50', 'customer_tier': 'silver'}) == 1862275

def test_case_0078():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 312707, 'returned_amount': 280197, 'days_since_delivery': 28, 'damaged': False}) == 252178

def test_case_0079():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 273449, 'coupon': 'NONE', 'customer_tier': 'regular'}) == 273449

def test_case_0080():
    assert getattr(subject, 'calculate_tax')(**{'amount': 306892, 'category': 'exempt'}) == 0

def test_case_0081():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 911653, 'returned_amount': 279822, 'days_since_delivery': 27, 'damaged': True}) == 279822

def test_case_0082():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1108300, 'category': 'INVALID'})

def test_case_0083():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1150715, 'category': 'exempt'}) == 0

def test_case_0084():
    assert getattr(subject, 'calculate_tax')(**{'amount': 678148, 'category': 'standard'}) == 67814

def test_case_0085():
    assert getattr(subject, 'calculate_tax')(**{'amount': 1537682, 'category': 'reduced'}) == 76884

def test_case_0086():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_total')(**{'order': {'items': [{'price': 235778, 'quantity': 60}, {'price': 145664, 'quantity': 39}, {'price': 300685, 'quantity': 70}], 'coupon': 'NONE', 'customer_tier': 'silver', 'region': 'INVALID', 'weight': 5, 'category': 'INVALID'}})

def test_case_0087():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 192580, 'quantity': 60}, {'price': 287489, 'quantity': 17}, {'price': 407658, 'quantity': 26}]}) == 27041221

def test_case_0088():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1848778, 'returned_amount': 1222337, 'days_since_delivery': 13, 'damaged': False}) == 1100104

def test_case_0089():
    assert getattr(subject, 'apply_discount')(**{'subtotal': 502089, 'coupon': 'NONE', 'customer_tier': 'silver'}) == 487027

def test_case_0090():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 660287, 'coupon': 'SAVE10', 'customer_tier': 'INVALID'})

def test_case_0091():
    with pytest.raises(ValueError):
        getattr(subject, 'apply_discount')(**{'subtotal': 1966375, 'coupon': 'INVALID', 'customer_tier': 'regular'})

def test_case_0092():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1746951, 'category': 'INVALID'})

def test_case_0093():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 233107, 'region': 'remote', 'weight': 28}) == 170000

def test_case_0094():
    assert getattr(subject, 'calculate_refund')(**{'paid_amount': 1253616, 'returned_amount': 371699, 'days_since_delivery': 39, 'damaged': False}) == 0

def test_case_0095():
    with pytest.raises(ValueError):
        getattr(subject, 'calculate_tax')(**{'amount': 1027947, 'category': 'INVALID'})

def test_case_0096():
    assert getattr(subject, 'calculate_shipping')(**{'subtotal': 1812664, 'region': 'local', 'weight': 22}) == 0

def test_case_0097():
    assert getattr(subject, 'calculate_tax')(**{'amount': 425968, 'category': 'exempt'}) == 0

def test_case_0098():
    assert getattr(subject, 'calculate_subtotal')(**{'items': [{'price': 585793, 'quantity': 94}, {'price': 367699, 'quantity': 54}, {'price': 502016, 'quantity': 47}]}) == 98515040
