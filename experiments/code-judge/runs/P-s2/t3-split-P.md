## Design decisions and trade-offs

1. **How a report is defined.**
   - **Methods on one class (current):** Simple, but every new report edits the same file. That causes merge conflicts and copy-paste.
   - **One subclass per report:** Flexible, but the inheritance hides the overall flow.
   - **A data object run by one shared pipeline:** A new report is about six lines and touches no shared code. You do need a fallback for reports that need Python logic.

2. **Where caching, formatting and email live.** Right now they're repeated in every method, so a cache fix has to be applied N times. A single pipeline means one fix, but it has to stay generic.

3. **Generating vs. sending.** Putting `email_to` in every report ties the two together. Splitting them lets you add Slack or S3 without touching any report. The cost is that callers make two calls.

4. **Connection lifetime.** Connecting in `__init__` means tests need a live DB and SMTP server. Also, an SMTP connection held open for hours will time out (`SMTPServerDisconnected`). Passing the connections in adds a little setup code.

5. **Caching.** Each report builds its key by hand, so keys can collide or drift. Nothing ever expires, so a date range that includes today stays stale forever. Building keys from report name + params fixes the drift. An expiry time (TTL) adds some complexity, but you need one.

6. **Formatting.** An if/elif chain vs. a dict of formatters. There are also real bugs here: the CSV doesn't quote commas, and the HTML doesn't escape values, which is an injection risk.

## Recommendation

Split along the line of change. Reports change twice a month; the plumbing almost never does. So make each report a piece of data, and turn the plumbing into three small classes. Stop there: abstract interfaces for each concern would be overkill for five people.

```python
# reports/definitions.py — the only file most PRs touch
@dataclass(frozen=True)
class Report:
    name: str
    sql: str
    headers: list[str]
    subject: str                      # formatted with params
    transform: Callable | None = None # escape hatch for Python logic

SALES = Report("sales",
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region",
    ["region", "total"], "Sales {start} to {end}")

CHURN = Report("churn",
    "SELECT plan, COUNT(*) FROM cancellations "
    "WHERE date_trunc('month', day) = %(month)s GROUP BY plan",
    ["plan", "cancelled"], "Churn {month}")
```

```python
# reports/formatting.py
def to_csv(rows, headers):
    buf = io.StringIO()
    w = csv.writer(buf); w.writerow(headers); w.writerows(rows)
    return buf.getvalue()

def to_html(rows, headers): ...   # html.escape() every cell

FORMATTERS = {"csv": to_csv, "html": to_html}
```

```python
# reports/runner.py
class ReportRunner:
    def __init__(self, db, cache):          # passed in; fakes in tests
        self.db, self.cache = db, cache

    def run(self, report, fmt="csv", **params):
        key = "-".join([report.name, fmt, *(f"{k}={params[k]}" for k in sorted(params))])
        if (data := self.cache.get(key)) is None:
            rows = self.db.execute(report.sql, params).fetchall()
            if report.transform:
                rows = report.transform(rows)
            data = FORMATTERS[fmt](rows, report.headers)
            self.cache.set(key, data)
        return data

# reports/mailer.py
class Mailer:
    def __init__(self, host): self.host = host
    def send(self, to, subject, body):
        msg = EmailMessage(); msg["To"], msg["Subject"] = to, subject
        msg.set_content(body)
        with smtplib.SMTP(self.host) as s:   # new connection per send
            s.send_message(msg)
```

Calling code:

```python
data = runner.run(SALES, start=s, end=e)
if email_to:
    mailer.send(email_to, SALES.subject.format(start=s, end=e), data)
```

**Notes:**
- **Fallback for complex reports:** Use `transform` before reaching for subclasses. If a report outgrows "SQL + headers", give `Report` an optional `fetch(db, **params)` function instead.
- **Cache expiry:** Skip the cache or use a short expiry when the date range includes today. Consider caching the rows rather than the formatted output, so CSV and HTML share one entry.
- **Migrate gradually:** Keep `ReportService.sales_report(...)` as a thin wrapper around the runner so callers don't break. Move one report per PR, then delete the wrappers.
- **Tests:** Test the runner with a fake DB and a dict as the cache. The formatters are pure functions, so test them directly. Give each report one SQL test against a test database.

Result: a new report is one definition and one test, and nobody edits shared code.