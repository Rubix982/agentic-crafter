```python
import csv
import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation

REQUIRED_COLUMNS = ("id", "email", "amount", "date")
EMAIL_RE = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


@dataclass(frozen=True)
class Order:
    id: str
    email: str
    amount: Decimal
    date: date


def import_orders(path):
    """Parse a customer-orders CSV.

    Returns (orders, errors): `orders` is a list of Order and `errors` is a list of
    (line_number, [problem, ...]) for each rejected row (the header is line 1).
    Raises ValueError if a required column is missing from the header.
    """
    orders, errors, seen_ids = [], [], set()

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        header = [(h or "").strip().lower() for h in reader.fieldnames or []]
        missing = [c for c in REQUIRED_COLUMNS if c not in header]
        if missing:
            raise ValueError(f"CSV is missing column(s): {', '.join(missing)}")
        reader.fieldnames = header

        for row in reader:
            line = reader.line_num
            problems = []
            if None in row:  # DictReader stores surplus values under the key None
                problems.append("row has more fields than the header")
            raw = {c: (row.get(c) or "").strip() for c in REQUIRED_COLUMNS}

            order_id = raw["id"]
            if not order_id:
                problems.append("id is empty")
            elif order_id in seen_ids:
                problems.append(f"duplicate id {order_id!r}")

            email = raw["email"]
            if not email:
                problems.append("email is empty")
            elif not EMAIL_RE.fullmatch(email):
                problems.append(f"invalid email {email!r}")

            amount = None
            if not raw["amount"]:
                problems.append("amount is empty")
            else:
                try:
                    amount = Decimal(raw["amount"])
                except InvalidOperation:
                    problems.append(f"amount {raw['amount']!r} is not a number")
                else:
                    if not amount.is_finite() or amount <= 0:
                        problems.append(f"amount {raw['amount']!r} must be a positive number")
                    elif amount.as_tuple().exponent < -2:
                        problems.append(f"amount {raw['amount']!r} has more than 2 decimal places")

            order_date = None
            if not raw["date"]:
                problems.append("date is empty")
            elif not DATE_RE.fullmatch(raw["date"]):
                problems.append(f"date {raw['date']!r} is not in YYYY-MM-DD format")
            else:
                try:
                    order_date = date.fromisoformat(raw["date"])
                except ValueError:
                    problems.append(f"date {raw['date']!r} is not a real calendar date")

            if problems:
                errors.append((line, problems))
            else:
                seen_ids.add(order_id)
                orders.append(Order(order_id, email, amount, order_date))

    return orders, errors
```

`import_orders(path)` returns `(orders, errors)`, where each error is `(line_number, [problems])` and the line number matches the file with the header as line 1. Each row is checked completely, so every problem is reported at once: empty or duplicate id, malformed email, a non-numeric, non-positive or over-2-decimal amount, and a date that is badly formatted or doesn't exist (e.g. 2024-02-30). Amounts are parsed as `Decimal` to avoid float rounding, and a missing required column raises `ValueError` before any rows are read.