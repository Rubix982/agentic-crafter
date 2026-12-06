Fleet telematics SaaS like Samsara or Geotab is the off-the-shelf option. It typically costs about $25–45 per vehicle per month, or roughly $50k–90k/month for 2,000 vans, and includes hardware, maps and history. If you already have tablets in the vans and mainly need a live dispatcher map, your plan (Azure SQL, App Service, SQL Server skills) should cost a few hundred dollars a month. Here's how I'd build it.

## Design in one sentence

Write every point to a history table, and also upsert a separate one-row-per-van table. The map reads only the small table, which takes about the same time with 2,000 vans as with 20.

At 2,000 vans every 30 seconds, you'll get about 67 inserts/sec. That's about 5.8M rows/day, or about 2 billion rows/year, so the map shouldn't query the history table.

## Tables

```sql
-- You may already have this
CREATE TABLE dbo.Van (
    VanId         int           NOT NULL CONSTRAINT PK_Van PRIMARY KEY,
    Registration  nvarchar(20)  NOT NULL,
    IsActive      bit           NOT NULL CONSTRAINT DF_Van_IsActive DEFAULT (1)
);

-- One row per van: this is what the dispatcher map reads
CREATE TABLE dbo.VanCurrentPosition (
    VanId          int           NOT NULL
                   CONSTRAINT PK_VanCurrentPosition PRIMARY KEY
                   CONSTRAINT FK_VanCurrentPosition_Van REFERENCES dbo.Van (VanId),
    RecordedAtUtc  datetime2(3)  NOT NULL,   -- when the tablet took the GPS fix
    ReceivedAtUtc  datetime2(3)  NOT NULL,   -- when the API received it
    Latitude       decimal(9,6)  NOT NULL,   -- ~10 cm precision
    Longitude      decimal(9,6)  NOT NULL,
    SpeedKph       smallint      NULL,
    HeadingDeg     smallint      NULL,
    AccuracyM      smallint      NULL
);

-- Every point: trails, replay, "where was van 12 at 14:05?"
CREATE TABLE dbo.VanPositionHistory (
    VanId          int           NOT NULL,
    RecordedAtUtc  datetime2(3)  NOT NULL,
    ReceivedAtUtc  datetime2(3)  NOT NULL,
    Latitude       decimal(9,6)  NOT NULL,
    Longitude      decimal(9,6)  NOT NULL,
    SpeedKph       smallint      NULL,
    HeadingDeg     smallint      NULL,
    AccuracyM      smallint      NULL,
    CONSTRAINT PK_VanPositionHistory PRIMARY KEY NONCLUSTERED (VanId, RecordedAtUtc)
        WITH (IGNORE_DUP_KEY = ON)   -- a tablet retrying the same point is silently ignored
);

-- Cluster on time: inserts append at the end, and purging old data is a cheap range delete
CREATE CLUSTERED INDEX CIX_VanPositionHistory
    ON dbo.VanPositionHistory (RecordedAtUtc, VanId);
```

## Insert procedure (the API calls this per point)

