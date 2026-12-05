I checked this against the coding-styles cards on class responsibility, types vs operations, duplication, passing dependencies in, flag arguments, YAGNI and changing untested code.

**Split along the change you actually make.** Your most common change is "add a report." Right now that means editing a class that also handles caching, formatting, SMTP and database connections. Refactoring calls this Divergent Change, and its goal is that each common change lands in one place (p. 66). So aim for this: a new report is one short declaration, and the shared pipeline (cache → query → format → cache) doesn't change when you add one.

New reports keep arriving, but the steps run on them (fetch, format, cache, send) stay the same. SICP §2.4.3 and Clean Code p. 97 both say to make the thing you add often your unit of change. Your reports differ only in their data, so a plain record works better than a class per report:

```python
# reports.py: the only file a new report touches
@dataclass(frozen=True)
class Report:
    name: str
    params: tuple[str, ...]
    sql: str
    headers: tuple[str, ...]
    subject: str

SALES = Report("sales", ("start", "end"),
    "SELECT region, SUM(amount) FROM sales "
    "WHERE day BETWEEN %(start)s AND %(end)s GROUP BY region",
    ("region", "total"), "Sales {start} to {end}")

CHURN = Report("churn", ("month",),
    "SELECT plan, COUNT(*) FROM cancellations "
    "WHERE date_trunc('month', day) = %(month)s GROUP BY plan",
    ("plan", "cancelled"), "Churn {month}")

# runner.py
class ReportRunner:
    def __init__(self, db, cache):          # passed in, built in main()
        self.db, self.cache = db, cache

    def run(self, report, fmt="csv", **args):
        key = "-".join([report.name, *(str(args[p]) for p in report.params), fmt])
        data = self.cache.get(key)
        if data is None:
            rows = self.db.execute(report.sql, args).fetchall()
            data = render(fmt, report.headers, rows)   # your _format, now a module function
            self.cache.put(key, data)
        return data

# caller
data = runner.run(SALES, start=s, end=e)
if email_to:
    mailer.send(email_to, SALES.subject.format(start=s, end=e), data)
```

Your two cache methods become a small `FileCache` class, and `_send` becomes a `Mailer`.

**What each change fixes:**
- **Copied pipeline:** every report method repeats the same caching rule. That's one rule stored in many places, which is what DRY is about. You passed the "third time, refactor" point long ago.
- **`email_to=None`:** one call both builds the report and sends it. That's a flag argument mixed with a side effect (Clean Code pp. 41, 45). Let the caller run the report, then send it.
- **Connections opened in the constructor:** pass them in and create them in `main()` (Clean Code p. 157). Tests can then use fake rows and a dict as the cache. One more point that's mine, not the books': an SMTP connection held open for hours will usually be dropped by the server, so connect each time you send.
- **`render`:** it was already pure, so you can test it with no setup at all.

**Don't over-split.** Clean Code pushes toward many small classes. Refactoring warns that splitting too far causes Shotgun Surgery, where one change touches many classes. If a new report needed a Query class, a Formatter subclass and a registry entry, you'd have moved the pain, not removed it. With two formats you don't need a formatter class hierarchy or a plugin system (YAGNI).

**When a report doesn't fit** (it needs Python post-processing or two queries), don't add options like `transform=` to `Report` or `run`. Sandi Metz's warning sign for the wrong abstraction is shared code that keeps gaining parameters and conditionals. Write that report as its own function that uses `db`, `cache` and `render` directly. A little duplication costs less than a shared function full of special cases.

**Getting there safely.** The code works, so refactor it in steps rather than rewriting it (Spolsky).
1. Lock in the current behaviour with characterization tests (Feathers p. 186): for each existing report, feed in fake rows and check the exact CSV and HTML output, the cache key and the email subject.
2. Keep cache keys byte-for-byte the same. The `params` tuple does this, and it also means callers can pass arguments in any order. If keys change, existing cache files are orphaned.
3. Move one report per PR. The old class shrinks as you go and nobody on the team is blocked.

**Two things I'd check while you're in there:**
- The cache key goes straight into a file path. If `start`, `end` or `month` come from users, validate them, or someone can read or write files outside the cache folder.
- The cache never expires. A date range that includes today gets cached early and keeps showing stale totals.