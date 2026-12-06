```python
import csv
import re
from dataclasses import dataclass
from datetime import date
from decimal import Decimal, InvalidOperation
from typing import Generic, TextIO, TypeVar, Union

T = TypeVar("T")
E = TypeVar("E")


# Replace with the project's Result type if one already exists.
@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T


@dataclass(frozen=True)
class Err(Generic[E]):
    reason: E


Result = Union[Ok[T], Err[E]]


@dataclass(frozen=True)
class Order:
    id: str
    email: str
    amount: Decimal
    date: date


@dataclass(frozen=True)
class RowError:
    row_number: int
    problems: tuple[str, ...]


@dataclass(frozen=True)
class OrderImport:
    orders: list[Order]
    errors: list[RowError]


REQUIRED_COLUMNS = ("id", "email", "amount", "date")
_EMAIL = re.compile(r"[^@\s]+@[^@\s]+\.[^@\s]+")
_ISO_DATE = re.compile(r"\d{4}-\d{2}-\d{2}")


def import_orders(csv_file: TextIO) -> Result[OrderImport, str]:
    reader = csv.DictReader(csv_file)
    if reader.fieldnames is None:
        return Err("file is empty")
    missing = [name for name in REQUIRED_COLUMNS if name not in reader.fieldnames]
    if missing:
        return Err(f"missing column(s): {', '.join(missing)}")

    orders: list[Order] = []
    errors: list[RowError] = []
    for row in reader:
        match parse_order(row):
            case Ok(order):
                orders.append(order)
            case Err(problems):
                errors.append(RowError(reader.line_num, problems))
    return Ok(OrderImport(orders, errors))


def parse_order(row: dict[str | None, str | None]) -> Result[Order, tuple[str, ...]]:
    if None in row:
        return Err(("row has more fields than the header",))
    fields = {name: (row.get(name) or "").strip() for name in REQUIRED_COLUMNS}

    results = (
        parse_id(fields["id"]),
        parse_email(fields["email"]),
        parse_amount(fields["amount"]),
        parse_date(fields["date"]),
    )
    match results:
        case (Ok(order_id), Ok(email), Ok(amount), Ok(order_date)):
            return Ok(Order(order_id, email, amount, order_date))
        case _:
            return Err(tuple(r.reason for r in results if isinstance(r, Err)))


def parse_id(text: str) -> Result[str, str]:
    return Ok(text) if text else Err("id is empty")


def parse_email(text: str) -> Result[str, str]:
    if _EMAIL.fullmatch(text):
        return Ok(text)
    return Err(f"email {text!r} is not a valid address")


def parse_amount(text: str) -> Result[Decimal, str]:
    try:
        amount = Decimal(text)
    except InvalidOperation:
        return Err(f"amount {text!r} is not a number")
    if not amount.is_finite() or amount <= 0:
        return Err(f"amount {text!r} must be a positive number")
    return Ok(amount)


def parse_date(text: str) -> Result[date, str]:
    if _ISO_DATE.fullmatch(text):
        try:
            return Ok(date.fromisoformat(text))
        except ValueError:
            pass
    return Err(f"date {text!r} is not a real date in YYYY-MM-DD format")
```

`import_orders` takes a file the caller has already opened (e.g. `open(path, newline="", encoding="utf-8")`) and returns `Err` only when the whole file is unusable; otherwise it returns `Ok` with typed `Order`s plus one `RowError` per bad row. Each bad row lists all of its problems at once. Row numbers come from `reader.line_num`, with the header as line 1, so they match the file even if it contains blank lines.