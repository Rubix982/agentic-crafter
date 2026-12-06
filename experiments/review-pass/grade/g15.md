I found four problems in this change.

**Bugs**

1. **The CSV has no header row.** The route calls `export_report(rows, True, False)`, so `include_header` is off for the only caller, even though it defaults to on. Nobody reading `True, False` can tell that. Unless someone asked for headerless files, this is a bug.
2. **Formula injection.** `name` goes straight into a file that admins will open in Excel, and a name like `=HYPERLINK(...)` will run as a formula. Put a `'` in front of text cells that start with `= + - @ \t \r`. Do this for `name` only, so negative totals stay numbers.
3. **Unknown formats quietly return JSON.** `?format=CSV` or `?format=xlsx` gets a 200 with a JSON body. A wrong format is bad input that will happen, so return a 400 rather than falling back.
4. **The two formats can drift apart.** JSON uses `to_dict()` while CSV hard-codes three fields. If a field is added to `to_dict()`, the CSV silently leaves it out. Either build the CSV from `to_dict()` with `csv.DictWriter`, or name the subset in a constant so it's clearly on purpose.

**Design**

- `as_csv` is a flag that makes one function do two jobs. Split it into `report_to_json` and `report_to_csv`. Drop `include_header` until someone actually needs files without a header.
- Add `Content-Disposition: attachment` so the browser downloads `report-42.csv` instead of showing it as text.

```python
CSV_FIELDS = ["id", "name", "total"]

def _safe_text(value):
    s = "" if value is None else str(value)
    return "'" + s if s[:1] in ("=", "+", "-", "@", "\t", "\r") else s

def report_to_csv(rows):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(CSV_FIELDS)
    for r in rows:
        w.writerow([r.id, _safe_text(r.name), r.total])
    return buf.getvalue()

def report_to_json(rows):
    return json.dumps([r.to_dict() for r in rows], indent=2)

@app.get("/admin/reports/<int:report_id>/export")
def export(report_id):
    fmt = request.args.get("format", "json")
    if fmt not in ("json", "csv"):
        abort(400, "format must be json or csv")
    rows = load_rows(report_id)
    if fmt == "csv":
        return Response(report_to_csv(rows), mimetype="text/csv",
            headers={"Content-Disposition":
                     f'attachment; filename="report-{report_id}.csv"'})
    return Response(report_to_json(rows), mimetype="application/json")
```

Checking the format before `load_rows` also keeps bad requests away from the database. The JSON path works exactly as before.

**Tests to add** (the diff has none):
- The CSV has a header row.
- A name containing a comma, a quote and a newline reads back unchanged through `csv.reader`.
- `=1+1` comes out escaped.
- An unknown format gets a 400.
- The JSON output is byte-for-byte the same as today.

Sources: Clean Code p. 41 (flag arguments); The Pragmatic Programmer pp. 123, 127 (treat bad input as a normal case); Fowler, "Yagni".