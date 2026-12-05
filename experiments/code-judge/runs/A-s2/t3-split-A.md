Every report repeats the same steps: cache lookup, query, format, cache write, email. Only the SQL, the headers and the email subject change. So split along that line. Write the pipeline once, and make each report a small definition that holds just those three things.

```python
# reports/core.py
@dataclass(frozen=True)
class Report:
    name: str
    sql: str          # named params: %(start)s
    headers: list[str]
    subject: str      # "Sales {start} to {end}"

    def cache_key(self, params, fmt):
        args = "-".join(f"{k}={params[k]}" for k in sorted(params))
        return f"{self.name}-{args}.{fmt}"

def to_csv(rows, headers):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(headers)
    w.writerows(rows)
    return buf.getvalue()

def to_html(rows, headers): ...  # as now, plus html.escape() per cell

FORMATTERS = {"csv": to_csv, "html": to_html}

class FileCache:
    def __init__(self, dir): self.dir = Path(dir)
    def get(self, key):
        p = self.dir / key
        return p.read_text() if p.exists() else None
    def set(self, key, data): (self.dir / key).write_text(data)

class ReportRunner:
    def __init__(self, db, cache):
        self.db, self.cache = db, cache

    def run(self, report, params, fmt="csv"):
        key = report.cache_key(params, fmt)
        data = self.cache.get(key)
        if data is None:
            rows = self.db.execute(report.sql, params).fetchall()
            data = FORMATTERS[fmt](rows, report.headers)
            self.cache.set(key, data)
        return data

class Mailer:
    def __init__(self, host): self.host = host
    def send(self, to, subject, body):
        msg = EmailMessage()
        msg["To"], msg["Subject"] = to, subject
        msg.set_content(body)
        with smtplib.SMTP(self.host) as smtp:
            smtp.send_message(msg)
```

Adding a report now means adding a new file that nobody else is editing:

```python
# reports/churn.py
CHURN = Report(
    name="churn",
    sql="SELECT plan, COUNT(*) FROM cancellations "
        "WHERE date_trunc('month', day) = %(month)s GROUP BY plan",
    headers=["plan", "cancelled"],
    subject="Churn {month}",
)
```

Email is no longer part of building a report. The caller handles it:

```python
params = {"month": m}
data = runner.run(CHURN, params, "html")
if email_to:
    mailer.send(email_to, CHURN.subject.format(**params), data)
```

**Why this shape**
- New reports stop causing merge conflicts. The core only changes when you add a format or change caching, which is rare.
- Each piece can be tested on its own. Formatters take plain lists. The runner works with a fake DB and a dict as the cache. Tests never need an SMTP server.

**Bugs to fix while you're in there**
- **SMTP connection:** it's opened in `__init__`, and the server will drop it after it sits idle. Connect for each send instead, as `Mailer` does above.
- **Stale cache:** entries never expire. A sales report whose range includes today keeps the numbers from its first run. Add a TTL, or don't cache ranges that are still open.
- **Escaping:** the hand-rolled CSV breaks when a value contains a comma, and the HTML doesn't escape anything. The `csv` module and `html.escape` fix both.
- **Threads:** one shared psycopg connection isn't safe across threads. If this runs inside a web app, use a pool.

**Don't overbuild**
At two reports a month you don't need a base class with a template method or automatic plugin discovery. A plain dict, `REPORTS = {"sales": SALES, "churn": CHURN}`, is enough. Some report will eventually need two queries or some Python processing. When that happens, add an optional `fetch(db, params) -> rows` field to `Report` and have the runner call it instead of `sql`. Wait for that first real case before adding it.

**Migration**
1. Keep `ReportService` as a thin wrapper so callers don't change. For example, `sales_report` becomes a call to `runner.run(SALES, ...)` plus the optional email.
2. Before moving each report, write a test that records its current output exactly.
3. Move one report per PR.

That recorded-output test matters most for CSV. The `csv` module quotes values that need it, and by default ends lines with `\r\n`. Setting `lineterminator="\n"`, as above, keeps the output byte-for-byte the same for normal data.