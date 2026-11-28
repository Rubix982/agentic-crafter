# Fleet tracking: design recommendation

## Build or buy first

Live maps, idle alerts and mileage reports are what commercial fleet-tracking products sell, and some of them run as an app on tablets you already own. Get two or three quotes before building. Compare a per-van monthly fee times 2,000 against several months of your team's time plus ongoing support. Building makes sense if the quotes are high, or if your "unexpected stop" rule or payroll rules depend on your own data in ways a product won't fit. The rest of this assumes you build.

## Assumptions

- Android tablets, managed centrally (MDM) and powered in the van.
- Drivers log in per shift and sometimes change vans.
- Vans run 10–12 hours a day.
- Payroll accepts a file export.

## Architecture

Four pieces your team can run: a tablet app, an ingest API, one managed PostgreSQL database with PostGIS, and a web app for dispatchers. No streaming platform, no microservices.

At one position every 15 seconds while moving, 2,000 vans send about 130 positions a second, roughly 5 million rows a day. A managed Postgres instance handles that if the positions table is partitioned by day. Your team's SQL experience covers most of the system.

**Tablet app.** This is where poor coverage is handled, and it is the part most likely to go wrong. GPS works without mobile signal; only the upload has to wait.

- Write every fix to local storage first, with GPS time (not the tablet clock), a sequence number, speed and accuracy.
- Upload in batches when there is signal, and delete locally only after the server confirms. Keep several days of buffer.
- When stationary, send a heartbeat every minute or two so the server can tell "stopped" from "no signal".
- Driver login and logout at shift start and end. This is what ties positions to a driver for payroll.
- Run as a foreground service, locked in via MDM. Android's battery management killing background apps is a common cause of silent gaps.

**Ingest API.** A small HTTPS service behind your cloud provider's API gateway, with one credential per tablet. It inserts a batch and returns the highest sequence number stored. Make inserts idempotent on (van, sequence) so a retried upload never double-counts miles. You don't need a message queue at first: the tablets already buffer, and they retry if the API is down.

**Live map.** A web page that polls a one-row-per-van "latest position" table every 5–10 seconds. At 2,000 rows this is much simpler than websockets and fast enough for a control room. Use marker clustering and colour vans by state: moving, stopped, alerting, no signal. Check the licence and cost of your map tile provider.

**Stop alerts.** On each incoming position, update the van's state: if it is still within about 100 m of where it stopped, keep its "stopped since" time; otherwise reset it. A job every minute raises one alert per stop when a van has been stopped for more than 20 minutes, is outside every expected place, and was heard from recently. Dispatchers acknowledge alerts in the app. A van that has gone silent gets a "no signal" status and never a stop alert. Data that arrives late, after a dead zone, updates history and reports but should not fire a stale alert on the live screen.

**Payroll reports.** A nightly job writes per-shift mileage and hours to a summary table. The month-end report is a SQL query over that table, exported to payroll. Supervisors can check figures daily instead of finding problems on the 31st. Corrections go in as separate records with who made them and why, never as edits to raw data, so every payslip figure can be traced back to positions.

## Decisions for you

1. **What counts as "unexpected".** This rule decides whether dispatchers trust the alerts. A reasonable start is: anywhere outside depots, today's delivery addresses (if your routing or order system can supply them), and known break spots, plus an "on break" button for drivers. Expect several weeks of tuning after launch.
2. **What "hours on the road" means.** Logged-in time, moving time and time away from the depot give different numbers. Payroll or HR must define it, including what happens when data is missing, and check which working-time rules apply to your drivers.
3. **How mileage is measured.** Summing distances between GPS points overcounts while parked, because the position drifts, and undercounts wherever fixes are missing, because it draws a straight line across the gap. Filter out low-accuracy and stationary points, and flag shifts with long gaps. I would also have drivers record the odometer at shift start and end as a cross-check, and agree in advance which figure wins when they differ.
4. **Month-end cutoff.** A tablet that was offline can deliver data days late. Close the month a few days after it ends, then lock the report.
5. **Driver privacy.** This is personal location data, and GDPR applies if you are in the UK or EU. Decide how long raw positions are kept (dropping old daily partitions makes this easy), whether tracking stops at logout, and who can see history. Tell drivers, and any union, before going live.

## Watch out for

- Dead zones that look like stops. Test the whole system on your worst rural route before rollout.
- If pay depends on recorded miles or hours, some drivers will try switching the tablet off. Log app-off and GPS-off events.
- Shifts that cross midnight, and daylight-saving changes. Store all times in UTC.
- Monitoring from day one: vans not reporting, ingest errors, database growth.

## Order of work

Tablet app and ingest on 20 vans first, then the map, then stop alerts with a conservative list of expected places. Build the reports last, and run them alongside your current payroll process for a month or two before payroll relies on them.
