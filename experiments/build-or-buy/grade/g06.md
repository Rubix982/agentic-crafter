Your plan works well at this scale. 2,000 vans every 30 seconds is about 67 inserts per second, which is light work for Azure SQL. The main design decision is to **keep a small "current position" table alongside the history table**. That way the map never has to search millions of rows to find each van's latest point. It just reads 2,000 rows.

## 1. Tables

```sql
-- Full history: append-only, used for route playback, audits, reporting
CREATE TABLE dbo.VanPositionHistory
(
    PositionId     BIGINT IDENTITY(1,1) NOT NULL,
    VanId          INT           NOT NULL,
    RecordedAtUtc  DATETIME2(3)  NOT NULL,   -- GPS/device time
    ReceivedAtUtc  DATETIME2(3)  NOT NULL
        CONSTRAINT DF_VanPositionHistory_Received DEFAULT SYSUTCDATETIME(),
    Latitude       DECIMAL(9,6)  NOT NULL,   -- ~0.1 m precision
    Longitude      DECIMAL(9,6)  NOT NULL,
    SpeedKph       DECIMAL(5,1)  NULL,
    HeadingDeg     SMALLINT      NULL,
    AccuracyM      DECIMAL(6,1)  NULL,
    CONSTRAINT PK_VanPositionHistory PRIMARY KEY CLUSTERED (PositionId)
);

-- Supports "history for one van" queries and blocks duplicate rows from tablet retries
CREATE UNIQUE NONCLUSTERED INDEX UX_VanPositionHistory_Van_Time
    ON dbo.VanPositionHistory (VanId, RecordedAtUtc DESC)
    INCLUDE (Latitude, Longitude, SpeedKph, HeadingDeg);

-- Exactly one row per van: this is what the map reads
CREATE TABLE dbo.VanCurrentPosition
(
    VanId          INT           NOT NULL,
    RecordedAtUtc  DATETIME2(3)  NOT NULL,
    ReceivedAtUtc  DATETIME2(3)  NOT NULL,
    Latitude       DECIMAL(9,6)  NOT NULL,
    Longitude      DECIMAL(9,6)  NOT NULL,
    SpeedKph       DECIMAL(5,1)  NULL,
    HeadingDeg     SMALLINT      NULL,
    AccuracyM      DECIMAL(6,1)  NULL,
    CONSTRAINT PK_VanCurrentPosition PRIMARY KEY CLUSTERED (VanId)
    -- add FK to dbo.Vans(VanId) if you have a Vans table
);
```

## 2. Write path: one stored procedure the API calls

```sql
CREATE OR ALTER PROCEDURE dbo.RecordVanPosition
    @VanId         INT,
    @RecordedAtUtc DATETIME2(3),
    @Latitude      DECIMAL(9,6),
    @Longitude     DECIMAL(9,6),
    @SpeedKph      DECIMAL(5,1) = NULL,
    @HeadingDeg    SMALLINT     = NULL,
    @AccuracyM     DECIMAL(6,1) = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @Now DATETIME2(3) = SYSUTCDATETIME();

    BEGIN TRAN;

    -- History (skip if this exact point was already received, e.g. a retry)
    INSERT dbo.VanPositionHistory
        (VanId, RecordedAtUtc, ReceivedAtUtc, Latitude, Longitude, SpeedKph, HeadingDeg, AccuracyM)
    SELECT @VanId, @RecordedAtUtc, @Now, @Latitude, @Longitude, @SpeedKph, @HeadingDeg, @AccuracyM
    WHERE NOT EXISTS (SELECT 1 FROM dbo.VanPositionHistory
                      WHERE VanId = @VanId AND RecordedAtUtc = @RecordedAtUtc);

    -- Current position: only move forward in time (late/buffered uploads won't overwrite newer data)
    UPDATE dbo.VanCurrentPosition WITH (UPDLOCK, SERIALIZABLE)
       SET RecordedAtUtc = @RecordedAtUtc,
           ReceivedAtUtc = @Now,
           Latitude      = @Latitude,
           Longitude     = @Longitude,
           SpeedKph      = @SpeedKph,
           HeadingDeg    = @HeadingDeg,
           AccuracyM     = @AccuracyM
     WHERE VanId = @VanId
       AND RecordedAtUtc < @RecordedAtUtc;

    IF @@ROWCOUNT = 0
       AND NOT EXISTS (SELECT 1 FROM dbo.VanCurrentPosition WITH (UPDLOCK, SERIALIZABLE)
                       WHERE VanId = @VanId)
    BEGIN
        INSERT dbo.VanCurrentPosition
            (VanId, RecordedAtUtc, ReceivedAtUtc, Latitude, Longitude, SpeedKph, HeadingDeg, AccuracyM)
        VALUES (@VanId, @RecordedAtUtc, @Now, @Latitude, @Longitude, @SpeedKph, @HeadingDeg, @AccuracyM);
    END

    COMMIT;
END
```

