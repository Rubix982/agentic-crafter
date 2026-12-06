```python
import csv
import io
import json

FIELDS = ("customer", "orders", "revenue")

def export_report(rows, fmt="csv"):
    """Return the report as CSV or JSON text. fmt must be 'csv' or 'json'."""
    fmt = fmt.lower()
    if fmt == "csv":
        buf = io.StringIO()
        writer = csv.DictWriter(buf, fieldnames=FIELDS, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
        return buf.getvalue()
    if fmt == "json":
        return json.dumps([{k: r.get(k) for k in FIELDS} for r in rows], indent=2)
    raise ValueError(f"Unsupported format: {fmt!r} (use 'csv' or 'json')")


if __name__ == "__main__":
    report = [
        {"customer": "Acme", "orders": 12, "revenue": 3400.50},
        {"customer": "Globex", "orders": 7, "revenue": 1899.00},
    ]
    print(export_report(report, "csv"))
    print(export_report(report, "json"))
```

The caller picks the format with the `fmt` argument, and the function returns text that can be printed, written to a file, or sent over HTTP. Both formats use the same fixed column order (`customer`, `orders`, `revenue`), and any extra keys are ignored. An unknown format raises a `ValueError` instead of failing silently.