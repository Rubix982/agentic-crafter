```python
from __future__ import annotations

import csv
import io
import json
from dataclasses import dataclass
from typing import Generic, TypeVar, Union

T = TypeVar("T")
E = TypeVar("E")


@dataclass(frozen=True)
class Ok(Generic[T]):
    value: T


@dataclass(frozen=True)
class Err(Generic[E]):
    reason: E


Result = Union[Ok[T], Err[E]]


@dataclass(frozen=True)
class ReportRow:
    customer: str
    orders: int
    revenue: float


def parse_report(raw: object) -> Result[list[ReportRow], str]:
    """Boundary: validate the untrusted list of dicts once, into typed rows."""
    if not isinstance(raw, list):
        return Err("report must be a list")
    rows: list[ReportRow] = []
    for i, item in enumerate(raw):
        if not isinstance(item, dict):
            return Err(f"row {i}: expected a dict, got {type(item).__name__}")
        missing = {"customer", "orders", "revenue"} - item.keys()
        if missing:
            return Err(f"row {i}: missing keys {sorted(missing)}")
        customer, orders, revenue = item["customer"], item["orders"], item["revenue"]
        if not isinstance(customer, str):
            return Err(f"row {i}: customer must be a string")
        if isinstance(orders, bool) or not isinstance(orders, int):
            return Err(f"row {i}: orders must be an integer")
        if isinstance(revenue, bool) or not isinstance(revenue, (int, float)):
            return Err(f"row {i}: revenue must be a number")
        rows.append(ReportRow(customer=customer, orders=orders, revenue=float(revenue)))
    return Ok(rows)


def export_csv(rows: list[ReportRow]) -> str:
    buffer = io.StringIO()
    writer = csv.writer(buffer)
    writer.writerow(["customer", "orders", "revenue"])
    for row in rows:
        writer.writerow([row.customer, row.orders, row.revenue])
    return buffer.getvalue()


def export_json(rows: list[ReportRow]) -> str:
    return json.dumps(
        [{"customer": r.customer, "orders": r.orders, "revenue": r.revenue} for r in rows],
        indent=2,
    )


# Caller decides the format by choosing the function:
# match parse_report(monthly_report):
#     case Ok(rows):  text = export_csv(rows)   # or export_json(rows)
#     case Err(reason): log.warning("bad report: %s", reason)
```

`parse_report` validates the raw dicts once at the boundary and returns `Ok(rows)` or `Err(reason)`, so the exporters can trust their typed input and never fail on bad data. The caller picks the format by calling `export_csv` or `export_json`; there is no `format=` flag. Both exporters return text and write no files, and the repeated field list stays inline because it only has two uses so far (swap in the project's own `Result` type if one already exists).