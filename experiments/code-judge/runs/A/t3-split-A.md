The real problem is copy-paste more than "too many responsibilities." Every report method repeats the same steps: check cache, query, format, write cache, email. Only the SQL, headers and subject line change between reports. So split along that line: each report becomes a small piece of data, and the shared steps are written once.

```python
# reports/definitions.py: the only file a new report touches
@dataclass(frozen=True)
class Report:
    name: str
    title: str                 # "Sales {start} to {end}"
    headers: tuple[str, ...]
    sql: str                   # named params: %(start)s

    def fetch(self, db, params):
        return db.execute(self.sql, params).fetchall()

SALES = Report("sales", "Sales {start} to {end}", ("region", "total"),
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region")

CHURN = Report("churn", "Churn {month}", ("plan", "cancelled"),
    "SELECT plan, COUNT(*) FROM cancellations "
    "WHERE date_trunc('month', day) = %(month)s GROUP BY plan")

REPORTS = {r.name: r for r in (SALES, CHURN)}
```

```python
# reports/formatting.py: pure functions
def to_csv(headers, rows):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(headers)
    w.writerows(rows)
    return buf.getvalue()

def to_html(headers, rows): ...  # html.escape every cell

FORMATTERS = {"csv": to_csv, "html": to_html}
```

```python
# reports/runner.py
class FileCache:
    def __init__(self, directory):
        self.dir = Path(directory)
    def get(self, key):
        p = self.dir / key
        return p.read_text() if p.exists() else None
    def set(self, key, data):
        (self.dir / key).write_text(data)

class ReportRunner:
    def __init__(self, db, cache):
        self.db, self.cache = db, cache

    def run(self, report, params, fmt="csv"):
        formatter = FORMATTERS[fmt]  # fail before doing work
        key = "-".join([report.name,
                        *(f"{k}={v}" for k, v in sorted(params.items())), fmt])
        data = self.cache.get(key)
        if data is None:
            data = formatter(report.headers, report.fetch(self.db, params))
            self.cache.set(key, data)
        return data

# reports/delivery.py
def email_report(smtp_host, to, report, params, body):
    msg = EmailMessage()
    msg["To"], msg["Subject"] = to, report.title.format(**params)
    msg.set_content(body)
    with smtplib.SMTP(smtp_host) as s:  # connect per send
        s.send_message(msg)
```

**Why this shape**

- **A new report is one definition plus one registry entry.** Nobody edits shared code, so reports added twice a month stop causing merge conflicts.
- **Emailing is separate from building the report.** Making a report and delivering it are different decisions, so the caller combines them. This also removes the `email_to=None` argument from every method.
- **Dependencies are passed in, not created in `__init__`.** You can test the runner with a fake DB and a dict as the cache. The formatters need nothing at all to test.
- **There's a way out for unusual reports.** If one needs several queries or some Python post-processing, subclass `Report` and override `fetch`. Don't build a plugin system, a report DSL or a `BaseReport` class hierarchy until you've hit that case several times. For a team of five, plain data covers most reports.

**Bugs to fix along the way**

- **CSV isn't quoted:** a comma in a region name breaks the file. **HTML isn't escaped**, so a cell containing `<script>` gets injected. The `csv` module and `html.escape` fix both.
- **The cache never expires:** a sales report whose range includes today stays stale forever. Either skip the cache for periods that haven't ended, or add a time limit (TTL).
- **The SMTP connection is opened once at startup:** the server will drop it after a while, and the next email fails. Connect for each send instead.
- **Cache keys become filenames:** if params can come from users, validate them so nobody can sneak in a `../` path.

**Migration: avoid a big rewrite**

1. Merge the runner, cache and formatters first.
2. Turn `ReportService.sales_report` into a one-line wrapper that calls `runner.run(SALES, {"start": start, "end": end}, fmt)`. Existing callers keep working.
3. Move one report per PR. Compare the old and new output for each one before switching.
4. Once callers use `runner.run(REPORTS["sales"], ...)` directly, delete `ReportService`.

This leaves about 80 lines of shared code that rarely changes, plus a definitions file that grows by about 5 lines per report.