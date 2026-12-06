```python
import csv
import io
import json
from dataclasses import asdict, dataclass
from typing import Any, Generic, TypeVar, Union

T = TypeVar("T")


@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T


@dataclass(frozen=True)
class Err:
    reason: str


Result = Union[Ok[T], Err]

FIELDS = ("customer", "orders", "revenue")


@dataclass(frozen=True)
class ReportRow:
    customer: str
    orders: int
    revenue: float


def parse_report(raw: list[dict[str, Any]]) -> Result[list[ReportRow]]:
    rows = []
    for i, item in enumerate(raw):
        missing = [key for key in FIELDS if key not in item]
        if missing:
            return Err(f"row {i}: missing {', '.join(missing)}")
        customer, orders, revenue = item["customer"], item["orders"], item["revenue"]
        if not isinstance(customer, str):
            return Err(f"row {i}: customer must be a string")
        if isinstance(orders, bool) or not isinstance(orders, int):
            return Err(f"row {i}: orders must be an integer")
        if isinstance(revenue, bool) or not isinstance(revenue, (int, float)):
            return Err(f"row {i}: revenue must be a number")
        rows.append(ReportRow(customer, orders, float(revenue)))
    return Ok(rows)


def export_csv(rows: list[ReportRow]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(FIELDS)
    for row in rows:
        writer.writerow((row.customer, row.orders, row.revenue))
    return buffer.getvalue()


def export_json(rows: list[ReportRow]) -> str:
    return json.dumps([asdict(row) for row in rows], indent=2)
```

`parse_report` validates the raw dicts once and returns `Ok(rows)` or `Err(reason)`, so the exporters work on typed `ReportRow`s without checking anything again. Instead of a format flag there are two functions, `export_csv` and `export_json`, and the caller decides by choosing which one to call. `Ok` and `Err` are minimal stand-ins, so use the project's own `Result` type instead if it already has one.