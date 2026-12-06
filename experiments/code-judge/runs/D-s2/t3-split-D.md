The 400 lines aren't really the problem. The problem is that adding a report, your most common change, means copying the cache → query → format → email steps into a class everyone edits. Split it so that a new report is one new definition and nothing shared changes.

**Step 0: pin the current behaviour.** Pass the DB, cache and mailer in instead of creating them in `__init__`, so tests can swap them for fakes. Then write tests that record what the code does now: a fake DB returning fixed rows, a temp cache dir, a fake mailer, and the exact output for every report and format. Do the rest of the split with those tests passing.

```python
# reports.py: a new report is one entry
@dataclass(frozen=True)
class Report:
    name: str
    sql: str                  # named params
    headers: tuple[str, ...]
    subject: str              # .format(**params)

SALES = Report("sales",
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region",
    ("region", "total"), "Sales {start} to {end}")
CHURN = Report("churn",
    "SELECT plan, COUNT(*) FROM cancellations "
    "WHERE date_trunc('month', day) = %(month)s GROUP BY plan",
    ("plan", "cancelled"), "Churn {month}")

# formats.py: pure functions, tested without a DB
FORMATS = {"csv": to_csv, "html": to_html}   # bodies moved from _format

def render(rows, headers, fmt):
    if fmt not in FORMATS:
        raise ValueError(fmt)
    return FORMATS[fmt](rows, headers)

# runner.py
class ReportRunner:
    def __init__(self, db, cache, mailer):  # FileCache/Mailer = your _cache/_send code
        self.db, self.cache, self.mailer = db, cache, mailer

    def run(self, report, params, fmt="csv", email_to=None):
        key = "-".join([report.name, *map(str, params.values()), fmt])  # same keys as today
        data = self.cache.get(key)
        if data is None:
            rows = self.db.execute(report.sql, params).fetchall()
            data = render(rows, report.headers, fmt)
            self.cache.put(key, data)
        if email_to:
            self.mailer.send(email_to, report.subject.format(**params), data)
        return data

# ReportService stays as a thin facade, so callers don't change:
#   def sales_report(self, start, end, fmt="csv", email_to=None):
#       return self.runner.run(SALES, {"start": start, "end": end}, fmt, email_to)
```

Create the connection, cache, mailer and runner in `main`. If many places call `ReportService(db_url, smtp_host, cache_dir)`, keep a factory function with that signature for now.

**Notes**
- **Skip the base class and plugin registry.** A report is data, and at two a month a module of them is enough.
- **Watch `run` for special cases.** When one report needs Python post-processing or its own cache rule, give it its own function rather than adding `if report.name == ...` to `run`. Once shared code starts picking a branch for each caller, put the code back into the callers and extract again.
- **Split email out later.** `run` both builds the data and sends it. Making callers send the email changes their code, so do it as a separate step.

**Bugs I found** (fix them separately, not as part of the refactor)
1. **The cache never expires.** A sales range that includes today, or the current churn month, keeps its first result forever. Cache only finished periods, or add a time limit.
2. **Path traversal.** `fmt` and `month` become part of a file path before `fmt` is checked. If they come from a request, `../` can read any file. Check them before building the key, or hash the key.
3. **No escaping.** The CSV doesn't quote commas or newlines (use `csv.writer`), and the HTML doesn't escape cell values (use `html.escape`).
4. **HTML emails arrive as plain text.** Use `set_content(body, subtype="html")` for html.
5. **The SMTP connection is opened in `__init__`.** The server closes idle connections, so a long-lived service will start failing to send. Open a connection per send with `with smtplib.SMTP(...)`.
6. **File handling.** `open(path).read()` leaks a file handle, and a reader can see a half-written cache file. Write to a temp file and then `os.replace`.

Sources: Refactoring (divergent change); Metz, "The Wrong Abstraction"; Feathers, *Working Effectively with Legacy Code*; Clean Code (dependency injection).