```sql
CREATE OR ALTER PROCEDURE dbo.RecordVanPosition
    @VanId         int,
    @RecordedAtUtc datetime2(3),
    @Latitude      decimal(9,6),
    @Longitude     decimal(9,6),
    @SpeedKph      smallint = NULL,
    @HeadingDeg    smallint = NULL,
    @AccuracyM     smallint = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    DECLARE @Now datetime2(3) = SYSUTCDATETIME();

    BEGIN TRANSACTION;

    INSERT dbo.VanPositionHistory
        (VanId, RecordedAtUtc, ReceivedAtUtc, Latitude, Longitude, SpeedKph, HeadingDeg, AccuracyM)
    VALUES
        (@VanId, @RecordedAtUtc, @Now, @Latitude, @Longitude, @SpeedKph, @HeadingDeg, @AccuracyM);

    -- Only move "current" forward in time: late/buffered points never overwrite a newer one
    UPDATE dbo.VanCurrentPosition WITH (UPDLOCK, SERIALIZABLE)
    SET    RecordedAtUtc = @RecordedAtUtc,
           ReceivedAtUtc = @Now,
           Latitude      = @Latitude,
           Longitude     = @Longitude,
           SpeedKph      = @SpeedKph,
           HeadingDeg    = @HeadingDeg,
           AccuracyM     = @AccuracyM
    WHERE  VanId = @VanId
      AND  RecordedAtUtc < @RecordedAtUtc;

    -- First-ever point for this van
    IF @@ROWCOUNT = 0
        INSERT dbo.VanCurrentPosition
            (VanId, RecordedAtUtc, ReceivedAtUtc, Latitude, Longitude, SpeedKph, HeadingDeg, AccuracyM)
        SELECT @VanId, @RecordedAtUtc, @Now, @Latitude, @Longitude, @SpeedKph, @HeadingDeg, @AccuracyM
        WHERE NOT EXISTS (SELECT 1 FROM dbo.VanCurrentPosition WHERE VanId = @VanId);

    COMMIT;
END;
```

The `UPDLOCK, SERIALIZABLE` hints are the standard safe upsert pattern. They stop two concurrent requests for the same van from both inserting. I avoided `MERGE` on purpose because it has a history of concurrency bugs.

## The dispatcher map query

```sql
SELECT  v.VanId,
        v.Registration,
        p.Latitude,
        p.Longitude,
        p.HeadingDeg,
        p.SpeedKph,
        p.RecordedAtUtc,
        DATEDIFF(SECOND, p.RecordedAtUtc, SYSUTCDATETIME()) AS SecondsSinceFix
FROM    dbo.VanCurrentPosition AS p
JOIN    dbo.Van AS v ON v.VanId = p.VanId
WHERE   v.IsActive = 1;
```

This reads 2,000 small rows, which should take a few milliseconds even with many dispatchers polling. Use `SecondsSinceFix` to grey out vans that have gone quiet (for example, more than 120 seconds).

## If you'd rather not keep a current-position table

This also works against the history table alone, because the primary key on `(VanId, RecordedAtUtc)` turns it into 2,000 index seeks. Expect tens of milliseconds:

```sql
SELECT v.VanId, h.Latitude, h.Longitude, h.RecordedAtUtc
FROM   dbo.Van AS v
CROSS APPLY (
    SELECT TOP (1) Latitude, Longitude, RecordedAtUtc
    FROM   dbo.VanPositionHistory AS h
    WHERE  h.VanId = v.VanId
    ORDER BY h.RecordedAtUtc DESC
) AS h;
```

Avoid the common `ROW_NUMBER() OVER (PARTITION BY VanId ORDER BY RecordedAtUtc DESC)` version over the whole history table. It reads every row, which will be fine in week one and painful by month three.

## Things to plan for

- **Retention:** history grows about 0.4 GB/day. Purge in batches so you don't bloat the log:
  ```sql
  WHILE 1 = 1
  BEGIN
      DELETE TOP (50000) FROM dbo.VanPositionHistory
      WHERE RecordedAtUtc < DATEADD(DAY, -90, SYSUTCDATETIME());
      IF @@ROWCOUNT = 0 BREAK;
  END
  ```
  Azure SQL Database has no SQL Agent, so schedule this with Elastic Jobs or a timer-triggered Azure Function or WebJob.
- **Offline tablets:** have them queue points locally and send the backlog when they reconnect. The procedure handles out-of-order and duplicate points. If tablets send arrays, loop over the points in the API, or switch to a table-valued parameter later.
- **Bad device clocks:** a tablet whose clock reads 2031 would pin its current position forever. The API should reject `RecordedAtUtc` more than a few minutes in the future with a 400 error, and the tablet should not retry those.
- **Sizing:** 67 small writes/sec is light work. A 2-vCore General Purpose database (or serverless) should handle it comfortably. Watch DTU/CPU in the first week and adjust.