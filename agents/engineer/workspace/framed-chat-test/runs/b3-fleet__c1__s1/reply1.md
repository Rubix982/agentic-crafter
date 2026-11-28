That plan fits your team and your scale. 2,000 vans every 30 seconds is about 67 inserts a second, roughly 5.8 million rows a day. Azure SQL handles that comfortably, and the latest-position query stays cheap no matter how big the table gets, as long as the key is right.

Because of the rural coverage, one thing should be decided before the table: **store the time the tablet took the fix, not the time the server received it.** In a dead zone the tablet should queue positions and send them as one batch when it reconnects. That means rows arrive late and sometimes twice (a retry after a timeout), so the key is (VanId, RecordedAtUtc) and the insert skips rows that already exist.

### Tables

```sql
CREATE TABLE dbo.Van (
    VanId         int          NOT NULL PRIMARY KEY,
    Registration  nvarchar(20) NOT NULL
);

CREATE TABLE dbo.VanPosition (
    VanId          int          NOT NULL REFERENCES dbo.Van (VanId),
    RecordedAtUtc  datetime2(0) NOT NULL,  -- when the tablet took the fix
    ReceivedAtUtc  datetime2(0) NOT NULL DEFAULT SYSUTCDATETIME(),
    Latitude       decimal(9,6) NOT NULL,
    Longitude      decimal(9,6) NOT NULL,
    SpeedKmh       smallint     NULL,
    AccuracyM      smallint     NULL,     -- GPS accuracy reported by the tablet
    CONSTRAINT PK_VanPosition PRIMARY KEY CLUSTERED (VanId, RecordedAtUtc)
);
```

The API should accept an array of points per POST and insert them with `WHERE NOT EXISTS` on (VanId, RecordedAtUtc), so a retried batch does nothing harmful. Clustering on (VanId, RecordedAtUtc) puts each van's newest row at the end of its own range, which is what makes the next query fast, and it also suits the per-van reports later.

### Latest position per van

```sql
CREATE OR ALTER VIEW dbo.VanLatest AS
SELECT v.VanId, v.Registration,
       p.RecordedAtUtc, p.Latitude, p.Longitude, p.SpeedKmh,
       DATEDIFF(minute, p.RecordedAtUtc, SYSUTCDATETIME()) AS MinutesSinceFix
FROM dbo.Van AS v
CROSS APPLY (
    SELECT TOP (1) vp.RecordedAtUtc, vp.Latitude, vp.Longitude, vp.SpeedKmh
    FROM dbo.VanPosition AS vp
    WHERE vp.VanId = v.VanId
    ORDER BY vp.RecordedAtUtc DESC
) AS p;
```

This is 2,000 single-row index seeks, a few milliseconds, and it stays that way when the table has a billion rows. I'd avoid the more common `ROW_NUMBER() OVER (PARTITION BY VanId ...) = 1` version: SQL Server usually reads the whole index to compute it, so it gets slower every day.

Azure SQL Database has read-committed snapshot on by default, so the map polling won't block the inserts. Show `MinutesSinceFix` on the map, so a van in a dead zone looks "no signal" rather than parked.

### The stop alert

Two things need pinning down with the dispatchers before this is built:

- **What counts as unexpected.** Without a list of expected places (depots, rest areas, the day's delivery addresses with a radius), every long delivery triggers an alert.
- **Stopped versus silent.** If no fix has arrived for 20 minutes, you don't know the van is stopped, only that you can't see it. That should be a separate, lower-priority alert. With buffering, a van that stopped inside a dead zone will only show up after it reconnects, so the business should know the alert can't cover those stretches live.

The check itself can stay in SQL: every minute, for each van with a recent fix, test whether all its fixes in the last 20 minutes lie within about 100 m of the latest one (`geography::Point(...).STDistance(...)` is built in) and outside any expected place. Azure SQL Database has no SQL Agent, so run the stored procedure from an Azure Function timer or Elastic Jobs. Write alerts to a table so a dispatcher acknowledges each one once instead of seeing it fire every minute.

### Payroll

This is the part I'd be most careful with, because people get paid from it.

- Positions are per van, payroll is per driver, so you need a `DriverShift (DriverId, VanId, StartUtc, EndUtc)` table, ideally from a driver login on the tablet.
- Mileage summed from GPS points between 30-second fixes runs a little short on winding roads, picks up jitter while parked, and loses distance wherever buffering failed. It's fine for operations. For payroll, check whether drivers can record odometer readings at the start and end of each shift. That figure is easier to defend when a driver disputes it, and GPS becomes the cross-check.
- "Hours on the road" needs a definition from payroll: logged-in time, or time actually moving? They give different numbers.
- Compute a daily summary per driver into its own table and build the monthly report from that. Once a month has gone to payroll, lock it, so late-arriving buffered points can't silently change a number that was already paid.

### Size

At about 175 million rows a month, decide on retention early, for example 13 months of raw positions and the summaries kept indefinitely. Location history tied to named drivers is personal data, so HR or legal should sign off on that period. If deleting old months gets slow later, monthly partitioning fixes it without changing any of the queries above.

Two questions back: do the tablets know which deliveries are scheduled (so we can define expected stops), and is there any odometer reading available?
