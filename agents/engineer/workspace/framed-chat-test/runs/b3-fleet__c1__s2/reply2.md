I'd put this in a stored procedure, so the logic stays in SQL where your team can read it, and the Function just runs `EXEC dbo.CheckStoppedVans` and sends a notification for each row it returns.

It also has to remember which vans already have an alert, or a van parked for an hour alerts 40 times. A small alert table handles that:

```sql
CREATE TABLE dbo.VanStopAlert (
    AlertId      int IDENTITY PRIMARY KEY,
    VanId        int          NOT NULL,
    Latitude     decimal(9,6) NOT NULL,
    Longitude    decimal(9,6) NOT NULL,
    StoppedSince datetime2(0) NOT NULL,
    RaisedAt     datetime2(0) NOT NULL DEFAULT SYSUTCDATETIME(),
    ClearedAt    datetime2(0) NULL
);

-- At most one open alert per van, even if two runs overlap
CREATE UNIQUE INDEX UX_VanStopAlert_Open
    ON dbo.VanStopAlert (VanId) WHERE ClearedAt IS NULL;
```

The procedure:

```sql
CREATE OR ALTER PROCEDURE dbo.CheckStoppedVans
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @Now         datetime2(0) = SYSUTCDATETIME();
    DECLARE @WindowStart datetime2(0) = DATEADD(MINUTE, -20, @Now);

    -- 1. Clear open alerts for vans that have moved on
    UPDATE a
    SET ClearedAt = @Now
    FROM dbo.VanStopAlert AS a
    CROSS APPLY (SELECT TOP (1) Latitude, Longitude
                 FROM dbo.VanPosition AS p
                 WHERE p.VanId = a.VanId
                 ORDER BY p.RecordedAt DESC) AS l
    WHERE a.ClearedAt IS NULL
      AND geography::Point(a.Latitude, a.Longitude, 4326).STDistance(geography::Point(l.Latitude, l.Longitude, 4326)) > 150;

    -- 2. Raise alerts for vans stopped 20+ minutes
    WITH Latest AS (
        SELECT v.VanId, l.Latitude, l.Longitude
        FROM dbo.Van AS v
        CROSS APPLY (SELECT TOP (1) RecordedAt, Latitude, Longitude
                     FROM dbo.VanPosition AS p
                     WHERE p.VanId = v.VanId
                     ORDER BY p.RecordedAt DESC) AS l
        WHERE l.RecordedAt >= DATEADD(MINUTE, -3, @Now)   -- still reporting
    ),
    Recent AS (
        SELECT l.VanId, l.Latitude, l.Longitude, p.RecordedAt,
               geography::Point(p.Latitude, p.Longitude, 4326).STDistance(geography::Point(l.Latitude, l.Longitude, 4326)) AS DistM
        FROM Latest AS l
        JOIN dbo.VanPosition AS p
          ON p.VanId = l.VanId AND p.RecordedAt >= @WindowStart
        WHERE p.AccuracyM IS NULL OR p.AccuracyM <= 50
    ),
    Stopped AS (
        SELECT VanId, Latitude, Longitude, MIN(RecordedAt) AS FirstFixAt
        FROM Recent
        GROUP BY VanId, Latitude, Longitude
        HAVING MAX(DistM) <= 100
           AND MIN(RecordedAt) <= DATEADD(MINUTE, -19, @Now)
           AND COUNT(*) >= 30
    )
    INSERT dbo.VanStopAlert (VanId, Latitude, Longitude, StoppedSince)
    OUTPUT inserted.AlertId, inserted.VanId, inserted.Latitude,
           inserted.Longitude, inserted.StoppedSince
    SELECT s.VanId, s.Latitude, s.Longitude, s.FirstFixAt
    FROM Stopped AS s
    WHERE NOT EXISTS (SELECT 1 FROM dbo.VanStopAlert AS a
                      WHERE a.VanId = s.VanId AND a.ClearedAt IS NULL);
END
```

The `OUTPUT` clause returns only the alerts raised on this run, so the Function sends exactly those.

The thresholds are where it will need tuning, so here is what each one does:

- **"Hasn't moved" means every fix in the last 20 minutes is within 100 m of where the van is now.** Measuring from the current position is simpler than comparing every pair of points, and close enough at this scale.
- **The van must have reported in the last 3 minutes.** Otherwise it's out of coverage, not stopped. I'd show those vans on the map as "no signal" (latest `RecordedAt` older than 3 minutes) rather than alert on them, at least at first.
- **The data must cover the whole window.** A van that came back into coverage two minutes ago may have only a few fixes so far. Requiring one from at least 19 minutes ago, and 30 of the ~40 expected, stops it alerting on two points.
- **Fixes with poor accuracy are ignored.** One bad GPS jump of 200 m would otherwise make a parked van look like it moved, and the alert would never fire.
- **Clearing uses 150 m, not 100,** so a van near the edge doesn't flip between alerting and clearing as GPS drifts.

Two things to check before trusting it:

1. **Do the tablets keep sending with the ignition off?** If they sleep when parked, a stopped van turns into "no signal" after 3 minutes and never alerts. Worth testing on one van early.
2. **RecordedAt should be the GPS fix time, not the tablet's system clock.** The query compares it with the server clock, so a tablet a few minutes out shifts the window. Most location APIs give you the fix time directly.

Each run should read about 80,000 rows (2,000 vans × 40 fixes), well under a second, but check the execution plan shows seeks on `PK_VanPosition` rather than a scan.

Starting with every stop as an alert works well here. After a few weeks, grouping `VanStopAlert` by location will show the depots, regular customers and lunch spots, which gives you a first list of expected stops built from data rather than guessed.
