**Bottom line:** This is a small workload. 2,000 vans each sending a position every 15 seconds comes to about 130 messages per second. A design built on managed cloud services and a SQL database fits your team well. You don't need Kafka, stream processing or microservices.

**Consider buying first.** Fleet-tracking products such as Webfleet, Samsara and Geotab do this out of the box. Build your own only if you need close integration with your own dispatch data, or the per-van licence fees don't add up.

**If you build**

1. **Tablet app:** Saves each GPS position on the device with its timestamp, accuracy, speed, a sequence number and the driver ID from shift login. It then uploads them in batches over HTTPS.
2. **Ingestion API:** A serverless function behind your provider's API gateway, with separate credentials for each tablet. It discards duplicate uploads and puts batches on a managed queue, so traffic spikes and database maintenance don't lose data.
3. **Worker:** Writes positions to the database and keeps a "current position per van" table up to date.
4. **Database:** Managed PostgreSQL with PostGIS (all major clouds offer it), with the positions table split by month. About 5 million rows a day is comfortable, and your team's SQL skills apply directly.
5. **Dispatcher web app:** A map built with MapLibre, Leaflet or your provider's map service. Refreshing every 5–10 seconds is fine for one control room.
6. **Scheduled jobs:** Stop detection every minute, nightly driver summaries and month-end reports.

**Poor coverage: design for it from day one**

- Tablets store positions while offline and send them when the signal returns. Never throw away unsent data.
- Always use the time the position was recorded, not when it arrived. Accept data that turns up hours late or out of order.
- Show on the map how old each position is ("last seen 14 min ago"), so a dead zone isn't mistaken for a stopped van.

**Stop alerts**

- "Unexpected" has to be written down as data: zones around depots, today's planned delivery stops and approved break locations.
- Alert when a van has stayed within about 50 m for over 20 minutes, outside all expected zones, *and* its data is current.
- Treat "no signal" as a separate, lower-priority state. Delayed data arriving later will confirm or clear it.
- Let dispatchers acknowledge and comment on alerts, and suppress repeats. Otherwise they'll learn to ignore them.

**Payroll reports: the highest-risk part**

- Payroll needs accuracy and an audit trail, not speed. Calculate per-driver totals every night so problems show up early. Run month-end after a grace period (say 3 days) for late uploads, then lock a versioned copy.
- Raw GPS mileage is unreliable. Small position errors inflate it, and coverage gaps reduce it. Filter out inaccurate positions and those recorded while stationary. Fill gaps using a road-routing service rather than straight lines. If disputes are likely, record odometer readings as well.
- Agree definitions with payroll and HR before building. Does "hours on the road" mean login to logout, or driving time only? How are breaks and van swaps handled?
- Build a way to correct figures that records who changed what. Drivers will dispute numbers.

**Also**

- Tracking employees has legal implications. Check privacy law and any works council or union requirements, track only during shifts, and set limits on how long data is kept.
- Use mobile device management software to push app updates and lock in location permissions and battery settings. Otherwise the tablet's operating system may cut off GPS while the app runs in the background.
- Use managed services and scripted, repeatable infrastructure setup throughout. With four people, keep to a minimum anything you have to patch or get called out for.

**Order of work:** live map first, then stop alerts, then reports. But record driver logins and odometer readings from the first release, because the reports will need them.