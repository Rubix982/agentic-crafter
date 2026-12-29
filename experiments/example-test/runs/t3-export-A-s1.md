```python
import csv
import io
import json
from pathlib import Path
from typing import Any, Iterable, Literal, Mapping, Sequence


def export_records(
    records: Iterable[Mapping[str, Any]],
    fmt: Literal["csv", "json"] = "csv",
    *,
    header: bool = True,
    pretty: bool = False,
    fieldnames: Sequence[str] | None = None,
    path: str | Path | None = None,
) -> str:
    """Serialize records as CSV or JSON.

    header:     CSV only. Emit a header row.
    pretty:     JSON only. Indent the output.
    fieldnames: CSV column order. Defaults to the union of keys in first-seen order.
    path:       If given, also write the result to this file (UTF-8).

    Returns the serialized text.
    """
    records = list(records)  # allow generators; we may need two passes

    if fmt == "json":
        text = json.dumps(
            records,
            indent=2 if pretty else None,
            ensure_ascii=False,
            default=str,  # datetimes, Decimals, UUIDs -> str instead of crashing
        )
    elif fmt == "csv":
        if fieldnames is None:
            fieldnames = list(dict.fromkeys(k for r in records for k in r))
        buf = io.StringIO()
        writer = csv.DictWriter(
            buf,
            fieldnames=fieldnames,
            restval="",             # missing keys -> empty cell
            extrasaction="raise",   # unexpected keys -> fail loudly
        )
        if header and fieldnames:
            writer.writeheader()
        writer.writerows(records)
        text = buf.getvalue()
    else:
        raise ValueError(f"Unsupported format: {fmt!r} (expected 'csv' or 'json')")

    if path is not None:
        # newline="" stops Windows from turning the csv module's \r\n into \r\r\n
        Path(path).write_text(text, encoding="utf-8", newline="")
    return text
```

Usage:

```python
rows = [{"id": 1, "name": "Ada"}, {"id": 2, "email": "bob@x.io"}]
print(export_records(rows, "csv"))
# id,name,email
# 1,Ada,
# 2,,bob@x.io
print(export_records(rows, "json", pretty=True))
```

**Design notes**

- **Heterogeneous dicts.** Columns come from the union of all keys, in the order they first appear, so the output is stable. Missing values become empty cells. If you pass explicit `fieldnames`, any record with an unlisted key raises an error rather than silently losing data. Switch to `extrasaction="ignore"` if you want projection behavior instead.
- **Format-specific flags are ignored by the other format.** `header` only affects CSV and `pretty` only affects JSON. If you'd rather catch misuse, raise when one is passed with the wrong `fmt`.
- **`default=str`** is a pragmatic choice. Remove it if you want serialization of unknown types to fail strictly.
- **Nested values in CSV** are written using `str()`, which is rarely what you want. Flatten them before calling this.
- **Memory.** The function builds the whole output in memory. For large exports, write directly to an open file handle with `DictWriter`, and use JSON Lines instead of a single JSON array so you can stream.
- **Spreadsheet safety.** If the CSV will be opened in Excel and contains user input, escape cells that start with `=`, `+`, `-` or `@` to prevent formula injection.
- **Python version.** Requires 3.10 or later, because of the `X | None` type syntax and the `newline` argument to `write_text`.