**Start with build or buy.** Fleet-tracking products like Samsara, Webfleet and Geotab already give you live maps, idle alerts and mileage per driver. Plans that run on your own tablets cost roughly $10–30 per van per month. That's my estimate, not a quote, and comes to about $250k–700k a year. Evans says off-the-shelf parts are "usually not worth the trouble" (DDD, p. 356). But tracking isn't what sets your business apart, and you have four IT staff. Get two quotes first; your call.

**If you build, the scale is small.** 2,000 vans sending one position every 15 s is about 130 writes per second, roughly 15 GB a month. One managed PostgreSQL database with PostGIS handles that and suits your SQL skills. Build one application, with no Kafka and no microservices (DDIA, p. 311).

1. **The tablet saves first and sends later.** Positions go into a local database on the tablet and upload in batches when there's signal (Local-First Software, p. 166). Give each position a van ID and a sequence number, with a unique constraint on the pair, so re-sent batches do no harm (DDIA, p. 517).
2. **Three timestamps per position:** when it was recorded and when it was sent (both by the tablet's clock), and when the server received it. Comparing the last two corrects a wrong tablet clock. Everything after that uses the recorded time (DDIA, p. 471).
3. **Live map:** a table of each van's latest position that the browser polls every 5–10 s. Grey out stale markers, e.g. "last heard 14 min ago."
4. **The stop alert is the hard part.** Treat **stopped** (positions arrive but the van isn't moving) differently from **silent** (nothing arrives). In rural dead zones silence is normal, and alerting on it would flood dispatchers. When a tablet uploads a backlog, don't alert on stops that have already ended. "Unexpected" needs data: geofences around depots and customers, planned stops, breaks. Keep the 20 minutes and the zones as settings dispatchers can edit, not in code (Pragmatic Programmer, p. 203). Spend a day watching dispatchers work before you design it (p. 204).
5. **Payroll reports.** Drivers sign in on the tablet, so positions belong to drivers, not just vans. Draw month boundaries in local time, not UTC. Close a month only when every tablet has synced past month-end, or when a grace deadline passes. "Stale data is almost always better than incorrect data" (SRE Workbook, p. 284). Freeze each report and record later corrections as adjustment lines (DDIA, p. 461). The report job must be safe to rerun, and should raise an alert if it didn't run. Raw GPS overstates mileage (position jitter while parked) and understates it across signal gaps. Filter the tracks and cross-check against odometer readings at shift start and end.
6. **Retention and privacy.** Split the positions table by month, delete raw tracks after an agreed period and keep the totals (Release It!, p. 124). A driver's location is personal data, so don't track off-shift (DDIA, p. 541).
7. **Monitoring:** watch the share of signed-in vans heard from in the last 5 minutes. If it drops across the whole fleet, your upload service is broken, not rural coverage (Release It!, p. 231).
8. **Old app versions** will stay on some tablets, so the upload service must keep accepting older formats (DDIA, p. 112).

**Left out on purpose:** splitting the database across servers, multiple regions, stream processing and a data warehouse (DDIA, p. 92).

**Open questions**
- Build or buy: open, and everything else depends on it.
- What counts as "hours on the road": sign-in to sign-out, or only time moving? Open; payroll decides.
- What makes a stop "unexpected": open. It decides what alert data you need.
- Grace period before closing a month: open. It trades payroll speed against complete data (SRE Workbook, p. 284).
- How long to keep data, and which law applies (GDPR, a works council): open (DDIA, p. 541).

**Not covered by the cards:** cleaning GPS tracks, employee-monitoring law, and Android stopping background apps.

I re-read DDIA p. 471 and SRE Workbook p. 284 in the books themselves. The other citations rely on the skill's earlier check that each quote is on its cited page.