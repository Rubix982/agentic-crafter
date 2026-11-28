At 2,000 vans posting every 30 seconds you're at about 67 inserts a second, with a handful of dispatchers polling. One Azure SQL database behind one App Service handles that comfortably, so plain SQL is a good fit. The one thing I'd add to your plan comes from the rural routes, and it shapes the table.

**Dead zones.** In poor coverage the tablet can't POST. If it drops those fixes, the van disappears from the map for a while, which is fine. But payroll also loses the miles and hours it drove there. So the tablet should queue fixes and upload them once it's back in coverage. That means:

- each row stores when the fix was taken, not when it arrived;
- rows arrive late and out of order, so "latest" means latest fix time;
- uploads get retried after timeouts, so the same fix can arrive twice and mustn't count twice.

Does your team build the tablet app, so it can buffer like this?

**Tables**

```sql
CREATE TABLE dbo.Van (
    VanId        int          NOT NULL CONSTRAINT PK_Van PRIMARY KEY,
    Registration nvarchar(20) NOT NULL CONSTRAINT UQ_Van_Registration UNIQUE,
    IsActive     bit          NOT NULL CONSTRAINT DF_Van_IsActive DEFAULT 1
);

CREATE TABLE dbo.VanPosition (
    VanId         int          NOT NULL CONSTRAINT FK_VanPosition_Van REFERENCES dbo.Van (VanId),
    RecordedAtUtc datetime2(0) NOT NULL,  -- when the GPS fix was taken
    ReceivedAtUtc datetime2(0) NOT NULL CONSTRAINT DF_VanPosition_Received DEFAULT SYSUTCDATETIME(),
    Latitude      decimal(9,6) NOT NULL,
    Longitude     decimal(9,6) NOT NULL,
    SpeedKmh      smallint     NULL,
    CONSTRAINT PK_VanPosition PRIMARY KEY CLUSTERED (VanId, RecordedAtUtc)
        WITH (IGNORE_DUP_KEY = ON)
);
```

The primary key stores each van's fixes together in time order, which makes the latest-position query and the per-driver reports cheap. With `IGNORE_DUP_KEY = ON`, a re-sent fix is skipped with a warning instead of failing the upload, so the tablet can retry safely. Take `RecordedAtUtc` from the GPS fix rather than the tablet's own clock, which can drift.

**Latest position per van**

```sql
SELECT v.VanId, v.Registration,
       p.RecordedAtUtc, p.Latitude, p.Longitude, p.SpeedKmh,
       DATEDIFF(SECOND, p.RecordedAtUtc, SYSUTCDATETIME()) AS SecondsSinceFix
FROM dbo.Van AS v
OUTER APPLY (
    SELECT TOP (1) vp.RecordedAtUtc, vp.Latitude, vp.Longitude, vp.SpeedKmh
    FROM dbo.VanPosition AS vp
    WHERE vp.VanId = v.VanId
    ORDER BY vp.RecordedAtUtc DESC
) AS p
WHERE v.IsActive = 1;
```

That's one index seek per van, reading one row each, so it should stay in the tens of milliseconds however large the history gets. Avoid the common `ROW_NUMBER() OVER (PARTITION BY VanId ...)` version: it usually reads the whole table, and you'll be adding millions of rows a day. If this ever does get slow, the next step is a small table with one row per van, updated on each insert. I wouldn't start there.

`SecondsSinceFix` lets the map grey out vans that have gone quiet, which matters for the alert.

**The 20-minute alert.** A van in a dead zone sends nothing, so a rule like "no new position for 20 minutes" would fire for every van crossing the hills. I'd treat these as two conditions: *stopped* means fixes keep arriving but all within, say, 50 metres for 20 minutes; *silent* means no fixes at all. Show silent vans on the map, but don't raise the stopped alert for them. Also, what makes a stop expected: depots, scheduled drops, breaks? Where would the alert get that from?

**Volume.** About 5.8 million rows a day, roughly 175 million a month, somewhere around 10 GB a month. Azure SQL copes with that, but nothing removes it yet. Payroll needs monthly totals, not every point, so one option is to keep raw fixes for a few months and per-driver daily summaries for as long as payroll requires. This is also a record of where named people were, so check how long you're allowed to keep it.

**Payroll.** Two things to settle before writing the reports:

1. How is a driver tied to a van? If drivers swap vans, you need a shift record, for example the driver logging in on the tablet.
2. What do "mileage" and "hours on the road" mean to payroll? GPS distance or the odometer? First-to-last movement, engine time, or logged-in shift? Each gives a different number. And because fixes upload late, the month-end run should wait until every van has synced past the end of the month.
