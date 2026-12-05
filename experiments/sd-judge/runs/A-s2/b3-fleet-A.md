## Consider buying first

Commercial fleet-telematics products such as Webfleet, Samsara and Geotab already provide live maps, idle alerts and per-driver mileage reports. With a four-person team that mostly builds business applications, I'd evaluate them seriously before building anything. Building makes sense if close integration with your own dispatch system is what really matters. If you do build, here's the design I'd use.

## Sizing

2,000 vans sending a position every 15 seconds is about 130 messages per second, or roughly 5 million rows a day. That's modest. You don't need Kafka, stream processing or Kubernetes. Managed cloud services plus PostgreSQL match your team's skills.

## Architecture

**1. Tablet app that stores and forwards positions.** This is the most important part because of the rural coverage gaps.
- Save every GPS reading on the tablet with GPS time, a sequence number, speed and driver ID. Drivers log in at the start of each shift.
- Upload in batches over HTTPS whenever there's signal. Delete local data only after the server confirms it received it.
- Use device-management software to keep the app and the tablet clocks correct.

**2. Data intake.** Use a managed API gateway and a serverless function that pushes data to a managed queue (SQS, Service Bus or Pub/Sub), with a worker writing it to the database. Ignore any reading whose device ID and sequence number you've already stored, so retries and duplicates do no harm.

**3. Database: managed PostgreSQL with PostGIS** (its add-on for map and location data).
- `positions`: raw readings, split into one partition per month, with a retention policy.
- `vehicle_state`: one row per van with last position, last seen time, and stopped-since time. Only update it when a reading is newer than the stored one.
- `geofences`: depots, customer sites and approved rest stops.

Your team already knows SQL, and PostGIS answers questions like "is this van within 150 m of an expected stop?"

**4. Live map.** A web app that reads `vehicle_state` every 5–10 seconds. That's trivial for 2,000 rows and a few dispatchers. Add push updates (WebSockets) later only if needed. Show data age clearly: "last seen 14 min ago" is not the same as "stopped 14 min."

**5. Stop alerts.** Run a job every minute that finds vans that haven't moved more than about 100 m in over 20 minutes, outside expected geofences and planned stops. Dispatchers acknowledge or comment on each alert.
- **"Unexpected" needs data.** You need each day's planned route and stops from your dispatch system. That integration is the real work.
- **No signal isn't the same as stopped.** Show a separate, lower-priority "no signal" status, tuned with known dead zones learned from past data.
- **Don't send late alerts.** When buffered data arrives after the fact, log past stops for review rather than alerting on them.

**6. Payroll reports.** Treat these as accounting data, not just tracking data.
- A nightly job builds trips and shifts per driver from cleaned data. It drops GPS jitter and impossible jumps, and fills coverage gaps using road distance.
- If you can, read mileage from the van's odometer through a plug-in diagnostics (OBD) device. GPS undercounts when there are gaps.
- Agree the definition of "hours on the road" with HR: login to logout, ignition on, and whether breaks count.
- At month end, wait a few days for late uploads. Let supervisors review and correct with a full change history, then lock the month and export it. Keep the raw data so every figure can be recalculated.

## Other requirements

- **Privacy and labour law:** Tracking employees has legal consequences (GDPR, works councils). Track only during shifts, set how long data is kept, and limit who can see it.
- **Operations:** Define the infrastructure in code, use managed backups, and monitor upload delays and tablets that stop reporting.

## Phasing

1. Tablet buffering, data intake and the live map.
2. Stop alerts, once route data is integrated.
3. Payroll reports, run alongside your current process for 2–3 months before payroll relies on them.