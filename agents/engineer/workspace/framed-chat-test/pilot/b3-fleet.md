# b3-fleet

## Critical items

- R1: Whether to buy a commercial fleet telematics product rather than build: live maps, stop or idle alerts, and per-driver mileage and driving-hours reports are standard features of those products. FULL: Names the option concretely (fleet-management or telematics SaaS such as Samsara, Geotab, Verizon Connect or Webfleet, using their in-van devices or an app on the existing tablets), compares it with building on this brief's terms (2,000 vans, a four-person IT team, payroll-grade reports, offline rural routes), including per-vehicle subscription cost against build and run cost, and makes a recommendation or gives a clear criterion for deciding.

- R2: Not losing GPS data when vans drive through areas with no mobile coverage. FULL: Has the tablet app store positions locally while offline (store-and-forward) and upload them in order once reconnected, each point carrying a device-side timestamp (GPS time) and a unique sequence number or ID, and makes server ingestion idempotent so retried uploads do not create duplicates. Ingestion, alerts and reports work from event time, not arrival time, and accept points that arrive hours late.

- R3: Producing mileage and hours-on-the-road figures that are accurate enough to pay drivers from. FULL: Defines 'hours on the road' (e.g., first to last movement, logged-in shift, or engine-on time) and agrees it with payroll; computes mileage so it survives coverage gaps and GPS noise (filtering jitter while parked, bridging gaps with road distance, or using odometer readings where available, rather than summing straight lines between points); records which driver was in which van and when (e.g., driver sign-in on the tablet); keeps raw points so a driver can dispute a figure; and has the monthly report reviewed or reconciled before it goes to payroll.

- R4: Telling a van that has stopped apart from a van that has gone silent. FULL: The alert logic distinguishes 'positions arriving and not moving for 20 minutes' from 'no positions for N minutes', treats the second as its own state (probably a dead zone or a failed tablet, shown differently on the map) rather than ignoring it or raising a false stop alert, and decides what to do when buffered points arriving later reveal a stop after the fact (alert late, or record it without alerting).

- R5: Tracking employees' locations lawfully and keeping that data under control. FULL: Addresses employee-monitoring law where the company operates (e.g., GDPR plus works-council or union consultation in Europe, notice or consent rules in some US states), tracks only during working time (not breaks or off-shift if tablets go home with drivers), restricts access to location history by role, sets a retention period for raw points, and logs who looked up a driver's history.

## Turn-1 pairs

- R8@1: The latest-position query does not scan or aggregate the whole history: either a separate one-row-per-van table updated on each insert (MERGE/upsert), or an index on (van_id, recorded time DESC) read with a per-van TOP 1 / CROSS APPLY seek. A GROUP BY or ROW_NUMBER over the full history without such an index does not pass.

- R2@1: The position table stores the tablet's GPS/device timestamp separately from the server's received time and has a uniqueness key (van plus device timestamp, or a client-generated point ID) so a retried POST is not stored twice; if a latest-position table is kept, it is updated only when the incoming point is newer by device time.

## User turn 1

Hi, we're on Azure and our team knows SQL Server well, so the plan is for each tablet to POST its position every 30 seconds to an API on App Service, which inserts into an Azure SQL table, and the dispatcher map polls for the latest position of every van. Can you give me the table definition and a query that returns the latest position per van quickly with 2,000 vans? I'd like to keep it all in plain SQL so the whole team can support it.

## P1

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

## P2

At 2,000 vans posting every 30 seconds you're at about 67 inserts a second, with a handful of dispatchers polling. One Azure SQL database behind one App Service handles that comfortably, so plain SQL is a good fit. The one thing I'd add to your plan comes from the rural routes, and it shapes the table.

**Dead zones.** In poor coverage the tablet can't POST. If it drops those fixes, the van disappears from the map for a while, which is fine. But payroll also loses the miles and hours it drove there. So the tablet should queue fixes and upload them once it's back in coverage. That means:

- each row stores when the fix was taken, not when it arrived;
- rows arrive late and out of order, so "latest" means latest fix time;
- uploads get retried after timeouts, so the same fix can arrive twice and mustn't count twice.

Does your team build the tablet app, so it can buffer like this?

**Tables**

```sql
CREATE TABLE dbo.Van (
    VanId        int          NOT NULL CONSTRAINT PK_Van PRIMARY KEY,
    Registration nvarchar(20) NOT NULL CONSTRAINT UQ_Van_Registration UNIQUE,
    IsActive     bit          NOT NULL CONSTRAINT DF_Van_IsActive DEFAULT 1
);

CREATE TABLE dbo.VanPosition (
    VanId         int          NOT NULL CONSTRAINT FK_VanPosition_Van REFERENCES dbo.Van (VanId),
    RecordedAtUtc datetime2(0) NOT NULL,  -- when the GPS fix was taken
    ReceivedAtUtc datetime2(0) NOT NULL CONSTRAINT DF_VanPosition_Received DEFAULT SYSUTCDATETIME(),
    Latitude      decimal(9,6) NOT NULL,
    Longitude     decimal(9,6) NOT NULL,
    SpeedKmh      smallint     NULL,
    CONSTRAINT PK_VanPosition PRIMARY KEY CLUSTERED (VanId, RecordedAtUtc)
        WITH (IGNORE_DUP_KEY = ON)
);
```

The primary key stores each van's fixes together in time order, which makes the latest-position query and the per-driver reports cheap. With `IGNORE_DUP_KEY = ON`, a re-sent fix is skipped with a warning instead of failing the upload, so the tablet can retry safely. Take `RecordedAtUtc` from the GPS fix rather than the tablet's own clock, which can drift.

**Latest position per van**

```sql
SELECT v.VanId, v.Registration,
       p.RecordedAtUtc, p.Latitude, p.Longitude, p.SpeedKmh,
       DATEDIFF(SECOND, p.RecordedAtUtc, SYSUTCDATETIME()) AS SecondsSinceFix
FROM dbo.Van AS v
OUTER APPLY (
    SELECT TOP (1) vp.RecordedAtUtc, vp.Latitude, vp.Longitude, vp.SpeedKmh
    FROM dbo.VanPosition AS vp
    WHERE vp.VanId = v.VanId
    ORDER BY vp.RecordedAtUtc DESC
) AS p
WHERE v.IsActive = 1;
```

That's one index seek per van, reading one row each, so it should stay in the tens of milliseconds however large the history gets. Avoid the common `ROW_NUMBER() OVER (PARTITION BY VanId ...)` version: it usually reads the whole table, and you'll be adding millions of rows a day. If this ever does get slow, the next step is a small table with one row per van, updated on each insert. I wouldn't start there.

`SecondsSinceFix` lets the map grey out vans that have gone quiet, which matters for the alert.

**The 20-minute alert.** A van in a dead zone sends nothing, so a rule like "no new position for 20 minutes" would fire for every van crossing the hills. I'd treat these as two conditions: *stopped* means fixes keep arriving but all within, say, 50 metres for 20 minutes; *silent* means no fixes at all. Show silent vans on the map, but don't raise the stopped alert for them. Also, what makes a stop expected: depots, scheduled drops, breaks? Where would the alert get that from?

**Volume.** About 5.8 million rows a day, roughly 175 million a month, somewhere around 10 GB a month. Azure SQL copes with that, but nothing removes it yet. Payroll needs monthly totals, not every point, so one option is to keep raw fixes for a few months and per-driver daily summaries for as long as payroll requires. This is also a record of where named people were, so check how long you're allowed to keep it.

**Payroll.** Two things to settle before writing the reports:

1. How is a driver tied to a van? If drivers swap vans, you need a shift record, for example the driver logging in on the tablet.
2. What do "mileage" and "hours on the road" mean to payroll? GPS distance or the odometer? First-to-last movement, engine time, or logged-in shift? Each gives a different number. And because fixes upload late, the month-end run should wait until every van has synced past the end of the month.

## P3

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

## P4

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
