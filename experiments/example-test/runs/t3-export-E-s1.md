I split this into two functions. `header` does nothing for JSON and `pretty` does nothing for CSV, so they are two separate jobs. A small `export` function picks between them when the format comes in as a string, for example from a CLI flag or a config file.

```python
import csv
import io
import json
from typing import Any, Mapping, Sequence

Rows = Sequence[Mapping[str, Any]]

def to_csv(rows: Rows, *, header: bool = True) -> str:
    if not rows:
        return ""
    # Columns from every row, in first-seen order
    fields = list(dict.fromkeys(k for row in rows for k in row))
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=fields, restval="", lineterminator="\n")
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return out.getvalue()

def to_json(rows: Rows, *, pretty: bool = False) -> str:
    return json.dumps(rows, indent=2 if pretty else None, ensure_ascii=False)

EXPORTERS = {"csv": to_csv, "json": to_json}

def export(rows: Rows, fmt: str, **options: Any) -> str:
    try:
        exporter = EXPORTERS[fmt]
    except KeyError:
        raise ValueError(f"unknown format {fmt!r}; expected one of {sorted(EXPORTERS)}") from None
    return exporter(rows, **options)
```

**Notes on the design:**
- **Columns come from all rows, not just the first.** If you used only `rows[0].keys()`, `DictWriter` would raise an error on a later row that has an extra key. Keys missing from a row become empty cells. Because the rows are read twice, `rows` has to be a list, not a generator.
- **The functions return strings and the caller writes the file.** That keeps them easy to test. Open CSV files with `newline=""`. If an export is too big to hold in memory, change the functions to take a file object instead.
- **Bad input raises an error.** An unknown format raises `ValueError`. `export(rows, "json", header=True)` raises `TypeError` rather than quietly ignoring the option. A `datetime` or `Decimal` value makes `json.dumps` raise. Add `default=str` only if converting those to text is acceptable. Note that CSV already converts every value to text, so without `default=str` the two formats treat such values differently.
- `lineterminator="\n"` keeps diffs clean. Remove it if you want the standard CSV line ending, `\r\n`.

**A judgement call:** one common rule says every boolean flag should become a separate function, such as `to_csv_with_header`. I kept `header` and `pretty` as keyword-only options. They adjust the output rather than switch to a different job, and `header=False` is clear where it's called.

**A risk to check:** if users open the CSV in Excel and the data comes from outside, a cell starting with `=`, `+`, `-` or `@` runs as a formula. If that applies to you, put `'` in front of those values.

**A check you can work through by hand:**
```python
rows = [{"id": 1, "name": "Ada"}, {"id": 2, "city": "Oslo"}]
assert to_csv(rows) == "id,name,city\n1,Ada,\n2,,Oslo\n"
assert to_csv(rows, header=False) == "1,Ada,\n2,,Oslo\n"
assert to_json([{"a": 1}], pretty=True) == '[\n  {\n    "a": 1\n  }\n]'
```
The columns are every key seen, in order: `id`, `name`, `city`. Row 1 has no `city` and row 2 has no `name`, so each of those becomes an empty cell. For example, `2,,Oslo` has nothing between its two commas.

Sources: Clean Code ch. 3 (flag arguments); The Pragmatic Programmer, "Crash Early"; Seemann, "Impureim sandwich".