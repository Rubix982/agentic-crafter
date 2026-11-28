Here's a version that does the check and also keeps track of which alerts are already open, so the Function doesn't re-raise the same van every minute. The Function only has to run `EXEC dbo.CheckStoppedVans` and pass on the rows it returns.

### Alert table

```sql
CREATE TABLE dbo.VanStopAlert (
    AlertId           int IDENTITY PRIMARY KEY,
    VanId             int           NOT NULL REFERENCES dbo.Van (VanId),
    Latitude          decimal(9,6)  NOT NULL,
    Longitude         decimal(9,6)  NOT NULL,
    RaisedAtUtc       datetime2(0)  NOT NULL DEFAULT SYSUTCDATETIME(),
    AcknowledgedAtUtc datetime2(0)  NULL,
    AcknowledgedBy    nvarchar(100) NULL,
    ClearedAtUtc      datetime2(0)  NULL   -- set when the van moves off
);

-- at most one open alert per van
CREATE UNIQUE INDEX UX_VanStopAlert_Open
    ON dbo.VanStopAlert (VanId) WHERE ClearedAtUtc IS NULL;
```

### The procedure

```sql
CREATE OR ALTER PROCEDURE dbo.CheckStoppedVans
AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @now datetime2(0) = SYSUTCDATETIME();

    -- 1. Close open alerts for vans now more than 100 m from where they stopped
    UPDATE a
    SET    ClearedAtUtc = @now
    FROM   dbo.VanStopAlert AS a
    CROSS APPLY (
        SELECT TOP (1) Latitude, Longitude
        FROM   dbo.VanPosition
        WHERE  VanId = a.VanId
        ORDER BY RecordedAtUtc DESC
    ) AS p
    WHERE a.ClearedAtUtc IS NULL
      AND geography::Point(p.Latitude, p.Longitude, 4326)
            .STDistance(geography::Point(a.Latitude, a.Longitude, 4326)) > 100;

    -- 2. Raise alerts for vans whose every fix in the last 20 minutes
    --    is within 100 m of their latest fix
    WITH latest AS (
        SELECT v.VanId, p.Latitude, p.Longitude,
               geography::Point(p.Latitude, p.Longitude, 4326) AS Here
        FROM   dbo.Van AS v
        CROSS APPLY (
            SELECT TOP (1) RecordedAtUtc, Latitude, Longitude
            FROM   dbo.VanPosition
            WHERE  VanId = v.VanId
            ORDER BY RecordedAtUtc DESC
        ) AS p
        WHERE p.RecordedAtUtc >= DATEADD(minute, -2, @now)   -- still reporting
    ),
    stopped AS (
        SELECT l.VanId, l.Latitude, l.Longitude
        FROM   latest AS l
        CROSS APPLY (
            SELECT MIN(vp.RecordedAtUtc) AS FirstFix,
                   MAX(geography::Point(vp.Latitude, vp.Longitude, 4326)
                         .STDistance(l.Here)) AS MaxMetres
            FROM   dbo.VanPosition AS vp
            WHERE  vp.VanId = l.VanId
              AND  vp.RecordedAtUtc >= DATEADD(minute, -20, @now)
        ) AS w
        WHERE w.FirstFix <= DATEADD(minute, -18, @now)       -- data covers the window
          AND w.MaxMetres <= 100
    )
    INSERT dbo.VanStopAlert (VanId, Latitude, Longitude)
    OUTPUT inserted.AlertId, inserted.VanId, inserted.Latitude, inserted.Longitude
    SELECT s.VanId, s.Latitude, s.Longitude
    FROM   stopped AS s
    WHERE  NOT EXISTS (SELECT 1 FROM dbo.VanStopAlert AS a
                       WHERE a.VanId = s.VanId AND a.ClearedAtUtc IS NULL);
END
```

Both parts use the (VanId, RecordedAtUtc) primary key from before, so the work is about 2,000 seeks plus roughly 40 fixes per van, well under a second each minute.

### Why the two time conditions are there

They're the part that's easy to get wrong.

- **Latest fix within 2 minutes.** A van that has gone quiet isn't known to be stopped, only out of sight. Without this, every van in a dead zone would eventually alert as stopped.
- **Earliest fix in the window at least 18 minutes old.** This makes sure there's actually 20 minutes of evidence. Without it, a tablet switched on in the morning, or a van coming out of a dead zone, would be judged on two minutes of data. The 2-minute slack allows for a missed fix or two at the start of the window.

A gap in the middle of the window is tolerated: if the first and last fixes are 100 m apart or less and nothing in between is further, it counts as stopped.

### Things you'll probably hit early

- **Depots on the first morning.** Every van loading for more than 20 minutes will alert. If that turns out to be most of the noise, a `Depot` table with a radius is the cheapest first exclusion, and it doesn't change anything else here.
- **GPS jitter.** One bad fix 150 m off will stop a parked van from alerting for 20 minutes, or clear an open alert early. If you see that, add `AND (vp.AccuracyM IS NULL OR vp.AccuracyM <= 50)` to the window, and the same filter in the clearing step.
- **Late data.** A van that sat still inside a dead zone will alert a minute or two after it reconnects and uploads its backlog, not while it was out of coverage.
- **Overlapping runs.** Timer-triggered Functions don't normally overlap, but if two runs ever did, the filtered unique index makes the second insert fail rather than create a duplicate alert.

For the "gone quiet" case I'd keep a separate, lower-priority list rather than fold it into this alert:

```sql
SELECT VanId, Registration, RecordedAtUtc, Latitude, Longitude
FROM   dbo.VanLatest
WHERE  MinutesSinceFix >= 20;
```

That one will also list every van parked overnight with its tablet off, so it only becomes useful once you can restrict it to vans currently on a shift.
