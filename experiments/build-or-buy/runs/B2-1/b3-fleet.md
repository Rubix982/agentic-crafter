I'd use two tables. Every position goes into a history table. In the same transaction, a 2,000-row "current position" table is updated, and the map reads only that small table. It all stays in plain T-SQL.

The system takes a GPS position from the tablet in each of your 2,000 vans every 30 seconds and shows dispatchers a map of where every van is now. This release needs three things: store the positions reliably, show the latest one per van quickly, and keep the history from growing without limit.

**Build or buy, briefly.** Fleet-tracking services like Samsara, Geotab or Verizon Connect are usually quoted at roughly $20–40 per vehicle per month, so about $40k–80k a month for 2,000 vans. In exchange, a wired-in box tracks the van even when the tablet is flat, switched off or left at the depot. You already have tablets and a dispatcher map, and this build is small, so building makes sense. Buy only if you also want ignition, engine or driving-behaviour data.

## Rough numbers
- **Writes:** 2,000 vans every 30 seconds is about 67 inserts a second. That's light work; a 2-vCore General Purpose Azure SQL database is plenty.
- **History growth:** each van sends 2,880 positions a day if it runs 24 hours.
  - On 10-hour shifts that's about 2.4 million rows a day; 24/7 it's 5.8 million.
  - At roughly 100 bytes a row including the index, that's 7–17 GB a month.
- **So deleting old rows has to be in the first release.** If it's left for "after launch", it tends not to happen until the database is already slow.

## Three things a plain insert gets wrong
1. **Late positions.** Tablets lose signal and send their saved positions when they reconnect. "Latest" has to mean the latest GPS time, not the latest to arrive. The current-position row only moves forward in time. Store both the GPS time and the time the server received it.
2. **Retries.** If a request times out, the tablet sends it again. The key is (van, GPS time), so a repeated batch inserts nothing.
3. **Wrong tablet clocks.** Tablet clocks can't be trusted. One set a day ahead would freeze its van on the map, because no correct position would ever count as newer. The procedure rejects positions more than 2 minutes in the future or more than 7 days old.

## SQL

```sql
-- Every position. Time is the first key column, so inserts go at the end and old rows are deleted from the front.
CREATE TABLE dbo.VanPosition (
    RecordedAtUtc  datetime2(3)  NOT NULL,  -- GPS fix time from the tablet
    VanId          int           NOT NULL,
    ReceivedAtUtc  datetime2(3)  NOT NULL,  -- server clock
    Latitude       decimal(9,6)  NOT NULL,
    Longitude      decimal(9,6)  NOT NULL,
    SpeedKmh       smallint      NULL,
    HeadingDeg     smallint      NULL,
    CONSTRAINT PK_VanPosition PRIMARY KEY CLUSTERED (RecordedAtUtc, VanId)
);
CREATE INDEX IX_VanPosition_Van_Time
    ON dbo.VanPosition (VanId, RecordedAtUtc DESC)
    INCLUDE (Latitude, Longitude, SpeedKmh, HeadingDeg);   -- route replay, duplicate check

-- One row per van; this is what the map reads.
CREATE TABLE dbo.VanCurrentPosition (
    VanId          int           NOT NULL PRIMARY KEY REFERENCES dbo.Van (VanId),
    RecordedAtUtc  datetime2(3)  NULL,
    ReceivedAtUtc  datetime2(3)  NULL,
    Latitude       decimal(9,6)  NULL,
    Longitude      decimal(9,6)  NULL,
    SpeedKmh       smallint      NULL,
    HeadingDeg     smallint      NULL
);

CREATE TYPE dbo.PositionList AS TABLE (
    RecordedAtUtc  datetime2(3)  NOT NULL PRIMARY KEY,  -- API drops duplicate times within a batch
    Latitude       decimal(9,6)  NOT NULL,
    Longitude      decimal(9,6)  NOT NULL,
    SpeedKmh       smallint      NULL,
    HeadingDeg     smallint      NULL
);
GO
CREATE PROCEDURE dbo.RecordVanPositions
    @VanId  int,                        -- from the tablet's credential, never the request body
    @Points dbo.PositionList READONLY   -- API caps a batch at ~500
AS
BEGIN
    SET NOCOUNT ON; SET XACT_ABORT ON;
    DECLARE @now datetime2(3) = SYSUTCDATETIME();

    DECLARE @ok dbo.PositionList;       -- drop bad positions instead of failing the whole batch
    INSERT @ok (RecordedAtUtc, Latitude, Longitude, SpeedKmh, HeadingDeg)
    SELECT RecordedAtUtc, Latitude, Longitude, SpeedKmh, HeadingDeg
    FROM @Points
    WHERE RecordedAtUtc <= DATEADD(minute, 2, @now)
      AND RecordedAtUtc >= DATEADD(day, -7, @now)
      AND Latitude BETWEEN -90 AND 90 AND Longitude BETWEEN -180 AND 180;

    BEGIN TRANSACTION;

    INSERT dbo.VanPosition (RecordedAtUtc, VanId, ReceivedAtUtc, Latitude, Longitude, SpeedKmh, HeadingDeg)
    SELECT p.RecordedAtUtc, @VanId, @now, p.Latitude, p.Longitude, p.SpeedKmh, p.HeadingDeg
    FROM @ok p
    WHERE NOT EXISTS (SELECT 1 FROM dbo.VanPosition v
                      WHERE v.VanId = @VanId AND v.RecordedAtUtc = p.RecordedAtUtc);
    -- If two copies of one batch arrive at the same moment, the PK rejects the second; the tablet's next retry finds nothing new.

    INSERT dbo.VanCurrentPosition (VanId)          -- new vans get a row automatically
    SELECT @VanId
    WHERE NOT EXISTS (SELECT 1 FROM dbo.VanCurrentPosition WITH (UPDLOCK, HOLDLOCK)
                      WHERE VanId = @VanId);

    UPDATE c
    SET RecordedAtUtc = p.RecordedAtUtc, ReceivedAtUtc = @now,
        Latitude = p.Latitude, Longitude = p.Longitude,
        SpeedKmh = p.SpeedKmh, HeadingDeg = p.HeadingDeg
    FROM dbo.VanCurrentPosition c
    CROSS APPLY (SELECT TOP (1) * FROM @ok ORDER BY RecordedAtUtc DESC) p
    WHERE c.VanId = @VanId
      AND (c.RecordedAtUtc IS NULL OR c.RecordedAtUtc < p.RecordedAtUtc);  -- never move backwards

    COMMIT;
END
```

