# Design recommendation: live van map, stop alerts, payroll reports

## First, price the off-the-shelf option

Live maps, idle alerts and per-driver mileage reports are the core of commercial fleet telematics products, and some of them run on tablets you already own. Nothing here is unique to your business, and a control-room system that must work every day is a lasting operating load for a four-person team. Spend two weeks testing two or three products against your payroll format and your dead zones. Build if they fail on cost, payroll fit, or how they handle tablets that go offline. The rest of this assumes you build.

## Size

At one position every 15 seconds, 2,000 vans produce about 130 position rows per second at peak, roughly 5 million rows per 10-hour day, and something like 15–30 GB a month including indexes. On the other side, a few dozen dispatchers read the latest position of 2,000 vans. One application and one managed PostgreSQL database carry this easily, and that matches what your team already knows. You don't need Kafka, stream processing, microservices or a time-series database unless you move to per-second positions or ten times the fleet.

## The design

**Tablet: store and forward.** The app saves every GPS fix locally with its GPS timestamp and a per-device sequence number, uploads in batches, and deletes points only after the server confirms them. This is what makes rural routes work. It also means points arrive late, out of order, and sometimes twice, and everything downstream has to expect that. If you don't control the tablet software, check now that it buffers. If it doesn't, rural mileage will be wrong and nothing on the server can repair it.

**Ingest.** One HTTPS endpoint takes a batch, inserts with `ON CONFLICT DO NOTHING` on (device, sequence), updates a one-row-per-van `latest_position` table when the incoming point is newer, and replies only after the commit. A tablet can therefore retry any batch safely. Each tablet gets its own credential that you can revoke.

**Live map.** A web page polls `latest_position` every 5–10 seconds; a 2,000-row read doesn't need websockets. Each van shows how long since it was last heard from, so a van in a dead zone looks different from a van that is moving.

**Stop alerts.** A background job in the same application runs every minute and keeps each van's state: moving, stopped since T, or silent since T. It alerts when a van has been stopped for 20 minutes away from an expected place.
- No data is not a stop. Show silence as "out of contact" rather than raising a stop alert.
- Use GPS time, not arrival time. A stop that only shows up in a late upload is recorded, but not raised to a dispatcher as if it were happening now.
- Keep the 20 minutes and the list of expected places (depots, today's delivery addresses, break areas) as editable data. They are policy and will change.
- Run the job on one instance at a time (a Postgres advisory lock is enough) so alerts aren't raised twice, and let dispatchers acknowledge alerts.

**Payroll reports.** Each night, summarise the raw points into per-driver, per-day mileage and hours. The monthly report is the sum of those days, exported in payroll's format. This needs a record of which driver was in which van and when, ideally from a login on the tablet.
- Late data: close the month a few days after it ends, and only once every van has synced past midnight on the last day. Freeze what goes to payroll; corrections found later become adjustments in the next month.
- GPS mileage is approximate. It under-counts across coverage gaps and over-counts from position jitter while parked. Filter the jitter, and check totals against odometer readings drivers enter at shift start and end.

**Growth.** Partition the raw points table by month and drop old partitions on a schedule. The daily summaries are small; keep them as long as you keep payroll records.

**Operations.** Managed Postgres with a standby and point-in-time recovery, and two app instances so deploys don't take it down. Infrastructure, configuration and database migrations live in version control with automated deploy and rollback. Monitor from outside with three things: a count of vans heard from in the last 5 minutes (a sudden drop means ingest broke, since the fleet doesn't all stop at once), a heartbeat from the alert job, and a test device posting a known route.

## Decide before building

1. What "hours on the road" means for payroll: tablet login to logout, engine on, or time moving. Dispatch and payroll may each mean something different by it. Also, is anyone paid on mileage, or is it only reported?
2. What counts as an expected stop, and can you read today's route stops from an existing system?
3. How long to keep raw location history, and who may see it. It is personal data about drivers. Depending on your jurisdiction you may need a privacy assessment and to consult drivers or their representatives. Stop recording when a driver is off shift, especially if vans go home overnight.
4. How much downtime the control room can accept. I've assumed a few minutes without the map is tolerable and losing payroll data is not, which is why the tablets buffer and the database has a standby.

## Security

The live map tells a thief where loaded vans are, and payroll figures are worth tampering with. Use your company sign-in with separate dispatcher, payroll and admin roles, keep an audit log of changes to reports and driver assignments, and restrict location history to the roles that need it.

## First slice

Twenty pilot vans, one of them on a rural route, sending buffered positions to the live map. Deploy it through the real pipeline and test it by replaying recorded GPS traces, including an offline gap, through the real HTTP endpoint. Add stop alerts next. Then add reports, and run them for two months alongside however payroll gets these numbers today, comparing the two before switching over. Build this first version to keep and grow, not to throw away.
