I wrote one small function per format, plus a thin `export` for when the format arrives as a string (from a CLI flag or config). This also means `header` never gets passed to JSON and `pretty` never gets passed to CSV.

```python
import csv
import io
import json
from typing import Any, Mapping, Sequence

Rows = Sequence[Mapping[str, Any]]


def to_csv(rows: Rows, *, header: bool = True) -> str:
    # Columns are the union of all keys, in first-seen order. A row missing
    # a key gets an empty cell; a row with an extra key doesn't crash DictWriter.
    fields = list(dict.fromkeys(key for row in rows for key in row))
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fields)
    if header:
        writer.writeheader()
    writer.writerows(rows)
    return buf.getvalue()


def to_json(rows: Rows, *, pretty: bool = False) -> str:
    return json.dumps(list(rows), indent=2 if pretty else None)


def export(rows: Rows, fmt: str, *, header: bool = True, pretty: bool = False) -> str:
    if fmt == "csv":
        return to_csv(rows, header=header)
    if fmt == "json":
        return to_json(rows, pretty=pretty)
    raise ValueError(f"unknown format {fmt!r}; expected 'csv' or 'json'")
```

**Design choices:**

- **It returns a string and doesn't write a file.** The caller decides where the output goes, and tests can compare strings without touching the disk. If you write the CSV to a file, open it with `newline=""`. Otherwise the `\r\n` line endings that `csv` writes become `\r\r\n` on Windows.
- **Unknown formats raise an error.** A misspelt `"jsn"` doesn't quietly fall back to CSV.
- **Values JSON can't handle (`datetime`, `Decimal`) raise `TypeError`.** I didn't add `default=str`, which would quietly turn them into strings that nobody chose. Convert them on purpose before exporting.
- **Two formats don't need a class hierarchy.** If you add a third or fourth, switch to a dict that maps each format name to its function.

**Things to know about CSV that you may want to handle:**

1. Nested dicts and lists end up as their Python repr (`{'a': 1}`), because CSV is flat. Flatten them first if that matters.
2. If the data comes from users and the file will be opened in Excel, cells starting with `=`, `+`, `-` or `@` can run as formulas. Prefix those cells with `'`.
3. An empty `rows` gives `""` even with `header=True`, because there are no keys to name columns. If you need fixed columns, add a `fieldnames` parameter.
4. Everything is built in memory. For large exports, write to a file object you pass in rather than returning a string.

**A check you can work through by hand:**

```python
rows = [{"id": 1, "name": "Ann"}, {"id": 2, "city": "Oslo"}]

assert to_csv(rows) == "id,name,city\r\n1,Ann,\r\n2,,Oslo\r\n"
assert to_csv(rows, header=False) == "1,Ann,\r\n2,,Oslo\r\n"
assert export(rows, "json") == '[{"id": 1, "name": "Ann"}, {"id": 2, "city": "Oslo"}]'
```

The columns are `id, name, city` because `city` first shows up in row 2. Row 1 has no city, so it ends with an empty cell. Row 2 has no name, so it has an empty cell in the middle. With `pretty=True`, the same JSON is spread over several lines with two-space indentation.

Sources: *Clean Code* ch. 3 (flag arguments); *Refactoring* p. 68 (a few stable cases don't need polymorphism); *The Pragmatic Programmer*, "Crash Early"; Seemann, "Impureim sandwich".