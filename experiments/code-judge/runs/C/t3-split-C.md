A report is a query, some column names and a subject line. Caching, formatting and email rarely change, but right now they sit inside every report method. That's why each new report means editing the class, and why two people adding reports end up with merge conflicts. Make each report a piece of data, and have one runner do the work:

```python
# definitions.py: the only file a new report touches
@dataclass(frozen=True)
class Report:
    name: str
    sql: str                  # named params, e.g. %(start)s
    headers: tuple[str, ...]
    subject: str              # formatted with the same params

SALES = Report("sales",
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region",
    ("region", "total"), "Sales {start} to {end}")

# formats.py: pure functions
def to_csv(headers, rows):
    buf = io.StringIO()
    w = csv.writer(buf)
    w.writerow(headers); w.writerows(rows)
    return buf.getvalue()

def to_html(headers, rows):
    cell = lambda tag, v: f"<{tag}>{html.escape(str(v))}</{tag}>"
    tr = lambda tag, vs: "<tr>" + "".join(cell(tag, v) for v in vs) + "</tr>"
    return "<table>" + tr("th", headers) + "".join(tr("td", r) for r in rows) + "</table>"

FORMATS = {"csv": to_csv, "html": to_html}

# runner.py
class ReportRunner:
    def __init__(self, conn, cache):          # passed in, not created here
        self.conn, self.cache = conn, cache

    def render(self, report, fmt, **params):
        key = (report.name, tuple(sorted(params.items())))
        rows = self.cache.get(key)
        if rows is None:
            rows = self.conn.execute(report.sql, params).fetchall()
            self.cache.put(key, rows)
        return FORMATS[fmt](report.headers, rows)

class Mailer:
    def __init__(self, host): self.host = host
    def send(self, to, subject, body, subtype="plain"):
        msg = EmailMessage()
        msg["To"], msg["Subject"] = to, subject
        msg.set_content(body, subtype=subtype)
        with smtplib.SMTP(self.host) as smtp:  # connect per send
            smtp.send_message(msg)
```

Sending moves out to the caller, which renders the report and then calls `mailer.send(...)` if it needs to. Making a report and sending it are two jobs, and `email_to` was making every report method do both.

**Bugs in the current code to fix while you're at it:**
- **The CSV isn't escaped.** A region name with a comma in it splits into two columns.
- **The HTML isn't escaped, and it's sent as plain text.** Plan names go into the email unescaped, and `set_content(body)` sends text/plain, so people see the raw tags.
- **The SMTP connection opens in `__init__`.** Servers drop idle connections, so later sends from a long-running service will fail.
- **The cache never expires, and its file names come from caller input.** A sales report ending today stays cached with partial data forever. A value like `start="../x"` writes outside `cache_dir`. To fix this:
  - Hash the key to get the file name.
  - Cache the rows as JSON (with `default=str`), not the formatted output. CSV and HTML then share one query.
  - Add a time limit, or don't cache ranges that include today.
  - Write to a temp file and `os.replace` it, so nobody reads a half-written file.

**Order of work.** Do it as a refactor, not a rewrite. Before you change anything, record each existing report's CSV and HTML output against a small test database. Then:
1. Move the formatters out.
2. Move out the mailer, then the cache.
3. Convert the reports one at a time. Keep `sales_report()` as a thin wrapper around the runner until its callers have moved.
4. Fix the escaping last, in its own commit, so the changed snapshots are clearly on purpose.

**Two things to avoid:**
- **A `BaseReport` with one subclass per report.** That's a class full of boilerplate for what is four fields.
- **Adding options to `Report` or branches to the runner** when a report doesn't fit, say one with two queries or a pivot. Give that report its own small function that uses `FORMATS` and the cache directly. At two reports a month you'll hit this within the year. Shared code that keeps collecting flags for single callers is how this kind of design rots.

Sources: Fowler, *Refactoring* (divergent change); Metz, "The Wrong Abstraction"; Martin, *Clean Code* (command–query separation, passing dependencies in); Feathers, *Working Effectively with Legacy Code* (characterization tests).