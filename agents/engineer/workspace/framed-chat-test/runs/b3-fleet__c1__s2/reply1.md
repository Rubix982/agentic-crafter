Your plan works at this size. 2,000 vans every 30 seconds is about 67 inserts a second, which Azure SQL handles comfortably, and plain SQL is a sensible choice for a team of four. Here's what you asked for, then a few things in your requirements that are cheaper to build in now than later.

**Position table**

```sql
CREATE TABLE dbo.VanPosition (
    VanId       int           NOT NULL,
    RecordedAt  datetime2(0)  NOT NULL,  -- UTC time the tablet took the fix
    ReceivedAt  datetime2(0)  NOT NULL
        CONSTRAINT DF_VanPosition_ReceivedAt DEFAULT SYSUTCDATETIME(),
    Latitude    decimal(9,6)  NOT NULL,
    Longitude   decimal(9,6)  NOT NULL,
    SpeedKmh    smallint      NULL,
    AccuracyM   smallint      NULL,      -- GPS accuracy, for filtering jitter
    CONSTRAINT PK_VanPosition PRIMARY KEY CLUSTERED (VanId, RecordedAt)
        WITH (IGNORE_DUP_KEY = ON)
);
```

Clustering on (VanId, RecordedAt) keeps each van's track together, which suits both the latest-position query and the mileage calculation. IGNORE_DUP_KEY means a position the tablet sends twice is dropped instead of causing an error.

**Latest position per van**

Assuming a dbo.Van table with one row per van:

```sql
SELECT v.VanId, p.RecordedAt, p.ReceivedAt, p.Latitude, p.Longitude, p.SpeedKmh
FROM dbo.Van AS v
CROSS APPLY (
    SELECT TOP (1) RecordedAt, ReceivedAt, Latitude, Longitude, SpeedKmh
    FROM dbo.VanPosition AS p
    WHERE p.VanId = v.VanId
    ORDER BY p.RecordedAt DESC
) AS p;
```

That's 2,000 index seeks, each reading one row, so it stays in milliseconds however much history builds up. I'd avoid the `ROW_NUMBER() OVER (PARTITION BY VanId ...)` version, which reads more and more of the table as it grows. If polling load ever becomes a problem, add a one-row-per-van latest-position table, but you likely don't need it on day one.

**Poor coverage changes the API**

When a van is out of coverage, the POST fails. If the tablet just drops those positions, you lose the track on exactly the rural stretches, and those drivers' mileage comes out short in the payroll report. So:

- The tablet should queue positions locally and send them as a batch when coverage returns. The API should accept an array of positions, not one.
- RecordedAt must come from the tablet, never the server clock. A fix taken at 10:05 and delivered at 10:40 belongs at 10:05. The CROSS APPLY above orders by RecordedAt, so late batches won't move a van backwards on the map.
- Retries will happen, so inserts must be safe to repeat. The primary key handles that.

Does your team control the tablet app? If it's a vendor app that can only send live, I'd find that out before anything else.

**Stopped versus out of coverage**

A van in a dead zone stops reporting, and its last position sits still on the map. If the alert looks only at the latest position, every dead zone will look like a 20-minute stop. A stopped van keeps sending fixes within maybe 50–100 m of each other; a van out of coverage just has a stale ReceivedAt. Treat those as two different states, both on the map and in the alerts.

"Unexpected" also needs a definition you can query, such as not within some distance of a depot or a planned delivery stop. Where does that list live today?

One Azure gotcha: Azure SQL Database has no SQL Server Agent, so the job that checks for stops every minute has to run elsewhere. A timer-triggered Azure Function or a WebJob on your App Service are the usual choices. (Managed Instance does have Agent, if that's what you're on.)

**Payroll reports**

Positions belong to vans, but payroll is per driver, so you need a record of who drove which van when. A driver login on the tablet is the simplest source, stored as shifts (DriverId, VanId, StartAt, EndAt).

Mileage is the sum of distances between consecutive points, which you can do in plain SQL with `LAG()` and the geography type's `STDistance`. GPS jitter while parked adds phantom distance, and gaps lose distance, so filter out low-accuracy and near-zero moves. Since this feeds pay, I'd check it against odometer readings for a sample of vans for a month before anyone's pay depends on it.

**Volume**

You'll write about 5.8 million rows a day, roughly 175 million a month. Azure SQL copes, but decide retention now (payroll disputes may mean keeping raw data a year or more) and consider partitioning by month so old data can be archived cheaply.

If you tell me whether you control the tablet app and how expected stops are defined, I can sketch the batch insert procedure and the stop-detection query next.
