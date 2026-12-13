"""Order-pricing subject, governed by docs/SUBJECT_SPEC.md. Money is integer VND."""


def calculate_subtotal(items):
    total = 0
    for item in items:
        if item["price"] < 0:
            raise ValueError("negative price")
        if item["quantity"] < 1 or item["quantity"] > 100:
            raise ValueError("quantity outside 1..100")
        total += item["price"] * item["quantity"]
    return total


def apply_discount(subtotal, coupon, customer_tier):
    if subtotal < 0:
        raise ValueError("negative subtotal")
    if customer_tier not in ("regular", "silver", "gold"):
        raise ValueError("unknown tier")
    if coupon == "NONE":
        discount = 0
    elif coupon == "SAVE10":
        if subtotal >= 200000:
            discount = min(subtotal // 10, 100000)
        else:
            discount = 0
    elif coupon == "FLAT50":
        if subtotal >= 500000:
            discount = 50000
        else:
            discount = 0
    else:
        raise ValueError("unknown coupon")
    remaining = subtotal - discount
    if customer_tier == "gold":
        remaining -= remaining * 5 // 100
    elif customer_tier == "silver":
        remaining -= remaining * 3 // 100
    return max(remaining, 0)


def calculate_shipping(subtotal, region, weight):
    if subtotal < 0:
        raise ValueError("negative subtotal")
    if region not in ("local", "remote"):
        raise ValueError("unknown region")
    if weight < 1 or weight > 30:
        raise ValueError("weight outside 1..30")
    if region == "local" and subtotal >= 500000:
        return 0
    if region == "local":
        base = 20000
    else:
        base = 40000
    if weight > 2:
        base += (weight - 2) * 5000
    return base


def calculate_tax(amount, category):
    if amount < 0:
        raise ValueError("negative amount")
    if category == "standard":
        return amount * 10 // 100
    if category == "reduced":
        return amount * 5 // 100
    if category == "exempt":
        return 0
    raise ValueError("unknown category")


def calculate_total(order):
    subtotal = calculate_subtotal(order["items"])
    discounted = apply_discount(subtotal, order["coupon"], order["customer_tier"])
    shipping = calculate_shipping(discounted, order["region"], order["weight"])
    tax = calculate_tax(discounted, order["category"])
    if not order["items"]:
        return 0
    return discounted + shipping + tax


def calculate_refund(paid_amount, returned_amount, days_since_delivery, damaged):
    if paid_amount < 0:
        raise ValueError("negative payment")
    if returned_amount < 0 or returned_amount > paid_amount:
        raise ValueError("invalid return amount")
    if days_since_delivery < 0:
        raise ValueError("negative days")
    if days_since_delivery > 30:
        return 0
    if damaged:
        return returned_amount
    return returned_amount - returned_amount // 10
