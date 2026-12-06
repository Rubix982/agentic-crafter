One option before building: off-the-shelf fleet-tracking services (Samsara, Motive, Geotab, Verizon Connect) include the dispatcher map. They typically cost about **$20–40 per vehicle per month**, which is about **$40k–80k/month for 2,000 vans**. Tablet-app-only trackers are cheaper, at roughly $5–15 per vehicle per month. If you're building it yourself, here's a plain-SQL design that will handle this load easily.

## Load

2,000 vans × one post every 30 s ≈ **67 inserts/sec** and **5.8M rows/day**, or about 2 billion rows a year. The insert rate is light for Azure SQL. The thing to plan for is table growth, so the "latest position" query must never scan history.

## Tables

```sql
CREATE TABLE dbo.Van (
    VanId         int           NOT NULL CONSTRAINT PK_Van PRIMARY KEY,
    Registration  nvarchar(20)  NOT NULL,
    IsActive      bit           NOT NULL CONSTRAINT DF_Van_IsActive DEFAULT (1)
);

-- Full history (append-only)
CREATE TABLE dbo.VanPosition (
    VanId          int           NOT NULL,
    RecordedAtUtc  datetime2(0)  NOT NULL,   -- timestamp from the tablet
    ReceivedAtUtc  datetime2(0)  NOT NULL CONSTRAINT DF_VanPosition_Received DEFAULT (SYSUTCDATETIME()),
    Latitude       decimal(9,6)  NOT NULL,   -- ~0.1 m precision
    Longitude      decimal(9,6)  NOT NULL,
    SpeedKph       smallint      NULL,
    Heading        smallint      NULL,       -- 0–359
    AccuracyM      smallint      NULL,
    CONSTRAINT PK_VanPosition PRIMARY KEY CLUSTERED (VanId, RecordedAtUtc),
    CONSTRAINT FK_VanPosition_Van FOREIGN KEY (VanId) REFERENCES dbo.Van (VanId)
);

-- Supports the retention purge
CREATE INDEX IX_VanPosition_RecordedAtUtc ON dbo.VanPosition (RecordedAtUtc);

-- One row per van: what the map reads
CREATE TABLE dbo.VanLatestPosition (
    VanId          int           NOT NULL CONSTRAINT PK_VanLatestPosition PRIMARY KEY,
    RecordedAtUtc  datetime2(0)  NOT NULL,
    ReceivedAtUtc  datetime2(0)  NOT NULL,
    Latitude       decimal(9,6)  NOT NULL,
    Longitude      decimal(9,6)  NOT NULL,
    SpeedKph       smallint      NULL,
    Heading        smallint      NULL,
    CONSTRAINT FK_VanLatestPosition_Van FOREIGN KEY (VanId) REFERENCES dbo.Van (VanId)
);
```

The clustered key `(VanId, RecordedAtUtc)` makes "latest for a van" and "replay a van's route" into index seeks. It also rejects duplicate retries of the same point.

## Ingest procedure (the API calls this)

```sql
CREATE OR ALTER PROCEDURE dbo.RecordVanPosition
    @VanId          int,
    @RecordedAtUtc  datetime2(0),
    @Latitude       decimal(9,6),
    @Longitude      decimal(9,6),
    @SpeedKph       smallint = NULL,
    @Heading        smallint = NULL,
    @AccuracyM      smallint = NULL
AS
BEGIN
    SET NOCOUNT ON;
    SET XACT_ABORT ON;

    BEGIN TRAN;

    -- History: silently ignore retries of the same point
    INSERT dbo.VanPosition (VanId, RecordedAtUtc, Latitude, Longitude, SpeedKph, Heading, AccuracyM)
    SELECT @VanId, @RecordedAtUtc, @Latitude, @Longitude, @SpeedKph, @Heading, @AccuracyM
    WHERE NOT EXISTS (SELECT 1 FROM dbo.VanPosition WITH (UPDLOCK, HOLDLOCK)
                      WHERE VanId = @VanId AND RecordedAtUtc = @RecordedAtUtc);

    -- Latest: only move forward in time, so late/buffered points don't overwrite newer ones
    UPDATE dbo.VanLatestPosition
       SET RecordedAtUtc = @RecordedAtUtc,
           ReceivedAtUtc = SYSUTCDATETIME(),
           Latitude      = @Latitude,
           Longitude     = @Longitude,
           SpeedKph      = @SpeedKph,
           Heading       = @Heading
     WHERE VanId = @VanId
       AND RecordedAtUtc < @RecordedAtUtc;

    IF @@ROWCOUNT = 0
        INSERT dbo.VanLatestPosition (VanId, RecordedAtUtc, ReceivedAtUtc, Latitude, Longitude, SpeedKph, Heading)
        SELECT @VanId, @RecordedAtUtc, SYSUTCDATETIME(), @Latitude, @Longitude, @SpeedKph, @Heading
        WHERE NOT EXISTS (SELECT 1 FROM dbo.VanLatestPosition WITH (UPDLOCK, HOLDLOCK)
                          WHERE VanId = @VanId);

    COMMIT;
END;
```

Tablets lose signal, so have them buffer points and send them when they reconnect. The forward-only guard keeps the map from jumping backwards when old points arrive.

## Map query

```sql
SELECT v.VanId,
       v.Registration,
       p.Latitude,
       p.Longitude,
       p.Heading,
       p.SpeedKph,
       p.RecordedAtUtc,
       DATEDIFF(SECOND, p.RecordedAtUtc, SYSUTCDATETIME()) AS SecondsSinceReport
FROM dbo.VanLatestPosition AS p
JOIN dbo.Van AS v ON v.VanId = p.VanId
WHERE v.IsActive = 1;
```

This reads 2,000 small rows and takes about the same time whether history holds one day or five years. Use `SecondsSinceReport` to grey out vans that haven't reported in, say, 2+ minutes.

### If you'd rather skip the latest table

This version against history is also fast. It does 2,000 index seeks, a few ms total:

```sql
SELECT v.VanId, p.Latitude, p.Longitude, p.RecordedAtUtc
FROM dbo.Van AS v
CROSS APPLY (SELECT TOP (1) Latitude, Longitude, RecordedAtUtc
             FROM dbo.VanPosition AS vp
             WHERE vp.VanId = v.VanId
             ORDER BY vp.RecordedAtUtc DESC) AS p
WHERE v.IsActive = 1;
```

**Avoid** the common `ROW_NUMBER() OVER (PARTITION BY VanId ORDER BY RecordedAtUtc DESC)` pattern over the whole history table. It looks fine in testing but scans every row, which means billions of rows within a year.

## Retention

At about 100 GB/year, decide how long you need history and purge it nightly in batches:

```sql
WHILE 1 = 1
BEGIN
    DELETE TOP (50000) FROM dbo.VanPosition
    WHERE RecordedAtUtc < DATEADD(DAY, -90, SYSUTCDATETIME());
    IF @@ROWCOUNT = 0 BREAK;
END;
```

A modest tier (e.g., General Purpose 2 vCores or S3) should handle this comfortably. Watch DTU/CPU in the first week and adjust.