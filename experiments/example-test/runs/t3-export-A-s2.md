```python
import csv
import io
import json
from typing import Any, Literal, Mapping, Sequence


def export_records(
    records: Sequence[Mapping[str, Any]],
    fmt: Literal["csv", "json"] = "csv",
    *,
    header: bool = True,
    pretty: bool = False,
    fieldnames: Sequence[str] | None = None,
) -> str:
    """Serialize a list of dicts to CSV or JSON text.

    CSV:  columns are `fieldnames` if given (extra keys are ignored),
          otherwise the union of all keys in first-seen order.
          Missing values become empty cells. `header` toggles the header row.
    JSON: `pretty=True` indents by 2 spaces. Types JSON can't encode
          (datetime, Decimal, UUID, ...) are converted with str().
    """
    if fmt == "json":
        return json.dumps(
            list(records),
            indent=2 if pretty else None,
            ensure_ascii=False,
            default=str,
        )

    if fmt != "csv":
        raise ValueError(f"Unsupported format: {fmt!r}")

    if fieldnames is None:
        # dict.fromkeys de-dupes while preserving order, so column order is stable
        fieldnames = list(dict.fromkeys(k for r in records for k in r))

    buf = io.StringIO()
    writer = csv.DictWriter(
        buf,
        fieldnames=fieldnames,
        restval="",
        extrasaction="ignore",
    )
    if header:
        writer.writeheader()
    writer.writerows(records)
    return buf.getvalue()
```

Usage:

```python
rows = [{"id": 1, "name": "Ada"}, {"id": 2, "email": "bob@x.io"}]

print(export_records(rows, "csv"))
# id,name,email
# 1,Ada,
# 2,,bob@x.io

print(export_records(rows, "csv", header=False))
print(export_records(rows, "json", pretty=True))

# Writing to disk: newline="" matters for CSV on Windows
with open("out.csv", "w", newline="", encoding="utf-8") as f:
    f.write(export_records(rows, "csv"))
```

Design notes:

- **Heterogeneous rows.** Real data rarely has identical keys. Taking the union of keys avoids `DictWriter` raising on unexpected fields. Passing explicit `fieldnames` lets callers choose which columns appear and in what order.
- **Returns a string.** This keeps the function pure and easy to test. For very large exports, change the signature to accept a writable text stream (`TextIO`) and write to it directly instead of buffering. `DictWriter` and `json.dump` both support this.
- **`default=str`** stops JSON export from failing on common types like `datetime`. If you need strict behavior, remove it so unsupported types raise `TypeError`.
- **Line endings.** By default the `csv` module uses `\r\n` line endings, as RFC 4180 specifies. Pass `lineterminator="\n"` if your consumers expect Unix line endings.
- **Nested values.** In CSV, nested values are stringified with `repr`-like output. If you have nested data, either flatten it first or use JSON.
- **Security.** If untrusted data will be opened in Excel or Sheets, cells starting with `=`, `+`, `-` or `@` can run as formulas (CSV injection). Prefix such values with `'` before export.
- **Format-specific flags.** `header` only affects CSV and `pretty` only affects JSON. Each is silently ignored for the other format. If you'd rather catch misuse, raise an error in that case.