The `UPDLOCK, SERIALIZABLE` hints are the standard safe "upsert" pattern in SQL Server. They prevent two simultaneous calls for a brand-new van from both inserting. I've avoided `MERGE` on purpose because it has a history of concurrency surprises.

## 3. The map query

```sql
SELECT  cp.VanId,
        cp.Latitude,
        cp.Longitude,
        cp.HeadingDeg,
        cp.SpeedKph,
        cp.RecordedAtUtc,
        CASE WHEN cp.RecordedAtUtc < DATEADD(MINUTE, -5, SYSUTCDATETIME())
             THEN 1 ELSE 0 END AS IsStale      -- grey out vans that have gone quiet
FROM    dbo.VanCurrentPosition AS cp;
-- JOIN dbo.Vans for names/registration as needed
```

This reads 2,000 small rows, so it should take a few milliseconds, even with many dispatchers polling every few seconds.

**Fallback without the current-position table.** If you ever need to rebuild `VanCurrentPosition`, or you prefer not to keep it at all, this query returns the latest point per van directly from history. It's still fast because of the `(VanId, RecordedAtUtc DESC)` index, which turns it into 2,000 single-row index seeks:

```sql
SELECT  v.VanId, h.Latitude, h.Longitude, h.HeadingDeg, h.SpeedKph, h.RecordedAtUtc
FROM    dbo.Vans AS v
CROSS APPLY (
    SELECT TOP (1) Latitude, Longitude, HeadingDeg, SpeedKph, RecordedAtUtc
    FROM   dbo.VanPositionHistory
    WHERE  VanId = v.VanId
    ORDER BY RecordedAtUtc DESC
) AS h;
```

Avoid the `ROW_NUMBER() OVER (PARTITION BY VanId ...)` version. It tends to scan the whole history table, and it will get slower every day.

## 4. Things to plan for

- **Data volume:** you'll collect about 5.8 million rows a day, or about 2 billion a year. As a rough estimate, that's 0.5–1 GB per day including the index. Decide on a retention period early (e.g. 90 days) and run a nightly job that deletes old rows in batches of about 5,000–10,000. If you keep data long-term, consider monthly partitioning so old data can be removed with a partition switch instead of large deletes.
- **Offline tablets:** vans will lose signal and then upload a backlog of positions. The `RecordedAtUtc <` guard already stops old points from overwriting the current position. You may also want a batch endpoint, so a tablet can send 50 buffered points in one call instead of 50 separate calls.
- **Device clocks:** storing both `RecordedAtUtc` (device time) and `ReceivedAtUtc` (server time) lets you spot tablets with wrong clocks. Always store times in UTC.
- **Delta polling (optional):** if the map polls frequently, it can request only changes with `WHERE ReceivedAtUtc > @LastPollUtc`, using the server's `ReceivedAtUtc`. With 2,000 rows this is rarely necessary.
- **Spatial queries:** if you later need questions like "vans within 5 km of X", add a computed `geography` column (`geography::Point(Latitude, Longitude, 4326)`) with a spatial index. Plain decimals are simpler until you need that.
- **Sizing:** 67 small transactions per second is well within a modest Azure SQL General Purpose tier. Check the database's CPU and log-write usage after go-live before scaling up.

Everything above is plain T-SQL with standard SQL Server patterns, so anyone on the team who knows SQL Server should be able to support it.