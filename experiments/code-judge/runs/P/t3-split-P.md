**Design decisions and trade-offs**

1. **How a report is defined.** Options: one method per report (what you have now), a declarative spec (SQL, headers, subject), or a subclass per report. Methods are flexible, but each one repeats the cache → query → format → email steps. A spec removes that repetition but gets awkward when a report needs Python logic. Subclasses handle that case but add boilerplate for what is usually one query.
2. **Who owns connections.** Opening them in `__init__` is convenient. But you can't test without a real DB and SMTP server, and an idle SMTP connection times out. Passing them in costs a few lines of setup.
3. **What gets cached.** Caching formatted output is simple, but CSV and HTML each run the query separately. Caching rows means one query per parameter set, but the rows have to be serialized. Either way there's no expiry today, so a date range that includes today stays stale forever. Also, cache keys built from raw input allow path traversal.
4. **Choosing the format.** You can use if/elif or a dict of functions. With two formats either works. A dict lets you test each formatter on its own.
5. **Email tied to report generation.** The `email_to` argument puts delivery into every report's signature. Separating it costs callers one extra line, but adding Slack or S3 later won't touch any report.

**Recommendation**

With five people and about 24 new reports a year, aim for this: adding a report shouldn't touch shared code, so there are fewer merge conflicts. Don't build plugin registries or abstract base classes.

```python
# reports/definitions.py: the only file a new report touches
@dataclass(frozen=True)
class Report:
    name: str
    sql: str
    headers: tuple[str, ...]
    subject: str

SALES = Report("sales",
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region",
    ("region", "total"), "Sales {start} to {end}")

CHURN = Report("churn",
    "SELECT plan, COUNT(*) FROM cancellations "
    "WHERE date_trunc('month', day) = %(month)s GROUP BY plan",
    ("plan", "cancelled"), "Churn {month}")

# reports/formatters.py
def to_csv(rows, headers):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(headers)
    w.writerows(rows)
    return buf.getvalue()

def to_html(rows, headers):
    th = "".join(f"<th>{escape(h)}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{escape(str(c))}</td>" for c in r)
                  + "</tr>" for r in rows)
    return f"<table><tr>{th}</tr>{trs}</table>"

FORMATTERS = {"csv": to_csv, "html": to_html}

# reports/runner.py
class ReportRunner:
    def __init__(self, conn, cache):  # cache: get/set with a TTL
        self.conn, self.cache = conn, cache

    def run(self, report, params, fmt="csv"):
        format_fn = FORMATTERS[fmt]
        raw = json.dumps([report.name, params, fmt], sort_keys=True, default=str)
        key = hashlib.sha256(raw.encode()).hexdigest()
        data = self.cache.get(key)
        if data is None:
            rows = self.conn.execute(report.sql, params).fetchall()
            data = format_fn(rows, report.headers)
            self.cache.set(key, data)
        return data

# reports/delivery.py
class Mailer:
    def __init__(self, host):
        self.host = host

    def send(self, to, subject, body, subtype="plain"):
        msg = EmailMessage()
        msg["To"], msg["Subject"] = to, subject
        msg.set_content(body, subtype=subtype)
        with smtplib.SMTP(self.host) as s:  # new connection per send, so no idle timeout
            s.send_message(msg)
```

Usage:

```python
params = {"start": s, "end": e}
data = runner.run(SALES, params, fmt="html")
mailer.send(to, SALES.subject.format(**params), data, subtype="html")
```

**What this gets you**
- **Adding a report** means adding one `Report(...)` entry and nothing else.
- **Tests:** the formatters are plain functions, and you can test the runner with a fake connection and a dict as the cache.
- **When a report needs Python post-processing,** add an optional `transform: Callable | None = None` field to `Report`. Don't add subclasses until several reports need it.

**Bugs to fix along the way**
- The current HTML isn't escaped, which is an injection risk.
- A comma in a region name breaks the CSV. The `csv` module fixes that.
- HTML reports are emailed as `text/plain`.
- The cache never expires.

**Migrating gradually**
1. Keep `ReportService` as a thin wrapper that calls the runner and mailer, so existing callers keep working.
2. Move one report per PR.
3. Delete the wrapper once nothing calls it.