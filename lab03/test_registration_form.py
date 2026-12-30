"""Pairwise tests for the registration form (task 3.3)."""

from itertools import combinations

import pytest

from pairwise import exhaustive_forms, pairwise_forms
from registration_form import DROPDOWNS, submit

FORMS = pairwise_forms()


def pairs_in(forms):
    """Every pair of (field, value) choices that appears in the forms."""
    return {pair for form in forms for pair in combinations(form.items(), 2)}


@pytest.mark.parametrize(
    "form", FORMS, ids=[f"row-{n}" for n in range(1, len(FORMS) + 1)]
)
def test_form_with_pairwise_values(form):
    part_time_in_hostel = (
        form["mode"] == "Part-time" and form["housing"] == "Hostel"
    )
    if part_time_in_hostel:
        assert submit(form) == "part-time students cannot get a hostel"
    else:
        assert submit(form) == "accepted"


def test_pairwise_covers_every_pair():
    assert pairs_in(FORMS) == pairs_in(exhaustive_forms())


def test_pairwise_needs_fewer_tests_than_exhaustive():
    assert len(exhaustive_forms()) == 4 * 3 * 2 * 2 * 2
    assert len(FORMS) < len(exhaustive_forms())


@pytest.mark.parametrize("field", DROPDOWNS)
def test_value_not_in_dropdown_is_rejected(field):
    form = exhaustive_forms()[0] | {field: "Other"}
    assert submit(form) == f"invalid {field}"
