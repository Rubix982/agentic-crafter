**1. Get prices for buying before you build.** Fleet-tracking products (Samsara, Webfleet, Geotab) already offer live maps, stop alerts, per-driver trip reports and storing data through dead zones. Many have apps that run on tablets you already own. Expect roughly $15–35 per van per month. For 2,000 vans that's $360k–840k a year before negotiation, so get two quotes. If you build, the data volume is well within reach of a four-person SQL team. The hard parts are offline data and getting payroll right.

**2. Size.** One position every 10 s while moving and every 60 s while parked gives at most about 200 writes per second and about 20 GB a month. A single managed PostgreSQL with PostGIS, split into monthly partitions, is enough. You don't need a streaming platform.

**3. Tablet: save first, send later.** Write each position to a local SQLite database with a numbered sequence per tablet, then upload in batches, oldest first, whenever there's signal. GPS works without mobile coverage, so dead zones mean data arrives late, not that it's lost.
- **Timestamps:** record when the position was taken, when it was sent and when the server received it. The gap between sent and received shows up tablets with wrong clocks.
- **Duplicates:** the server ignores a repeated tablet and sequence number, so resending is harmless.
- **Ingest:** because the tablets hold the data, the server side can be a small API that writes straight to Postgres. Add a random delay before resending so 2,000 tablets don't all upload at once after an outage.
- **Drivers:** drivers sign in at the start of each shift, because payroll is per driver, not per van.

**4. Live map.** Keep one table with one row per van holding its latest position. Dispatcher screens reload it every 5 s, which at this scale is simpler than live push connections. Grey out vans with old data and show "last heard 12 min ago".

**5. Stop alerts need three states:** moving, stopped (recent positions, not moving) and silent (no data).
- **Silent is not stopped.** A van in a dead zone is silent. Treating silence as a stop will flood dispatchers with false alarms.
- **Stopped alert:** a job runs every minute and raises "stopped over 20 min" only outside expected places: planned stops, depots, approved break spots and break times. That means it needs the day's route plan.
- **Silent alert:** silence gets its own, longer threshold. It's muted on stretches where history shows signal often drops.
- **After the fact:** when late data shows a long stop, flag it then.
- **Handling:** each stop raises one alert, which a dispatcher acknowledges with a reason code.
- **Rules:** spend a couple of days with the dispatchers before settling the rules. Keep thresholds and zones as data they can edit, not code.

**6. Payroll: late is better than wrong.** Data from rural routes can arrive days late, so don't run the report at midnight on the 1st.
- **When to run:** run it once every van active that month has uploaded data from after month end, or at a cut-off (say the 3rd). The cut-off run lists vans still missing data as exceptions instead of quietly underpaying drivers.
- **Time zone:** draw day and month boundaries in your local time zone, not UTC, so night shifts and clock changes fall on the right day.
- **Mileage:** filter out GPS jitter while parked, flag gaps when a tablet was off, and cross-check against odometer readings.
- **Reruns:** make the job safe to rerun. Keep each run as a fixed, versioned report, and issue corrections as new versions.
- **Monitoring:** alert when a run doesn't happen, not only when one fails.

**7. Privacy.** This is location data about employees. Track only while drivers are signed in, limit who can see history, and delete raw positions once the window for disputes closes. In the EU or UK, do a data protection impact assessment (DPIA) and tell drivers before go-live.

**Questions for you**
- What counts as "hours on the road" for payroll: sign-in to sign-out, or time moving minus breaks?
- Where does the daily route plan live?
- Is GPS mileage the payroll figure, or a check on odometer readings?

Sources: Kleppmann, *Designing Data-Intensive Applications* pp. 469–471, 517; *The Site Reliability Workbook* p. 284; Nygard, *Release It!* p. 124; Kubernetes CronJob documentation; Skeet, "Storing UTC is not a silver bullet"; Hunt & Thomas, *The Pragmatic Programmer* pp. 203–204.