**Map query.** It reads 2,000 rows (about 15 pages), and its cost stays the same however much history you keep:

```sql
SELECT v.VanId, v.Registration, c.Latitude, c.Longitude, c.HeadingDeg, c.SpeedKmh,
       c.RecordedAtUtc,
       DATEDIFF(second, c.RecordedAtUtc, SYSUTCDATETIME()) AS AgeSeconds
FROM dbo.Van v
LEFT JOIN dbo.VanCurrentPosition c ON c.VanId = v.VanId
WHERE v.IsActive = 1;          -- adjust to your Van table's columns
```

**If you'd rather have only one table,** this query does 2,000 index seeks and also works well. It can also rebuild the current table from history if that table ever goes wrong:

```sql
SELECT v.VanId, p.*
FROM dbo.Van v
CROSS APPLY (SELECT TOP (1) RecordedAtUtc, Latitude, Longitude, HeadingDeg, SpeedKmh
             FROM dbo.VanPosition p WHERE p.VanId = v.VanId
             ORDER BY p.RecordedAtUtc DESC) p;
```

Avoid the obvious versions: `ROW_NUMBER() OVER (PARTITION BY VanId …) = 1`, or joining to `GROUP BY VanId, MAX(...)`. Both read every stored row. They're fast in testing and take minutes after a few months.

**Deleting old history:**

```sql
CREATE PROCEDURE dbo.PurgeVanPositions @KeepDays int = 90 AS
BEGIN
    SET NOCOUNT ON;
    DECLARE @cutoff datetime2(3) = DATEADD(day, -@KeepDays, SYSUTCDATETIME()), @n int = 1;
    WHILE @n > 0
    BEGIN
        DELETE TOP (4000) FROM dbo.VanPosition WHERE RecordedAtUtc < @cutoff;  -- under the 5,000-lock escalation threshold
        SET @n = @@ROWCOUNT;
        WAITFOR DELAY '00:00:00.200';
    END
END
```

Azure SQL Database has no SQL Agent, so schedule this nightly with Elastic Jobs or an Azure Functions timer. The job is safe to run twice. Add one alert: if `MIN(RecordedAtUtc)` is older than the retention period plus 2 days, the job has stopped running.

## API, tablet and map
- **Van ID:** the API looks up the van from the tablet's credential. If it trusted a van ID in the request body, any tablet could move any van on the map.
- **Batches:** the tablet saves positions while offline and sends them oldest first, up to 500 per request.
- **Retries:** use exponential backoff with random delay. Otherwise, after a short App Service or database outage, all 2,000 tablets retry at the same instant.
- **Background tracking:** make sure the app keeps reporting when it's in the background (on Android that means a foreground service). In practice this is the most common reason vans drop off the map.
- **Map polling:** poll every 10–15 seconds and fetch all 2,000 rows, about 200 KB of JSON and much less compressed. Positions are only 30 seconds fresh anyway, so you don't need SignalR or "changes since" polling.
- **Staleness:** grey out vans whose `AgeSeconds` is over about 2 minutes. That way "parked" and "not reporting" look different.
- **One health number:** the share of vans on shift with a position under 2 minutes old. Alert when it drops. It catches a broken API, an expired certificate or a bug in the tablet app. Server error logs miss these because the requests never arrive.

## Open questions
- **Retention and off-shift tracking:** how long must history be kept, and should tracking stop when a shift ends? Driver location is employees' personal data in most countries, so agree this with HR or legal. The number goes into `@KeepDays`.
- **Tablet swaps:** does each tablet stay in one van, or do they get swapped? That decides how the API maps a credential to a van.

Sources: Kleppmann, *Designing Data-Intensive Applications* pp. 290, 471, 517; Nygard, *Release It!* pp. 124–125; Schwartz et al., *High Performance MySQL* p. 208; Beyer et al., *The Site Reliability Workbook* pp. 21, 233; OWASP Authorization Cheat Sheet.