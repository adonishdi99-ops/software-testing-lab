"""Decision table tests for discount_percent (task 3.1)."""

import pytest

from discount import discount_percent

SMALL, LARGE = 20_000, 80_000


# One test per rule of the reduced decision table.
@pytest.mark.parametrize(
    "customer, amount, coupon, expected",
    [
        pytest.param("regular", SMALL, False, 0, id="R1-small-no-coupon"),
        pytest.param("regular", SMALL, True, 5, id="R2-small-coupon"),
        pytest.param("regular", LARGE, False, 10, id="R3-large-no-coupon"),
        pytest.param("regular", LARGE, True, 15, id="R4-large-coupon"),
        pytest.param("vip", SMALL, False, 20, id="R5-vip"),
    ],
)
def test_reduced_table_rule(customer, amount, coupon, expected):
    assert discount_percent(customer, amount, coupon) == expected


# Rule 5 replaced four rules, so check that amount and coupon really
# make no difference for a VIP.
@pytest.mark.parametrize("amount", [SMALL, LARGE])
@pytest.mark.parametrize("coupon", [False, True])
def test_vip_discount_ignores_amount_and_coupon(amount, coupon):
    assert discount_percent("vip", amount, coupon) == 20


# "Large" starts at exactly 50,000 naira.
@pytest.mark.parametrize("amount, expected", [(49_999, 0), (50_000, 10)])
def test_large_order_boundary(amount, expected):
    assert discount_percent("regular", amount, False) == expected


@pytest.mark.parametrize(
    "customer, amount", [("student", SMALL), ("regular", 0), ("vip", -1)]
)
def test_invalid_input_is_rejected(customer, amount):
    with pytest.raises(ValueError):
        discount_percent(customer, amount, False)
