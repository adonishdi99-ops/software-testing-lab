"""Discount function for task 3.1 (decision table testing).

Rules:
    VIP customers always get 20%, whatever the order amount or coupon.
    Regular customers get 10% on large orders, plus 5% with a coupon.
"""

LARGE_ORDER = 50_000  # naira


def discount_percent(customer_type, order_amount, has_coupon):
    """Return the discount, in percent, for one order."""
    if customer_type not in ("regular", "vip"):
        raise ValueError(f"unknown customer type: {customer_type}")
    if order_amount <= 0:
        raise ValueError("order amount must be greater than zero")

    if customer_type == "vip":
        return 20

    percent = 0
    if order_amount >= LARGE_ORDER:
        percent += 10
    if has_coupon:
        percent += 5
    return percent
