I'd split it so that each new report is a small new file, and the shared code for caching, formatting and email stops changing.

**What's wrong now.** This class changes every time someone adds a report, about twice a month. The cache, formatting and email code almost never changes. *Refactoring* (p. 66) calls this "Divergent Change": one class changed for different reasons. *Clean Architecture* adds that frequent merge conflicts in one file are a second symptom, and five people editing the same class will hit those. Also, `sales_report` and `churn_report` are the same steps copied: read the cache, query, format, write the cache, send. That copy is the same knowledge written twice, so extract it. The only things that differ between reports are data: a name, the SQL, the column headers and a title.

```python
# reports/base.py
@dataclass(frozen=True)
class Report:
    name: str
    params: tuple[str, ...]   # fixes the order of parts in the cache key
    title: str                # "Sales {start} to {end}"
    sql: str                  # named parameters: %(start)s
    headers: tuple[str, ...]

# reports/sales.py  (one file per report)
SALES = Report("sales", ("start", "end"), "Sales {start} to {end}",
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region",
    ("region", "total"))

# reports/runner.py
class ReportRunner:
    def __init__(self, db, cache):
        self.db, self.cache = db, cache

    def render(self, report, fmt="csv", **params):
        key = "-".join([report.name, *(str(params[p]) for p in report.params), fmt])
        data = self.cache.get(key)
        if data is None:
            rows = self.db.execute(report.sql, params).fetchall()
            data = format_table(rows, report.headers, fmt)  # your _format, now a plain function
            self.cache.put(key, data)
        return data

# main.py: the one place that opens connections
runner = ReportRunner(psycopg.connect(db_url), FileCache(cache_dir))
data = runner.render(SALES, start=s, end=e)
if email_to:
    Mailer(smtp_host).send(email_to, SALES.title.format(start=s, end=e), data)
```

**Why these choices:**

- **Take email out of the report call.** Right now `email_to=None` makes one call both return a report and send mail. *Clean Code* (p. 45) says a function should either do something or answer something, not both. Once they're separate, you can test `render` without an SMTP server.
- **Pass the database and cache in** instead of creating them in the constructor (*Clean Code* p. 157). One practical point: a long-lived `smtplib.SMTP` connection gets dropped by the mail server when idle, so have `Mailer` connect each time it sends.
- **Keep the `if fmt == ...` check.** There are two formats and they rarely change. Fowler (*Refactoring* p. 68) says polymorphism is overkill for a few stable cases. You add reports often and formats almost never, so make reports the cheap thing to add.
- **One file per report**, so five people don't edit the same file. Add a `REPORTS = {"sales": SALES, ...}` lookup only if callers choose reports by name.
- **Don't build a framework.** No base-class hierarchy, no plugin discovery, no hooks for features you don't have yet (Fowler, "Yagni"). Watch `Report` over time: if it starts growing per-report flags like `skip_cache` or `pivot=True`, Sandi Metz's warning applies. Extra parameters and conditions in shared code mean the abstraction is wrong. When a report needs Python logic, give that report a `fetch(db, **params)` function instead of a SQL string.

**Order of work** (I'm assuming the class has no tests):

1. **Pin the current behaviour first.** Michael Feathers calls these "characterization tests": run every report against a fixture database and record its CSV and HTML output exactly as it is now.
2. Pull out `format_table`, `FileCache` and `Mailer`, and pass the dependencies in.
3. Move reports over one at a time. Keep `ReportService.sales_report` as a thin wrapper around the runner and mailer, so callers can switch gradually.
4. Delete the wrappers.

Keep the cache keys exactly as they are now. The `params` order above reproduces `sales-{start}-{end}-{fmt}`. Otherwise old cache files are left on disk, unused, and every report starts with an empty cache.

**Where the books disagree:** *Clean Code* would push for many small classes. *Clean Architecture* says to split by who asks for changes. If finance owns sales and product owns churn, one file per report already gives you that split. Sharing `format_table` is fine until one team wants its CSV done differently. That's when to stop sharing it.

**Two things I noticed that aren't about splitting the class:** the cache never expires, so a date range that ends today is cached with partial data and served that way forever. And `_read_cache` never closes the file it opens.