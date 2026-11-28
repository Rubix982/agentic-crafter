# Fleet tracking: design recommendation

## Summary

Build one web application on one managed PostgreSQL database, in the cloud you already use. The load is small: 2,000 vans reporting every 15 seconds is about 130 position writes per second, easy for one database server. The hard parts are elsewhere. Rural dead zones mean positions arrive late and out of order, and the payroll report must be correct and defensible when a driver disputes it. Design around those two and keep everything else plain. You don't need message queues, microservices, stream processing or a time-series database, and your team already knows SQL.

Before committing, spend a week pricing commercial fleet-telematics products. Live maps, stop alerts and per-driver mileage reports are what they sell. If one matches your payroll definitions, buying is probably cheaper for a four-person team than building and running this. What follows assumes you build.

## Getting data in

The tablet records a fix every 15 seconds while moving, less often when parked, and writes it to a local queue before sending anything. It uploads batches over HTTPS whenever it has signal. Each point carries van, driver shift, GPS timestamp, a per-device sequence number, position, speed and accuracy. The server stores the batch and replies with the highest sequence number stored; the tablet deletes up to that. Because the server ignores sequence numbers it already has, retries are safe and a flaky connection cannot double-count mileage. Retries back off randomly, so tablets reconnecting after an outage don't all arrive at once.

After a dead zone, the tablet sends its newest point first and the backlog after, so the map is current at once.

Use the device's GPS time, never arrival time, for any duration or distance.

## Storage

Managed Postgres with PostGIS, with automated backups and point-in-time recovery. Three main tables:

- `positions`: every point, partitioned by month. About 5 million rows a day, roughly 10–20 GB a month. Dropping old partitions is how growth is limited.
- `van_latest`: one row per van, updated on ingest. The map reads only this.
- `shift_summary`: computed miles and hours per shift, data gaps, the rule version used, and any manual correction with who made it and why.

Because tablets keep their own queue, a server outage loses no positions; they arrive when it is back. One region is enough.

## Live map

The browser polls `van_latest` every 5 seconds; even 50 dispatchers polling 2,000 rows is a light load. Polling is simpler than websockets and easy to replace later. Each van shows "last heard N minutes ago", and an out-of-contact van is drawn differently.

## Stop alerts

A job in the same application checks every minute. A van counts as stopped if it has reported throughout the last 20 minutes and every fix lies within about 100 m. Whether a stop is *unexpected* needs your definition: probably not at a depot, customer drop or known break spot, and not during a scheduled break. If your routing system knows planned stops, read them; otherwise start with geofences that dispatchers can add to.

**No data is not the same as stopped.** A van in a dead zone sends nothing for 20 minutes and would trip a naive check. Treat "out of contact" as a separate state with its own, longer threshold. When a backlog reveals a stop that has already ended, record it but don't raise a live alarm.

## Monthly payroll report

Agree with payroll and HR, in writing, before coding:

- What "hours on the road" means. Login to logout? First movement to last? Do breaks count?
- Which mileage is official. GPS distance undercounts across gaps and overcounts from parked jitter. I'd have drivers record the odometer at shift start and end, treat that as official, and flag shifts where GPS distance disagrees.

Compute each shift's summary once it closes and all its data has arrived (the logout message states the last sequence number), and recompute if late data turns up. At month end, wait a few days for stragglers, build the report from `shift_summary`, have a supervisor review flagged shifts, lock the month and export a file to payroll. Storing the rule version with each summary lets you reproduce a disputed figure exactly, months later.

## Security and privacy

Driver location is personal data. Record only during shifts, tell drivers what is collected and why, and set retention: say 12 months for raw positions, and longer for shift summaries as payroll law requires. Live van locations interest thieves, so the map sits behind company login, each tablet has its own revocable credential, and editing payroll figures is a separate permission from viewing the map.

## Knowing it works

Watch from outside: how many on-shift vans reported in the last 5 minutes (a sudden fleet-wide drop means ingest is broken), the delay from GPS timestamp to stored, whether the alert job ran in the last 2 minutes, and, before each payroll run, how many shifts have gaps or missing odometer readings.

## First slice

A few tablets, one on a rural route, sending buffered positions to the real ingest endpoint and appearing on the map with "last heard". Ship it through an automated deploy with rollback from day one, and test with recorded tracks that include a dead zone. Then add shift login, stop alerts, shift summaries and the report. This version is meant to be kept.

## Assumptions and open questions

- I've assumed you control the tablet software and can add offline buffering and driver login. Confirm this first; everything above depends on it.
- A tablet dead for a whole shift needs a manual entry path.
