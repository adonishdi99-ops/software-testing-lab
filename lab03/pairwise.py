"""Compare pairwise and exhaustive test counts for the form (task 3.3)."""

from itertools import product

from allpairspy import AllPairs

from registration_form import DROPDOWNS

FIELDS = list(DROPDOWNS)


def pairwise_forms():
    rows = AllPairs(list(DROPDOWNS.values()))
    return [dict(zip(FIELDS, row)) for row in rows]


def exhaustive_forms():
    return [dict(zip(FIELDS, row)) for row in product(*DROPDOWNS.values())]


if __name__ == "__main__":
    pairwise, exhaustive = pairwise_forms(), exhaustive_forms()
    print("No. " + "".join(f"{field:<16}" for field in FIELDS))
    for number, form in enumerate(pairwise, start=1):
        print(f"{number:<4}" + "".join(f"{v:<16}" for v in form.values()))
    saved = 100 * (1 - len(pairwise) / len(exhaustive))
    print(f"\nExhaustive tests: {len(exhaustive)}")
    print(f"Pairwise tests:   {len(pairwise)}")
    print(f"Reduction:        {saved:.1f}%")
