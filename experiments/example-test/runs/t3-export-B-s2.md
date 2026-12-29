I'd write two small functions, one per format, and add a thin dispatcher for when the format arrives as a string (from a CLI flag or config, say). That way `header` and `pretty` sit only on the function where they mean something. Nobody has to wonder what `pretty=True` does to a CSV.

```python
import csv
import io
import json
from typing import Any, Literal

Row = dict[str, Any]

def to_csv(rows: list[Row], *, header: bool = True) -> str:
    # Columns: every key from every row, in the order first seen.
    fields = list(dict.fromkeys(k for row in rows for k in row))
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fields, restval="")
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()

def to_json(rows: list[Row], *, pretty: bool = False) -> str:
    return json.dumps(rows, indent=2 if pretty else None, ensure_ascii=False)

def export_rows(rows: list[Row], fmt: Literal["csv", "json"], *,
                header: bool = True, pretty: bool = False) -> str:
    if fmt == "csv":
        return to_csv(rows, header=header)
    if fmt == "json":
        return to_json(rows, pretty=pretty)
    raise ValueError(f"unknown export format: {fmt!r}")
```

**Why it's built this way:**
- **It returns a string and writes nothing.** The caller handles the file (open it with `newline=""` for CSV) or the HTTP response. That keeps the functions pure and easy to test. If the data gets large, switch to taking a `TextIO` and streaming into it.
- **Columns are every key across all rows.** If you used only the first row's keys, any key that first appears in a later row would make `DictWriter` raise. Missing values become empty cells.
- **An unknown format raises an error** instead of quietly falling back to one of the two.
- **JSON fails on values it can't encode.** A `datetime` or `Decimal` raises `TypeError`. I left out `default=str` on purpose, because it would quietly turn numbers into strings. Add it only if that's what you want.
- **No plugin registry.** With two formats, an `if` is easier to read and easier to delete.

**Caveats to decide on:**
1. With `header=False` and rows whose keys differ, the column order isn't visible to whoever reads the file. You may want to pass `fields` in explicitly.
2. Nested dicts or lists in CSV come out as their Python `repr`. Flatten them first or reject them.
3. If the CSV is opened in Excel, cells starting with `=`, `+`, `-` or `@` run as formulas. Escape them if users control the data.
4. `rows` must be a list, not a generator, because `to_csv` reads it twice.

**A check you can do by hand:**

```python
rows = [{"id": 1, "name": "Ann"}, {"id": 2, "note": "a,b"}]
assert to_csv(rows) == 'id,name,note\r\n1,Ann,\r\n2,,"a,b"\r\n'
assert to_json([{"a": 1}], pretty=True) == '[\n  {\n    "a": 1\n  }\n]'
```

Why the first assert holds: the columns are `id, name` from row 1 plus `note` from row 2. Row 1 has no `note`, so its line ends with an empty cell. Row 2 has no `name`, so it gets an empty cell in the middle, and `"a,b"` is quoted because it contains a comma. The `csv` module ends lines with `\r\n` by default, as RFC 4180 specifies.

Sources: Clean Code p. 41 (avoid flag arguments); The Pragmatic Programmer p. 121 (crash early); Seemann, "Impureim sandwich" (input and output at the edges).