Split it along what changes. Each new report adds only a query, its column headers and an email subject. Caching, formatting and emailing are the same every time, but right now that pipeline is copied into every method. So every new report edits one shared file, and with five people that file is where your merge conflicts come from. Make each report a short declaration and write the pipeline once.

```python
# reports/catalog.py: a new report is a new entry here
@dataclass(frozen=True)
class Report:
    name: str
    sql: str
    headers: tuple[str, ...]
    subject: str  # filled with .format(*params)

SALES = Report("sales",
    "SELECT region, SUM(amount) FROM sales WHERE day BETWEEN %s AND %s GROUP BY region",
    ("region", "total"), "Sales {0} to {1}")
CHURN = Report("churn",
    "SELECT plan, COUNT(*) FROM cancellations WHERE date_trunc('month', day) = %s GROUP BY plan",
    ("plan", "cancelled"), "Churn {0}")

# reports/formats.py: pure functions, no I/O
def to_csv(headers, rows): ...   # today's csv branch
def to_html(headers, rows): ...  # today's html branch
FORMATS = {"csv": to_csv, "html": to_html}

# reports/runner.py
class ReportRunner:
    def __init__(self, db, cache, mailer):  # built in main; fakes in tests
        self.db, self.cache, self.mailer = db, cache, mailer

    def render(self, report, params, fmt="csv"):
        key = "-".join([report.name, *map(str, params), fmt])  # same keys as today
        data = self.cache.get(key)
        if data is None:
            if fmt not in FORMATS:
                raise ValueError(fmt)
            rows = self.db.execute(report.sql, params).fetchall()
            data = FORMATS[fmt](report.headers, rows)
            self.cache.put(key, data)
        return data

    def email(self, report, params, data, to):
        self.mailer.send(to, report.subject.format(*params), data)

# reports/service.py: existing callers don't change
class ReportService:
    def __init__(self, runner):
        self.runner = runner

    def sales_report(self, start, end, fmt="csv", email_to=None):
        return self._run(SALES, (start, end), fmt, email_to)

    def churn_report(self, month, fmt="csv", email_to=None):
        return self._run(CHURN, (month,), fmt, email_to)

    def _run(self, report, params, fmt, email_to):
        data = self.runner.render(report, params, fmt)
        if email_to:
            self.runner.email(report, params, data, email_to)
        return data
```

`FileCache` (`get`/`put`) and `Mailer` (`send`) are today's private helpers moved into small classes of their own. The only change callers see is how the service is built: `ReportService(ReportRunner(psycopg.connect(url), FileCache(dir), Mailer(host)))` in main. If lots of code builds it the old way, keep a `from_config(db_url, smtp_host, cache_dir)` for a while.

**Why reports are data, not classes or methods:** you add reports often and formats rarely. So adding the thing you add often should mean adding one entry and editing nothing that already exists.

**The rule that keeps this from growing back to 400 lines:** some report won't fit (two queries, a computed column, a different caching rule). When that happens, don't add `if report.name == ...` or option flags to `render`. Give `Report` an optional `fetch(db, params)` that replaces the SQL for that one report. Flags and special cases piling up in shared code are how this turns back into one big class.

**Do it in steps.** First write tests that pin what both reports do today, using a fake db that returns fixed rows: check the CSV and HTML output, the cache keys and the email subjects. Then move the pieces out one at a time, keeping the existing class as the entry point until the end.

**Bugs I'd fix as separate changes.** These are in the code now, and the refactor keeps them on purpose:
1. **The cache never expires.** A sales range that includes today, or the current month's churn, stays frozen at its first run. Only cache periods that have ended, or add an expiry time.
2. **No escaping.** A region named `A, B` shifts the CSV columns, and a `<` in a plan name breaks the HTML. Use the `csv` module and `html.escape`.
3. **SMTP opens once at startup.** Mail servers drop idle connections, so a long-running process fails on the first email after a quiet spell. Open a connection per send inside `Mailer` (`with smtplib.SMTP(host) as s:`).
4. **Cache files.** `_read_cache` never closes its file, and a reader can catch a half-written one. Write to a temp file and `os.replace` it into place.

Sources: Martin, *Clean Code* p. 97 and SICP §2.4.3 (adding new kinds vs new operations); Metz, "The Wrong Abstraction" (flags in shared code); Feathers, *Working Effectively with Legacy Code* p. 186 (pin behaviour before changing it).