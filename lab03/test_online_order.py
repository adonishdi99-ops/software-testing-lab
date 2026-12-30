"""State transition tests for OnlineOrder (task 3.2)."""

import pytest

from online_order import InvalidTransitionError, OnlineOrder

EVENTS = ["pay", "ship", "deliver", "cancel", "return"]

# Events that take a new order to each state.
PATH_TO = {
    "NEW": [],
    "PAID": ["pay"],
    "SHIPPED": ["pay", "ship"],
    "DELIVERED": ["pay", "ship", "deliver"],
    "CANCELLED": ["cancel"],
    "RETURNED": ["pay", "ship", "deliver", "return"],
}

# Copied from the state diagram, not from the code.
VALID = [
    ("NEW", "pay", "PAID"),
    ("NEW", "cancel", "CANCELLED"),
    ("PAID", "ship", "SHIPPED"),
    ("PAID", "cancel", "CANCELLED"),
    ("SHIPPED", "deliver", "DELIVERED"),
    ("DELIVERED", "return", "RETURNED"),
]
VALID_PAIRS = [(state, event) for state, event, _ in VALID]
INVALID = [
    (state, event)
    for state in PATH_TO
    for event in EVENTS
    if (state, event) not in VALID_PAIRS
]


def order_in(state):
    order = OnlineOrder()
    for event in PATH_TO[state]:
        order.handle(event)
    return order


@pytest.mark.parametrize("state", PATH_TO)
def test_every_state_can_be_reached(state):
    assert order_in(state).state == state


@pytest.mark.parametrize("state, event, next_state", VALID)
def test_valid_transition(state, event, next_state):
    order = order_in(state)
    order.handle(event)
    assert order.state == next_state


@pytest.mark.parametrize("state, event", INVALID)
def test_invalid_transition_is_rejected(state, event):
    order = order_in(state)
    with pytest.raises(InvalidTransitionError):
        order.handle(event)
    assert order.state == state
