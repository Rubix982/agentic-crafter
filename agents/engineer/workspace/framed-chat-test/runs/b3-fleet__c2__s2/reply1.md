Your plan fits the size of this. 2,000 vans every 30 seconds is about 67 inserts a second, which one Azure SQL database handles comfortably, and the map query only ever needs 2,000 rows. Plain SQL is a good call.

**The table**

```sql
CREATE TABLE dbo.VanPosition (
    VanId          int          NOT NULL,
    RecordedAtUtc  datetime2(0) NOT NULL,  -- GPS fix time from the tablet
    ReceivedAtUtc  datetime2(0) NOT NULL
        CONSTRAINT DF_VanPosition_Received DEFAULT SYSUTCDATETIME(),
    Latitude       decimal(9,6) NOT NULL,
    Longitude      decimal(9,6) NOT NULL,
    SpeedKmh       smallint     NULL,
    DriverId       int          NULL,      -- whoever is logged in on the tablet
    CONSTRAINT PK_VanPosition
        PRIMARY KEY CLUSTERED (VanId, RecordedAtUtc)
        WITH (IGNORE_DUP_KEY = ON)
);
```

Two choices in there are deliberate.

The key is the van plus the time the position was *recorded*, not the time it arrived. Your rural routes are the reason. If the tablets hold positions while out of coverage and send them later, those positions arrive late and out of order, and sorting by arrival time would put an old position on the map. Use the GPS fix time rather than the tablet's own clock, which can drift.

`IGNORE_DUP_KEY = ON` makes resending safe. A tablet that never got a response from the API can send the same batch again, and rows that already exist are skipped instead of duplicated or failing the whole batch. Duplicates would otherwise inflate payroll mileage.

**Latest position per van**

```sql
SELECT v.VanId, p.RecordedAtUtc, p.Latitude, p.Longitude, p.SpeedKmh
FROM dbo.Van AS v
CROSS APPLY (
    SELECT TOP (1) RecordedAtUtc, Latitude, Longitude, SpeedKmh
    FROM dbo.VanPosition AS p
    WHERE p.VanId = v.VanId
    ORDER BY p.RecordedAtUtc DESC
) AS p;
```

This does 2,000 small seeks on the primary key, one per van, so it stays in the milliseconds however big the table gets. The common alternative, `ROW_NUMBER() OVER (PARTITION BY VanId ORDER BY ...)` with `WHERE rn = 1`, reads the whole table and gets slower every day. (This assumes you have a `dbo.Van` table; any list of van ids works.)

Send `RecordedAtUtc` to the map so it can grey out vans whose last position is old. That is the honest way to show a van sitting in a dead zone.

If the map ends up open on many screens polling every few seconds, the next step would be a small `VanCurrent` table with one row per van, updated by the API on each insert. You don't need it yet.

**Three things in your message that affect this table now**

1. **Do the tablets buffer positions when offline?** If they drop them when there's no signal, rural mileage will be missing from payroll, and nobody can tell a quiet van from a lost one. If you control the tablet app, have it queue positions and send them as a batch when signal returns (the API should accept an array). I'd confirm this before anything else.

2. **The stop alert needs a definition of "stopped" and of "unexpected".** A van in a dead zone stops reporting, which looks the same as a stopped van. I'd make "no position for 20 minutes" a separate alert from "positions arriving, but not moving for 20 minutes". And "unexpected" needs a list of places where a stop is fine: depots, customer addresses, maybe break spots. Where does that list live today?

3. **This table grows fast.** At around 10 driving hours a day it's about 2.4 million rows a day, roughly 70 million a month. SQL Server copes with that, but decide now how long you keep raw positions and add a cleanup job. That decision is tied to payroll, since you may need the raw points to back up a disputed mileage figure, and to privacy, since it is a location history of named drivers.

One smaller point on payroll: hours and mileage per *driver* depend on knowing who was driving. I've assumed the driver logs in on the tablet and it sends `DriverId`. If vans are shared without a login, you'll need a table recording which driver had which van when.

I can write the stop-alert query or the month-end mileage query next. Both depend a bit on your answers to 1 and 2.
