```python
import csv
import re
from dataclasses import dataclass
from datetime import date, datetime
from decimal import Decimal, InvalidOperation

REQUIRED = ("id", "email", "amount", "date")
EMAIL_RE = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


@dataclass
class Order:
    id: str
    email: str
    amount: Decimal
    date: date


@dataclass
class RowError:
    row: int              # line number in the file (header = 1)
    problems: list[str]


def import_orders(path) -> tuple[list[Order], list[RowError]]:
    orders: list[Order] = []
    errors: list[RowError] = []
    accepted_ids: dict[str, int] = {}

    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        reader.fieldnames = [h.strip().lower() for h in (reader.fieldnames or [])]
        missing = [c for c in REQUIRED if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"CSV is missing required column(s): {', '.join(missing)}")

        for row in reader:
            row_num = reader.line_num
            problems: list[str] = []

            if None in row:
                problems.append(f"{len(row[None])} unexpected extra field(s)")
            v = {k: (row[k] or "").strip() for k in REQUIRED}

            # id
            if not v["id"]:
                problems.append("id is missing")
            elif v["id"] in accepted_ids:
                problems.append(f"duplicate id {v['id']!r} (already used on row {accepted_ids[v['id']]})")

            # email
            if not v["email"]:
                problems.append("email is missing")
            elif not EMAIL_RE.fullmatch(v["email"]):
                problems.append(f"invalid email {v['email']!r}")

            # amount
            amount = None
            if not v["amount"]:
                problems.append("amount is missing")
            else:
                try:
                    amount = Decimal(v["amount"])
                    if not amount.is_finite():
                        raise InvalidOperation
                except InvalidOperation:
                    problems.append(f"amount {v['amount']!r} is not a number")
                else:
                    if amount <= 0:
                        problems.append(f"amount must be positive, got {v['amount']}")
                    elif amount.as_tuple().exponent < -2:
                        problems.append(f"amount {v['amount']} has more than 2 decimal places")

            # date
            order_date = None
            if not v["date"]:
                problems.append("date is missing")
            elif not DATE_RE.fullmatch(v["date"]):
                problems.append(f"date {v['date']!r} is not in YYYY-MM-DD format")
            else:
                try:
                    order_date = datetime.strptime(v["date"], "%Y-%m-%d").date()
                except ValueError:
                    problems.append(f"date {v['date']!r} is not a real calendar date")

            if problems:
                errors.append(RowError(row_num, problems))
            else:
                accepted_ids[v["id"]] = row_num
                orders.append(Order(v["id"], v["email"], amount, order_date))

    return orders, errors
```

`import_orders(path)` returns `(orders, errors)`: each valid row becomes an `Order` with a `Decimal` amount and a real `date`, and each `RowError` holds the file line number (header = 1) plus every problem on that row, not just the first. Rows are rejected for extra fields, missing values, duplicate ids, malformed emails, amounts that are non-numeric, not positive, or have more than 2 decimals, and dates that aren't strict YYYY-MM-DD or don't exist (e.g. `2024-02-30`). A missing required column raises `ValueError`, because that's a problem with the whole file rather than with one row.