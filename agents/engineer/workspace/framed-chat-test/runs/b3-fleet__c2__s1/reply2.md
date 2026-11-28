Here's a version that also stops the Function from raising the same alert every minute while a van stays parked. Without that, a van stopped for an hour would alert 40 times.

First, a small table to remember open alerts:

```sql
CREATE TABLE dbo.StopAlert (
    StopAlertId  int IDENTITY    CONSTRAINT PK_StopAlert PRIMARY KEY,
    VanId        int          NOT NULL CONSTRAINT FK_StopAlert_Van REFERENCES dbo.Van (VanId),
    Latitude     decimal(9,6) NOT NULL,
    Longitude    decimal(9,6) NOT NULL,
    RaisedAtUtc  datetime2(0) NOT NULL CONSTRAINT DF_StopAlert_Raised DEFAULT SYSUTCDATETIME(),
    ClearedAtUtc datetime2(0) NULL
);

-- at most one open alert per van
CREATE UNIQUE INDEX UX_StopAlert_Open ON dbo.StopAlert (VanId) WHERE ClearedAtUtc IS NULL;
```

Then each minute the Function runs this batch:

```sql
DECLARE @Now         datetime2(0) = SYSUTCDATETIME();
DECLARE @WindowStart datetime2(0) = DATEADD(MINUTE, -20, @Now);

-- 1. Clear alerts for vans that have moved more than 100 m from where they stopped
UPDATE a
SET    ClearedAtUtc = @Now
FROM   dbo.StopAlert AS a
CROSS APPLY (
    SELECT TOP (1) vp.Latitude, vp.Longitude
    FROM dbo.VanPosition AS vp
    WHERE vp.VanId = a.VanId
    ORDER BY vp.RecordedAtUtc DESC
) AS p
WHERE a.ClearedAtUtc IS NULL
  AND geography::Point(p.Latitude, p.Longitude, 4326)
        .STDistance(geography::Point(a.Latitude, a.Longitude, 4326)) > 100;

-- 2. Raise alerts for vans that have stayed within 100 m for 20 minutes
WITH Latest AS (
    SELECT v.VanId, p.Latitude, p.Longitude
    FROM dbo.Van AS v
    CROSS APPLY (
        SELECT TOP (1) vp.RecordedAtUtc, vp.Latitude, vp.Longitude
        FROM dbo.VanPosition AS vp
        WHERE vp.VanId = v.VanId
        ORDER BY vp.RecordedAtUtc DESC
    ) AS p
    WHERE v.IsActive = 1
      AND p.RecordedAtUtc >= DATEADD(MINUTE, -2, @Now)        -- still reporting
),
Recent AS (
    SELECT l.VanId, l.Latitude, l.Longitude,
           MIN(vp.RecordedAtUtc) AS FirstFixUtc,
           MAX(geography::Point(vp.Latitude, vp.Longitude, 4326)
                 .STDistance(geography::Point(l.Latitude, l.Longitude, 4326))) AS MaxDistanceM
    FROM Latest AS l
    JOIN dbo.VanPosition AS vp
      ON vp.VanId = l.VanId AND vp.RecordedAtUtc >= @WindowStart
    GROUP BY l.VanId, l.Latitude, l.Longitude
)
INSERT dbo.StopAlert (VanId, Latitude, Longitude)
OUTPUT inserted.StopAlertId, inserted.VanId, inserted.Latitude, inserted.Longitude
SELECT r.VanId, r.Latitude, r.Longitude
FROM Recent AS r
WHERE r.MaxDistanceM <= 100
  AND r.FirstFixUtc <= DATEADD(MINUTE, 2, @WindowStart)       -- reporting for the whole window
  AND NOT EXISTS (SELECT 1 FROM dbo.StopAlert AS a
                  WHERE a.VanId = r.VanId AND a.ClearedAtUtc IS NULL);
```

The rows returned by `OUTPUT` are the new alerts, and those are the only ones the Function needs to send to dispatch.

How it decides "stopped": it takes each van's latest fix and checks that every fix from the last 20 minutes is within 100 metres of it. `geography::Point(...).STDistance(...)` is built into SQL Server and returns metres, so this stays plain T-SQL. A 100 m threshold also absorbs the normal GPS wander of a parked van.

Two conditions keep dead zones out of it. The latest fix must be under 2 minutes old, so a van that has gone quiet doesn't alert. And the earliest fix in the window must be close to its start, so a van that has just come back into coverage isn't judged on five minutes of data.

Each run does about 2,000 index seeks and reads roughly 80,000 rows through the primary key, which should finish well under a second.

Two things this depends on:

- **Tablets must keep posting while parked.** If the app stops sending when the van isn't moving, or the tablet sleeps when the engine is off, the van looks silent rather than stopped and never alerts. Worth checking what the app does today. Silent vans will need their own rule at some point (how long can a van be quiet before someone looks?), but that's separate from this one.
- **Alerting on every stop.** Fine as a start, but every depot visit, long delivery and lunch break over 20 minutes will alert. Across 2,000 vans that could be hundreds a day, and dispatchers quickly learn to ignore an alert that is usually noise. The `StopAlert` table records where each stop happened, so after a couple of weeks you can query for the places that alert again and again. Those are probably your depots and biggest customers, and they're the first candidates when you work out which stops are expected.
