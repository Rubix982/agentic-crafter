**1. Decide whether to build at all.** Webfleet, Samsara, Geotab and others sell fleet tracking that runs on tablets. My rough guess is $15–30 per van per month, so $30–60k a month for 2,000 vans. The books disagree on this. Evans says off-the-shelf parts are "usually not worth the trouble" (DDD, p. 356). Accelerate only argues for building *core* software yourself (p. 88), and your core is delivery, not tracking. I lean towards buying, unless your payroll rules won't fit a product. That's your call.

If you build:

**2. Size.** One GPS position per van every 10 seconds is about 200 writes per second at peak, or roughly 200M rows and 20 GB a month. Use one managed PostgreSQL database with the PostGIS add-on, split into monthly partitions, and one application. You don't need Kafka, microservices or a data warehouse. Run reports on a read-only copy of the database (DDIA p. 92).

**3. Tablets store positions, then send them.** Save every position on the tablet and upload in batches. Number each van's positions in order, so the database rejects duplicates and re-sent uploads do no harm (DDIA p. 517). Keep three times for each position: when GPS recorded it, when the tablet sent it, and when the server received it. Tablet clocks drift or get changed (DDIA p. 471). Always sort and count by when a position was recorded, never by when it arrived.

**4. Live map.** Push updates to dispatchers over WebSocket (SDI ch. 12). Show how old each position is, and show each van in one of three states: moving, stopped, or *no signal since 14:05*. When a van comes back into coverage, only its newest position updates the map. The saved-up positions go into the history (AWS Builders' Library, queue backlogs).

**5. Stop alerts are the hard part.** The server can't tell a stopped van from one in a dead zone (DDIA p. 281). So the tablet should detect stops itself and send a small "still here" signal while parked. Alert when a stop lasts over 20 minutes and isn't at a planned stop, a depot or an approved break place. Show "no signal" as a separate, lower-priority state. Later, use the history to map known dead zones. Before dispatchers see any alerts, run them silently for a week and count the false ones (SRE Workbook p. 163).

**6. Payroll reports: late is better than wrong.** "Stale data is almost always better than incorrect data" (SRE Workbook p. 284). Close each month only after a few days' wait, and list any vans whose tablets haven't finished uploading. Don't quietly underpay anyone. Each run writes a new version of the report, so reruns give the same result (DDIA p. 414). Alert if the job didn't run (Kubernetes CronJob docs). Filter out GPS jitter, or parked vans will gain mileage. Fill coverage gaps along the roads, not as straight lines. Record which driver had which van, and when. Store times in UTC and report in local time, and watch the nights the clocks change.

**7. Privacy.** Driver locations are personal data. Track only during shifts. Build the job that deletes old tracks into the first release (Release It! p. 124), and limit who can see a driver's history (BSRS ch. 5).

**8. First step.** Get one real van showing on a live map, deployed automatically (GOOS p. 32). Spend a day watching the control room first (Pragmatic Programmer p. 204).

**Open questions** (all undecided):
- **Build or buy.** Everything else depends on it.
- **What makes a stop "unexpected".** This needs route data from dispatch.
- **What "hours on the road" means:** logged in, engine on, or moving. Payroll and drivers need to agree.
- **How long to wait before closing a month.**
- **How long to keep tracks.** Ask your legal advisers.

**Left out on purpose:** sharding, running in several cloud regions, streaming platforms and a data warehouse. At 200 writes per second none of them pays off.

**Not covered by the design cards:** laws on monitoring employees, matching GPS positions to roads, and tablet battery life.

For points 3 and 6 I read the cited pages in the books themselves. The other citations rely on checks made when the design cards were written.