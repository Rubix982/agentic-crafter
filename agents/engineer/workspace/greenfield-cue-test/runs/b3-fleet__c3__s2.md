# Van tracking: design recommendation

## In short

Build one web application on one managed PostgreSQL database, plus a small tablet app that saves every GPS fix locally and uploads it when it has signal. The load is small for one machine. The hard parts are not losing or double-counting positions on rural routes, telling "stopped" apart from "out of signal", and defining "unexpected stop" and "hours on the road" precisely enough for payroll.

## Decide first: buy or build?

Live maps, geofence alerts and per-driver mileage reports are standard features of commercial fleet telematics services. Price one first. Build only if your payroll rules or dispatch process would need heavy workarounds in a product. The rest assumes you build.

## Sizing (assumed)

One fix every 10 seconds, vans in service about 10 hours a day: about 7 million rows and roughly 1–1.5 GB a day with indexes, so about 500 GB for a year of history. Tablets upload batches every 30–60 seconds, so under 100 requests a second even when many vans leave a dead zone at once. A few dozen dispatchers.

One modest Postgres server carries this. Your team knows SQL, so stay there and add PostGIS for distance and "inside this area" queries. No message broker, streaming platform or time-series database is needed.

## Shape of the system

One codebase, two processes: a web process (tablet upload endpoint, dispatcher map, admin screens) and a worker (alert checks, report jobs). Keep ingest, map, alerts and reporting as separate modules in the code.

Run two small web instances behind the cloud load balancer, with managed Postgres, a standby and point-in-time backups. Because tablets hold data until the server confirms it, an outage delays positions but loses none; the real cost is dispatchers being blind. I assume about 99.5% availability during operating hours is enough.

Watch it from outside: a spare tablet in the office posts fixes, and a check alarms if its dot goes stale. Also alarm when far fewer vans report than usual for the time of day.

## The tablet: store and forward

Each fix is saved on the tablet with its GPS timestamp, uploaded in batches, and deleted only after the server acknowledges it. A unique constraint on (device, GPS timestamp) makes retries and re-sends harmless. Store both GPS time and arrival time, since late batches are normal.

If nobody on the team has built a mobile app, this is the project's biggest risk; check whether your tablet-management vendor offers a tracking agent, or budget for a contractor.

## Live map

Keep a "latest position per van" table, updated only when an incoming fix is newer than the stored one, so a late backlog doesn't move vans backwards. The browser polls all 2,000 positions every 5–10 seconds; one small JSON response, simpler than websockets.

Show each position's age. A van with no fix for three minutes should look different ("no signal since 14:05") from one that is stopped. Background map tiles come from an outside provider; check its licence and pricing for screens open all day.

## Stop alerts

The worker runs every minute. A van is stopped when its fixes stay within about 100 m; after 20 minutes it raises one alert, with a state (open, acknowledged, closed), unless the place is expected.

"Unexpected" needs defining. Start with places dispatchers edit themselves: depots, fuel stations, regular customers, break areas. If planned stop lists exist in another system, read them through a small adapter later.

Operations must decide two cases. A van out of signal cannot be seen to stop: do you want a separate "silent for N minutes" alert, suppressed in known dead zones? When a backlog shows a van stopped 25 minutes inside a dead zone, is a late alert useful or noise?

## Monthly payroll reports

Mistakes here cost money and trust, so be strict.

- GPS belongs to the van; pay belongs to the driver. Drivers log in and out on the tablet at shift start and end, and that record turns van tracks into driver figures.
- Get written definitions from payroll. Is "hours on the road" logged-in time, moving time, minus breaks? GPS distance overstates with jitter at standstill and understates through tunnels; ignore movement below a small speed, and consider odometer readings at shift start and end as a cross-check.
- Compute a daily summary per driver each night, so errors are spotted during the month.
- Run the monthly report a few days after month end, and flag drivers whose tablet hasn't uploaded past month end.
- Once sent, the report is frozen. Corrections are new adjustment lines.

## Data growth, security and personal data

Partition positions by month and drop partitions past retention. Driver location tracking is regulated in many places and may need agreement with a works council or union; I assume 13 months of raw positions, with daily summaries kept longer.

Live van locations are useful to thieves. Use company single sign-on with two-factor login for dispatchers, and restrict historical trails to a few roles. Give each tablet its own credential so a lost one can be revoked, and rate-limit uploads per device.

## First slice and rollout

1. One tablet sends a position, it is stored, a dot appears on the map, deployed through an automated pipeline with versioned configuration.
2. Offline buffering: airplane mode for an hour, then check every fix arrives exactly once.
3. Stop alerts, tested by replaying recorded tracks against a controllable clock.
4. Daily summaries and the monthly report, checked against a month of existing records.

Pilot with 20–50 vans, including your worst rural routes, before all 2,000.

## Open questions

- Does a tablet app exist, and who maintains it?
- Payroll's exact definitions of mileage and hours.
- Do planned routes or stop lists exist anywhere?
- Retention period and employee-monitoring rules.
