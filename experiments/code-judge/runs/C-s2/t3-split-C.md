The class changes for three different reasons, but only one of them happens often. A new report arrives twice a month. Formatting, caching and email almost never change, yet all of them sit in the same 400-line file that five people keep editing. Split it so that adding a report means adding a small definition, and the shared code that runs every report never needs editing:

```python
# reports/definitions.py: the only file a new report touches
@dataclass(frozen=True)
class Report:
    name: str
    sql: str
    headers: tuple[str, ...]
    title: str

SALES = Report("sales",
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region",
    ("region", "total"), "Sales {start} to {end}")
CHURN = Report("churn",
    "SELECT plan, COUNT(*) FROM cancellations "
    "WHERE date_trunc('month', day) = %(month)s GROUP BY plan",
    ("plan", "cancelled"), "Churn {month}")

# reports/formats.py: pure, testable without a database
def to_csv(headers, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(headers)
    w.writerows(rows)
    return buf.getvalue()

def to_html(headers, rows):
    th = "".join(f"<th>{escape(h)}</th>" for h in headers)
    trs = "".join("<tr>" + "".join(f"<td>{escape(str(c))}</td>" for c in r) + "</tr>"
                  for r in rows)
    return f"<table><tr>{th}</tr>{trs}</table>"

FORMATS = {"csv": to_csv, "html": to_html}

# reports/runner.py
class ReportRunner:
    def __init__(self, db, cache):
        self.db, self.cache = db, cache

    def run(self, report, fmt="csv", **params):
        render = FORMATS[fmt]
        key = hashlib.sha256(  # safe filename whatever the params contain
            repr((report.name, fmt, sorted(params.items()))).encode()).hexdigest()
        data = self.cache.get(key)
        if data is None:
            rows = self.db.execute(report.sql, params).fetchall()
            data = render(report.headers, rows)
            self.cache.put(key, data)
        return data

class SmtpMailer:
    def __init__(self, host):
        self.host = host

    def send(self, to, subject, body):
        msg = EmailMessage()
        msg["To"], msg["Subject"] = to, subject
        msg.set_content(body)
        with smtplib.SMTP(self.host) as smtp:  # one connection per send
            smtp.send_message(msg)

# caller / main: the one place things get built
runner = ReportRunner(psycopg.connect(db_url), FileCache(cache_dir))
data = runner.run(SALES, "html", start=s, end=e)
if email_to:
    mailer.send(email_to, SALES.title.format(start=s, end=e), data)
```

`FileCache` is your two cache helpers moved into their own class. Use `with open(...)` when reading, and write to a temp file then `os.replace` it, so a reader never sees half a file.

**Why this shape**
- **Reports are data, not methods.** You often add new reports, but the steps (query, format, cache) stay the same. So a list of report definitions works better than one method per report. Each new report is a few lines, and merge conflicts in the shared code mostly go away.
- **Making a report and sending it are now separate.** With `email_to`, one call both returned the data and sent mail. Now the caller decides whether to send.
- **Connections are created outside and passed in.** Your `__init__` opens an SMTP session and keeps it. Servers drop idle sessions, so a long-running process fails on its first email after a quiet spell. Passing the database and cache in also lets you test the runner with fakes.

**Bugs to fix along the way**
- CSV values aren't quoted, so a region called "Asia, Pacific" shifts every column after it.
- HTML values aren't escaped.
- The cache never expires. A sales report whose range includes today stays frozen at whatever it showed on the first run. Add an expiry time, or skip the cache when the range includes today.
- File paths are built from raw parameters, so a value containing `/` ends up in the path. The hashed key above fixes this.

**One rule to keep it healthy:** when a report needs something the runner doesn't do (two queries, post-processing), give that `Report` its own fetch function. Don't add an option to `run`. A shared runner that collects per-report flags and branches ends up worse than the copy-paste you started with.

**How to migrate:** first record what the current code actually outputs. For each report, save the CSV and HTML output from a fixed test database as snapshot tests. Then move reports over one at a time and keep the snapshots passing. Make the quoting and escaping fixes as separate commits afterwards, because they deliberately change the output.

Sources: Fowler, *Refactoring* (Divergent Change); Martin, *Clean Architecture* (SRP as one actor); SICP §2.4.3; Martin, *Clean Code* pp. 45, 97, 155; Metz, "The Wrong Abstraction"; Feathers, *Working Effectively with Legacy Code* (characterization tests).