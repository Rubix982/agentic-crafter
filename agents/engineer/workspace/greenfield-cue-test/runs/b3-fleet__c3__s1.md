# Van tracking: design recommendation

## First: build or buy?

Live maps, idle alerts and per-driver mileage reports are what commercial fleet-telematics products already sell. The only parts that look specific to you are your definition of an "unexpected" stop and the payroll export. Before committing four people, price two or three of those products. If you still build, here is how I would do it.

## Size: small

Assume a position every 15 seconds per tablet over a 10-hour shift. That is about 130 writes a second at peak, about 5 million rows a day, and roughly 20 GB a month. The readers are a few dozen dispatchers. One PostgreSQL database handles this easily. Message brokers, stream processors or microservices would cost a four-person team more than they return.

So: one program, split into modules in the code, running on your cloud's managed container service (two instances, so a deploy doesn't blank the map), with managed PostgreSQL that has a standby in a second zone and point-in-time recovery. The reports are SQL, which suits your team.

## Design for patchy coverage from day one

Rural dead zones shape most of the design.

- **Tablets buffer, then upload in batches.** Each position carries the GPS fix time and a per-tablet sequence number. The tablet deletes a point only after the server confirms it, and a unique key on (tablet, sequence) makes resending harmless. A server outage then looks exactly like a dead zone and needs no separate handling.
- **Retries back off with random jitter, and batch size is capped**, so 2,000 tablets reconnecting at once don't arrive as one spike.
- **Calculations use fix time, not arrival time.** Data from a rural stretch may arrive an hour late.
- **"Stopped" and "silent" are different states.** A quiet van in a dead zone is not a stopped van. The map shows each van's data age ("last seen 12 min ago"), and silence alone never raises a stop alert. Whether long silence deserves its own alert is for dispatchers to decide.

## Components

1. **Ingest endpoint.** Accepts a batch over HTTPS, checks the tablet's own credential, inserts, and returns the highest sequence stored. It does nothing else, so it stays fast.
2. **Live map.** A latest-position-per-van table updated on insert; browsers poll it every 5–10 seconds. That is simpler than websockets and fresh enough for dispatch.
3. **Stop detector.** A job every minute updates each van's state (moving / stopped since T / silent since T) and opens an alert after 20 minutes stopped (within, say, 100 m, to allow for GPS drift) somewhere not expected. Dispatchers acknowledge or snooze alerts. If a late batch reveals a stop that has already ended, record it but don't alert.
4. **Reports.** A nightly job builds per-driver daily totals, recomputing any day that received late data. At month end a person reviews and signs off the report before export. A signed-off month is locked; later corrections go in as adjustments.

## Decide before building (my assumptions in brackets)

- **Can you change the tablet app?** [Yes.] Buffering depends on it. If the tablets run a vendor app that drops points when offline, the reports will be wrong for rural routes and the design has to change.
- **What is an "unexpected" stop?** [You can supply depot locations and each day's delivery addresses, and drivers can mark breaks on the tablet.] Without that, expect many false alerts, and tune the rules with dispatchers.
- **What do "mileage" and "hours on the road" mean for payroll?** Engine time, moving time, or shift start to end? GPS distance is noisy: drift adds distance while parked, and gaps understate it. Filter the drift, and compare against odometer readings on a sample of vans before trusting it. Get the definitions from payroll and HR in writing.
- **How is a driver linked to a van?** [Drivers log in on the tablet at shift start.] Reports are per driver but positions are per tablet, so mid-shift van swaps must be handled.
- **Availability.** [About 99.5% for the map and alerts during operating hours; reports can be a day late without harm.]

## Watch out for

- **This is employee tracking.** The location history of named drivers is personal data, and many jurisdictions require notice, consultation and limited retention. Don't record off shift. Set retention now: for example, raw positions for a few months, daily totals for as long as payroll records must be kept, and old monthly partitions dropped on a schedule. Raw positions are also what piles up fastest.
- **Access.** Live van locations interest thieves. Use company sign-on with two-factor login for control-room users, restrict a driver's historic tracks to named roles with access logged, and give each tablet its own revocable credential.
- **Silent failure.** A crashed stop detector looks like a quiet day. Show "alerts last checked N seconds ago" on the dispatcher screen, and run a test device that posts a known track, so you can see from outside that points reach the map and a planned stop raises an alert.
- **The map provider.** Base map tiles come from an outside service. If it fails, dispatchers should still get a plain list of vans with location and last-seen time.
- **Payroll accuracy.** Run the reports alongside the current payroll process for one or two months before switching over.

## First slice

One tablet posts positions, they are stored, and the van appears on the map, deployed by an automated pipeline to the real cloud environment with configuration kept outside the code. Next, put the tablet in airplane mode for 30 minutes and check that the points arrive once each, in order. Then stop detection, tested by replaying recorded tracks with dead-zone gaps against a controllable clock. Build the reports last, but start the conversation about payroll definitions now, because it will likely take longer than the code.
