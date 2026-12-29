I'd write this as two functions instead of one `export(rows, fmt, header, pretty)`. `header` does nothing for JSON and `pretty` does nothing for CSV. A combined function would accept `export(rows, "json", header=False)` and quietly ignore the option.

```python
import csv
import io
import json
from typing import Any, Mapping, Sequence

Row = Mapping[str, Any]


def to_csv(rows: Sequence[Row], *, header: bool = True) -> str:
    """Columns are every key seen, in first-seen order; a missing key gives an empty cell."""
    if not rows:
        return ""
    fields = list(dict.fromkeys(key for row in rows for key in row))
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=fields, restval="")
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()


def to_json(rows: Sequence[Row], *, pretty: bool = False) -> str:
    return json.dumps(rows, indent=2 if pretty else None, ensure_ascii=False)
```

**Why it's built this way:**

- **Format chosen at runtime** (for example, a CLI option): pick the function where the format comes in, with `{"csv": to_csv, "json": to_json}[fmt](rows)`. Some teams prefer one `export()` because it's a single entry point that's easy to find. That costs you options that only work for one format. Your call.
- **Rows with different keys:** the usual shortcut, `DictWriter(fieldnames=rows[0].keys())`, raises `ValueError` as soon as a later row has a key the first row didn't. Taking every key seen avoids that.
- **Empty input:** returns `""`. Without the guard, the header would be a stray blank line.
- **Returns strings instead of writing files:** the caller decides where the output goes, and you can test the functions with plain values. If you write CSV to a file, open it with `newline=""`, or you'll get `\r\r\n` on Windows. For very large exports, pass in a file object instead of building the whole string in memory.

**Risks to decide on (not handled above):**

1. **JSON:** `datetime` and `Decimal` raise `TypeError`. I left that on purpose, so bad data fails loudly. If you'd rather convert those values to text, add `default=str`.
2. **CSV, nested values:** a dict or list inside a row is written as its Python repr (`{'a': 1}`), not as JSON. If that matters, convert nested values with `json.dumps` first.
3. **CSV, spreadsheets:** if users open the file in Excel, cells starting with `=`, `+`, `-` or `@` can run as formulas. Prefix them with `'` if the data comes from users.

**A check you can do by hand:**

```python
rows = [{"id": 1, "name": "Ada"}, {"id": 2, "email": "b@x"}]
assert to_csv(rows) == "id,name,email\r\n1,Ada,\r\n2,,b@x\r\n"
assert to_csv(rows, header=False) == "1,Ada,\r\n2,,b@x\r\n"
assert to_json([{"id": 1}], pretty=True) == '[\n  {\n    "id": 1\n  }\n]'
```

- `email` first appears in row 2, so it becomes the third column, and Ada's cell for it is empty.
- Row 2 has no `name`, hence `2,,b@x`.
- The `csv` module ends lines with `\r\n` by default, which is what RFC 4180 specifies.

Sources: Martin, *Clean Code* p. 41 (on flag arguments, behind the split); Seemann, "Impureim sandwich" (on returning strings and leaving file writing to the caller).