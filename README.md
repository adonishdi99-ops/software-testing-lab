# software-testing-lab

SEN 205 (Software Testing and Quality Assurance), Group 3.

## Lab 3: Black-box testing II

| Task | Code | Tests |
|---|---|---|
| 3.1 Decision table | `lab03/discount.py` | `lab03/test_discount.py` |
| 3.2 State transitions | `lab03/online_order.py`, `lab03/order_states.png` | `lab03/test_online_order.py` |
| 3.3 Pairwise testing | `lab03/registration_form.py`, `lab03/pairwise.py` | `lab03/test_registration_form.py` |

## Run

    python -m venv venv
    venv\Scripts\activate          # Linux/macOS: source venv/bin/activate
    pip install -r requirements.txt
    pytest -v
    python lab03/pairwise.py

## AI use

Claude (Anthropic) was used to write the code and tests, run them and prepare the report.
