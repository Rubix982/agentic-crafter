## Design decisions and trade-offs

1. **Build or buy.** Off-the-shelf fleet-tracking software already does live maps, stop alerts and mileage reports. But you pay per van, which adds up across 2,000 vans, and your payroll rules may not fit it. Building gives you control, but a team of four then runs a system that must work around the clock. Get quotes before you commit.

2. **How tablets send data.** HTTPS uploads in batches are simple and familiar to your team. MQTT through your cloud's managed IoT service uses less mobile data and battery, but it's a new skill. Running your own message broker (MQTT or Kafka) is too much work for four people.

3. **What happens offline.** Dropping data when there's no signal is simple, but it breaks mileage. Storing points on the tablet and sending them later keeps the data complete, but it arrives late and out of order.

4. **Where data is stored.** One managed PostgreSQL database, or a streaming platform plus a time-series database plus a data warehouse. With 2,000 vans sending a position every 10 seconds, that's about 200 writes per second, or around 17 million rows a day. PostgreSQL handles that easily. Several databases would buy scale you don't need.

5. **How stops are detected.** A stream-processing engine (such as Flink) is elegant but hard to learn. A small background program plus one database table holding each van's current state is simple, easy to debug, and enough at this size.

6. **Where mileage comes from.** GPS needs no extra hardware, but it's noisy and has gaps in dead zones. Odometer readings are accurate, but need either a connection to the vehicle's diagnostic port or drivers typing them in. Payroll needs figures that are accurate and can be checked later.

7. **How the map updates.** Push connections (WebSockets) are instant but add moving parts. Having the map ask for new positions every 5 seconds is trivial for a handful of dispatchers.

## Recommended design

**Tablet app.** Record a position every 10 seconds when moving and every 60 seconds when stopped. Tag each one with van, driver (from shift login), time on the device, a sequence number and speed. Save to a small local database (SQLite) first, then upload in batches whenever there's signal. Run the app as an Android foreground service so the operating system doesn't shut it down.

**Receiving data.** An HTTPS endpoint behind your cloud's API gateway feeds a managed queue. A worker reads the queue and writes to managed PostgreSQL, with tables split by month. Ignore any repeat of the same van and sequence number, so tablets can safely resend. Keep a separate table with each van's latest position for the map.

**Alerts.** Each van is either **moving**, **stopped** or **signal lost**:
- "Stopped" means within about 50 m for 20 minutes, using the tablet's own clock, and outside the places a van is expected to stop (depots, planned stops, approved break spots).
- Knowing what's "unexpected" needs stop data from your route-planning system. That link is the real integration work.
- Always show "signal lost" separately, never as a stop. Otherwise rural routes will flood dispatchers with false alarms.
- When a van comes back into coverage, its stored data may trigger an alert after the fact. Mark these as late.
- Dispatchers acknowledge each alert, and every action is logged.

**Live map.** A web app on a commercial map service, asking for the latest positions every few seconds. Grey out vans whose position is out of date.

**Reports.**
- Each night, build a daily summary per driver. If late data arrives for a day, recalculate that day.
- Fill GPS gaps using a routing service, and cross-check against odometer readings taken at the start and end of each shift.
- Agree with payroll what "hours on the road" means: from shift login, engine on, or actual moving time.
- The monthly report adds up the daily summaries. Once payroll closes, lock the month and record any later corrections as adjustments.

**Running it.** Use managed cloud services only, define the setup in code (infrastructure as code), and monitor queue backlog and tablets that have gone silent.

**Legal.** You're tracking employees' locations and using the data for pay. Check your local privacy and employment rules, and set limits on how long you keep location data.

This fits your team: one SQL database, a queue, small background programs and scheduled jobs, with no unfamiliar technology to learn.