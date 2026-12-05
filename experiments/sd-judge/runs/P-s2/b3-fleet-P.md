## Main design decisions and trade-offs

1. **Build or buy.** Commercial telematics products (Webfleet, Samsara, Geotab) already offer live maps, stop alerts and driver reports. You'd pay a fee per van per month, which for 2,000 vans can run to hundreds of thousands a year, and you'd have less control over payroll rules. Building your own is realistic at this size, but your four people will own it for good. Get quotes before you decide. The design below assumes you build.

2. **How tablets send data.** MQTT through a managed IoT service is efficient, but your team won't know it. Plain HTTPS uploads in batches use a bit more data, but they're simple, easy to secure and work well when tablets store data offline. → HTTPS.

3. **Handling poor coverage.** Tablets must store points locally and send them later. To keep the map fresh and the reports complete, send the newest point first (for the map), then the backlog (for reports). Each point carries the tablet's own timestamp and a sequence number so the server can drop duplicates and order late data correctly.

4. **Storage.** A specialised time-series database or streaming platform, versus ordinary PostgreSQL with PostGIS (its mapping extension). The load is small: one point every 15 seconds is about 130 writes per second, or about 150M rows a month for 10-hour shifts. PostgreSQL split into monthly partitions handles that easily and fits your SQL skills.

5. **Real-time or scheduled processing.** Real-time stream processing reacts faster but is harder to run. A 20-minute alert threshold can easily wait for a SQL job that runs every minute. For the same reason, having the map refresh itself every few seconds is fine for a few dozen dispatchers. You don't need live push connections.

6. **Defining "unexpected".** This needs reference data: depots, planned stops from your route planner and approved break spots. More reference data means fewer false alarms but more integration work. Most importantly, "stopped" must be a different state from "no signal". Otherwise rural dead zones will swamp dispatchers with alerts.

7. **Where mileage comes from.** Adding up GPS points: GPS drift inflates the total, and coverage gaps undercount it. A routing service's road distance: more accurate, but you pay for it. Odometer readings: the most trustworthy, but manual. Because this feeds pay, being able to check and explain the figures matters most.

8. **What "hours on the road" means.** Is it time logged in for the shift, or time actually moving? That's for HR to decide, and it needs settling first.

## Recommended design

**Tablet app:** The driver logs in at the start of the shift, which tells you who is driving which van. The app records a position every 10–15 seconds during the shift, stores it locally and uploads in batches every 30 seconds. Tracking stops at logout.

**Receiving data:** API gateway → a small stateless service → queue → database writer. The queue absorbs the burst when many vans regain signal at once. Each point is keyed on (device, sequence number), so a resent point is never stored twice.

**Database:** Managed PostgreSQL with PostGIS. A `positions` table split by month, plus a `van_status` table holding each van's latest position, state and last-seen time.

**Live map:** A web app (Leaflet or Mapbox) that reads `van_status` every 5–10 seconds. Icons show four states: moving, stopped, alerted, and out of contact (no data for over 5 minutes).

**Alerts:** Every minute, a job flags any van that is on shift, has stayed within about 100 m for over 20 minutes (by the tablet's clock) and isn't at a depot, planned stop or break spot. Alerts appear in the dispatcher screen, with Teams or email as an option. Dispatchers acknowledge each alert with a reason, and places that keep coming up get added to the approved list. Out of contact is its own state. When delayed data arrives, the job checks it again, because a van may reappear having been stopped for 40 minutes, and dispatchers still need to see that.

**Monthly reports:** A nightly job works out distance and hours for each shift and stores them in a `shift_summary` table. It throws out inaccurate points and ignores tiny movements caused by GPS drift. Gaps longer than about 2 minutes are filled with the routing service's road distance and flagged. At month end, supervisors review the flagged shifts, make corrections (all logged), approve, and export to payroll. Optionally, check the totals against weekly odometer photos.

**Operations:** Use only your cloud provider's managed services and define the setup as code. For testing, build a simulator that replays recorded van journeys. Agree data retention and employee-monitoring rules with your legal team or works council early.