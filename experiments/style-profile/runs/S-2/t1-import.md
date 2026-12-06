```python
import csv
import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Generic, TextIO, TypeVar, Union

# --- Result type (reuse the project's own if it already has one) ---
T = TypeVar("T")
E = TypeVar("E")


@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T


@dataclass(frozen=True)
class Err(Generic[E]):
    reason: E


Result = Union[Ok[T], Err[E]]


# --- Domain types ---
@dataclass(frozen=True)
class Order:
    id: str
    email: str
    amount: Decimal
    date: date


@dataclass(frozen=True)
class RowError:
    row: int                    # physical line number in the file (header is line 1)
    problems: tuple[str, ...]


@dataclass(frozen=True)
class ImportReport:
    orders: list[Order]
    errors: list[RowError]


REQUIRED_COLUMNS = ("id", "email", "amount", "date")
EMAIL_RE = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
DATE_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2}")


def import_orders(source: TextIO) -> Result[ImportReport, str]:
    """Parse an orders CSV. Err only if the file as a whole is unusable."""
    reader = csv.DictReader(source)
    if reader.fieldnames is None:
        return Err("file is empty")
    reader.fieldnames = [name.strip() for name in reader.fieldnames]
    missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
    if missing:
        return Err(f"missing columns: {', '.join(missing)}")

    orders: list[Order] = []
    errors: list[RowError] = []
    for row in reader:
        match parse_order(row):
            case Ok(order):
                orders.append(order)
            case Err(problems):
                errors.append(RowError(reader.line_num, problems))
    return Ok(ImportReport(orders, errors))


def parse_order(row: dict) -> Result[Order, tuple[str, ...]]:
    """Validate one CSV row, collecting every problem rather than stopping at the first."""
    problems: list[str] = []

    if None in row:  # DictReader puts surplus fields under the None key
        problems.append("row has more fields than the header")

    order_id = (row["id"] or "").strip()
    if not order_id:
        problems.append("id is missing")

    email = (row["email"] or "").strip()
    if not EMAIL_RE.fullmatch(email):
        problems.append(f"email {email!r} is not a valid address")

    raw_amount = (row["amount"] or "").strip()
    try:
        amount = Decimal(raw_amount)
    except InvalidOperation:
        amount = None
    if amount is None or not amount.is_finite():
        problems.append(f"amount {raw_amount!r} is not a number")
    elif amount <= 0:
        problems.append(f"amount {raw_amount!r} must be positive")

    raw_date = (row["date"] or "").strip()
    order_date = None
    if DATE_RE.fullmatch(raw_date):
        try:
            order_date = date.fromisoformat(raw_date)
        except ValueError:
            pass  # e.g. 2024-02-30
    if order_date is None:
        problems.append(f"date {raw_date!r} is not a valid YYYY-MM-DD date")

    if problems:
        return Err(tuple(problems))
    return Ok(Order(order_id, email, amount, order_date))
```

The caller passes in an open file handle (e.g. `open("orders.csv", newline="", encoding="utf-8")`), and the function returns `Err` only if the header is unusable; otherwise it returns `Ok(ImportReport)` containing the typed `Order`s and a `RowError` for each bad row. Each row is checked once at this boundary, and every problem in the row is reported, not just the first. Row numbers are the file's line numbers (with the header as line 1), so they stay accurate even when the file contains blank lines.