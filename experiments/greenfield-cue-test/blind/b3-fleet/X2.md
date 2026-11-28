# Recommendation: van tracking and payroll reports

## Summary

The scale is modest and fits a four-person SQL team: a tablet app that buffers positions when offline, one HTTPS ingestion endpoint, managed PostgreSQL with PostGIS, a scheduled SQL job for stop alerts, a web map, and nightly report jobs. Before building, get quotes from commercial fleet-telematics vendors, because everything you describe is their core product.

## Build or buy

Vendors such as Samsara, Geotab and Webfleet sell live maps, stop alerts and per-driver mileage reports off the shelf, priced per van per month. Compare that recurring fee with the cost of four people maintaining your own system. Building makes sense if you want to reuse the tablets, need tight integration with your dispatch or payroll systems, or the quotes are high. The rest assumes you build.

## Scale

At one position every 15 seconds over a 10-hour shift, 2,000 vans send about 130 points per second, roughly 5 million rows a day and 100–150 million a month. One managed Postgres instance handles that if the positions table is partitioned by month. You do not need Kafka or a dedicated time-series database.

## Components

1. **Tablet app with store-and-forward.** GPS works without mobile signal, so if the app writes every fix to a local queue (SQLite) first and uploads in batches whenever it has signal, poor coverage delays data but does not lose it. Coverage then affects the live map and alerts, while payroll reports still get complete data. Each point carries van ID, driver ID, a per-device sequence number, speed, GPS accuracy and a timestamp taken from GPS time rather than the tablet clock, which can be wrong. Manage the tablets with device management (MDM) and exempt the app from battery saving, so the operating system does not kill it in the background; a killed app looks exactly like a van in a dead zone.

2. **Ingestion endpoint.** A small HTTPS API (a serverless function or container on your cloud) that accepts batches and inserts them. Put a unique key on van and sequence number so resent batches are ignored. Batched inserts absorb the bursts at shift start and when vans regain signal; add your cloud's managed queue in front only if they don't.

3. **Managed PostgreSQL with PostGIS (its geographic extension).** Raw positions partitioned by month; a `van_latest` table with one row per van, which feeds the map; tables for drivers, shifts, known places (depots, customers, approved break spots, as polygons), stops and alerts. Order everything by device timestamp, never arrival time: buffered data arrives late and out of order, and a late batch must not move a van backwards on the map.

4. **Stop-alert job.** A SQL job runs every minute, finds vans whose points have stayed within about 100 m for 20 minutes or more outside any known place, and opens an alert.

5. **Dispatcher web app.** A map (Leaflet, or your cloud's map service) that polls `van_latest` every 5–10 seconds, and an alert list with acknowledge and resolve. Show each van's time since last contact, and grey it out when stale.

6. **Reports.** A nightly job turns raw points into per-driver daily distance, moving time and shift time, and recomputes any day that receives late data. Close the month a few days after month-end, freeze the figures, then export to payroll.

## What to watch

**Stopped versus no signal.** In a dead zone a moving van and a stopped van look the same: no data arrives. Give silence its own status ("no contact for N minutes") instead of treating it as a stop. When buffered data later reveals a 25-minute stop that has already ended, record it as retrospective rather than alerting a dispatcher about the past. Nothing can alert in real time from a van with no signal at all. If prompt alerts in weak-coverage areas matter, the tablet could detect stops itself and send an SMS, which often gets through where mobile data does not.

**"Unexpected" needs a definition.** Most 20-minute stops will be deliveries, loading and breaks. Without a list of expected places the alert will fire constantly and dispatchers will learn to ignore it. You need planned stops per route, ideally from your dispatch system, plus approved locations. Collecting and maintaining that data is harder than writing the alert.

**GPS mileage is imperfect.** Jitter adds phantom distance while parked, and gaps in the record (app killed, tablet off, tunnels) lose distance, since a straight line undercounts a winding road. Filter low-accuracy and stationary points, and estimate road distance across gaps with a routing service. If mileage affects pay or reimbursement, also collect odometer readings, from drivers at shift start and end or from a plug-in vehicle (OBD) reader where your vans support it, and use GPS as the cross-check.

## Decisions for you

- What counts as an "unexpected stop" and as "hours on the road", signed off by operations and payroll. Shift login to logout, engine-on time and moving time give quite different hours.
- Position interval, trading map freshness against mobile data cost.
- Retention: long enough to re-derive a disputed payroll figure, for example 13 months of raw positions.
- Legal and staff review. Location tracking of drivers is personal data in most jurisdictions. Track only during shifts, document the purpose, and involve unions or works councils where they exist.

## Assumptions and open questions

- Tablets are mounted and powered by the van.
- Drivers log in on the tablet, so every point maps to a driver even when vans are shared.
- One control room with a handful of dispatchers.
- Open: do you have a dispatch system with planned stops? Is pay calculated from these figures, or only checked against them? Which country's employment and privacy law applies?
