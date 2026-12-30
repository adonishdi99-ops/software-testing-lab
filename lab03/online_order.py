"""Online order modelled as a state machine (task 3.2)."""


class InvalidTransitionError(Exception):
    """Raised when an event is not allowed in the current state."""


class OnlineOrder:
    # (current state, event) -> next state
    TRANSITIONS = {
        ("NEW", "pay"): "PAID",
        ("NEW", "cancel"): "CANCELLED",
        ("PAID", "ship"): "SHIPPED",
        ("PAID", "cancel"): "CANCELLED",
        ("SHIPPED", "deliver"): "DELIVERED",
        ("DELIVERED", "return"): "RETURNED",
    }

    def __init__(self):
        self.state = "NEW"

    def handle(self, event):
        """Move to the next state, or raise an error and stay put."""
        key = (self.state, event)
        if key not in self.TRANSITIONS:
            raise InvalidTransitionError(
                f"cannot {event} a {self.state} order"
            )
        self.state = self.TRANSITIONS[key]
