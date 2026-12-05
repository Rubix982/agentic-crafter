I'd start by pricing an off-the-shelf product before building anything. If you do build, the tablet app's offline buffering is the hard part. The rest suits a four-person SQL team.

**1. Price the off-the-shelf option first.** Fleet telematics products (Webfleet, Samsara, Geotab, Verizon Connect) already offer a live map, stop and idle alerts, mileage and hours per driver, and buffering through dead zones. Expect roughly $15–35 per van per month, or about $0.4–0.8M a year for 2,000 vans. Units wired into the van also read the odometer and ignition, which payroll will trust more than GPS. Try one on 50 vans. Build only if the subscription costs more than your team's time, or if the alerts must use your own route data.

**2. Overall shape (if you build).** One position every 15 s while moving comes to about 130 writes a second at peak and about 5M rows a day. One managed PostgreSQL database with PostGIS handles that. Split the positions table into monthly partitions, so dropping old months is how you delete old data. Run one application covering intake, the map and the scheduled jobs. You don't need microservices or a streaming platform.

**3. Tablet app (the hard part)**
- Save every position on the tablet before sending it. Give each one a sequence number and the GPS position's own timestamp, which comes from the satellites; tablet clocks drift or get changed. The server adds the time it received each one.
- When signal returns, send the newest position first for the map, then the backlog in batches.
- The server ignores duplicates by keeping (tablet, sequence) unique, so resending is harmless.
- After a failed send, wait longer each time with a random extra delay. Otherwise, after any server outage, 2,000 tablets reconnect at the same moment and knock it over again.
- Drivers log in and out of shifts on the tablet. That links each position to a driver and stops tracking off-shift. Test the app with the network switched off.

**4. Live map.** Keep a table with one row per van holding its latest position, updated as positions arrive. The dispatchers' browsers re-fetch it every 10 s. 2,000 rows is small, so WebSockets aren't needed. Show each van as moving, stopped, or **out of contact** ("last seen 14 min ago").

**5. Stop alert**
- A job runs every minute and checks all 2,000 vans the same way, whether anything changed or not.
- "Stopped" means positions keep arriving but stay within about 100 m for 20 minutes. Depots, planned delivery stops (areas taken from the route plan) and scheduled breaks don't count. Store these exceptions as data that dispatchers can edit.
- A van that has gone silent is not a stopped van. In a rural dead zone you can't tell which it is, so show it as out of contact rather than raising the alert.
- Allow one alert per van per stop, so the job running twice can't alert twice. Raise an alarm if the job itself hasn't run for 3 minutes; otherwise a dead job looks like a quiet day.
- Before turning it on, run it silently for a week or two. Count how many alerts dispatchers would have received and tune it. An alert that fires too often gets ignored.

**6. Payroll reports**
- Never edit the raw positions. A nightly job works out each driver's distance and hours per day. It filters out GPS drift while the van is parked, and fills and flags gaps in the data. Recalculate a day when late data arrives for it.
- Store times in UTC, but draw day and month boundaries in local time.
- Wrong figures are worse than late ones. Close the month after a cutoff, for example the 3rd. First, give supervisors a list of driver-days with gaps or missing logouts. Record corrections as separate adjustments that say who made them and why. Let drivers see their own daily figures, which heads off disputes.
- With daily totals already stored, month-end is a simple sum on the same database. You don't need a separate reporting database.

**7. Privacy.** Tracking employees means handling personal data. Decide how long to keep it (for example, raw tracks for 6 months and payroll figures as long as the law requires) and limit who can view past routes. In the EU or UK, do a data protection impact assessment and consult staff representatives.

**Open questions**
- What does payroll count as "hours on the road": time logged in, engine on, or actually moving?
- Will payroll accept mileage from GPS, or does it need the odometer?
- Where do planned stops come from, and can you read them from that system automatically?
- In the EU, if any vans are over 3.5 t, the tachograph is the legal record of driving hours, not your app.

Sources: Kleppmann, *Designing Data-Intensive Applications* pp. 469–471, 517; *SRE Workbook* pp. 163, 233, 284; AWS Builders' Library, "Reliability, constant work…"; Kubernetes CronJob documentation.