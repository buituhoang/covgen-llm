"""Seeded uniform random baseline, with an explicitly oracle-assisted assertion."""

import random

from covgen.cases import make_case


def random_cases(seed, count):
    rng = random.Random(seed)
    functions = ["calculate_subtotal", "apply_discount", "calculate_shipping",
                 "calculate_tax", "calculate_total", "calculate_refund"]
    for _ in range(count):
        function = rng.choice(functions)
        items = [{"price": rng.randint(-1, 600000), "quantity": rng.randint(0, 101)}
                 for _ in range(rng.randint(0, 4))]
        subtotal = rng.randint(-1, 2000000)
        coupon = rng.choice(["NONE", "SAVE10", "FLAT50", "INVALID"])
        tier = rng.choice(["regular", "silver", "gold", "INVALID"])
        region = rng.choice(["local", "remote", "INVALID"])
        weight = rng.randint(0, 31)
        category = rng.choice(["standard", "reduced", "exempt", "INVALID"])
        paid = rng.randint(0, 2000000)
        inputs = {
            "calculate_subtotal": {"items": items},
            "apply_discount": {"subtotal": subtotal, "coupon": coupon, "customer_tier": tier},
            "calculate_shipping": {"subtotal": subtotal, "region": region, "weight": weight},
            "calculate_tax": {"amount": subtotal, "category": category},
            "calculate_total": {"order": dict(items=items, coupon=coupon, customer_tier=tier,
                                              region=region, weight=weight, category=category)},
            "calculate_refund": {"paid_amount": paid, "returned_amount": rng.randint(-1, paid + 1),
                                 "days_since_delivery": rng.randint(-1, 45),
                                 "damaged": rng.choice([True, False])},
        }[function]
        yield make_case(function, inputs, "Seeded uniform random input; independent oracle assertion")
