# Design-question ledger

Project: regional delivery company, ~2,000 vans, tablet GPS every 30 s, live dispatcher map, 20-minute unexpected-stop alert, monthly per-driver mileage and hours for payroll. Azure App Service + Azure SQL, four-person IT team strong in SQL Server. Rural routes with poor coverage.

_Updated after reply 2._

### Q1 · Could one machine carry the load at launch and in a year?
**Status:** decided
**Decided:** Yes. One App Service API and one Azure SQL database; ~67 inserts/s and a handful of dispatcher screens polling. Scale the database tier up if needed.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · Roughly how many requests at peak, reads per write, and how much stored data?
**Status:** decided
**Decided:** Estimate given to user: ~67 writes/s steady, bursts when vans regain coverage and upload queues; ~5.8M rows/day, ~175M/month, ~10 GB/month. Reads are small (one latest-position query per dispatcher poll).
Source: Xu, System Design Interview, ch. 1 pdf pp. 12, 15; ch. 2 pdf pp. 39–40; ch. 3 pdf p. 44; Beyer et al., SRE Workbook, ch. 12 pp. 246, 250; Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 64–68; Kleppmann, Data-Intensive Applications, ch. 1 pp. 11–13, 18 (card "Peak load and size")

### Q3 · How many teams will build and change this at once?
**Status:** decided
**Decided:** One team of four. Plain SQL / T-SQL so the whole team can support it; no extra platforms.
Source: Martin, Clean Architecture, ch. 15 pdf p. 143; Evans, Domain-Driven Design, ch. 14 pdf p. 339; Hunter, Advanced Microservices, ch. 1 p. 5; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90; Brooks, Mythical Man-Month, ch. 4 pp. 44, 47–50 (card "Teams")

### Q4 · Can it all start as one program, or must some part run separately now?
**Status:** decided
**Decided:** One API + one database. Stop-alert detection (reply 2): timer-triggered Azure Function every minute running a T-SQL batch against the same database.
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q5 · How does the map get the latest position per van quickly?
**Status:** decided
**Decided:** OUTER APPLY TOP (1) per van against clustered PK (VanId, RecordedAtUtc): 2,000 index seeks. Avoid ROW_NUMBER over the whole table. Fallback if slow: one-row-per-van current-position table updated on insert.
Source: none

### Q6 · When a tablet upload fails or hangs, what happens, and is retrying safe?
**Status:** open
**Depends on:** Proposed DB side makes retries safe (PK on VanId + GPS fix time, IGNORE_DUP_KEY = ON). Depends on the tablet app queuing fixes offline and sending GPS fix time; asked whether the team builds the tablet app. Payroll completeness (Q10) and the alert (Q8) depend on this.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q7 · How old can a van's position on the map get before it counts as broken?
**Status:** open
**Depends on:** Query returns SecondsSinceFix so the map can grey out quiet vans; dead-zone vans will be stale by design. Stop alert treats a van as still reporting if its latest fix is under 2 min old. No rule yet for how long a van can be silent before someone looks; a van whose tablet goes quiet while stopped raises no alert at all.
Source: Beyer et al., SRE Workbook, ch. 12 pp. 248, 251–252; ch. 13 p. 284; Kleppmann, Data-Intensive Applications, ch. 5 pp. 161–167; Xu, System Design Interview, ch. 1 pdf pp. 15–16 (card "Staleness")

### Q8 · What do "stopped unexpectedly", "mileage" and "hours on the road" mean to dispatch and payroll?
**Status:** open
**Depends on:** "Stopped" decided in reply 2: every fix in the last 20 min within 100 m of the latest fix, latest fix under 2 min old, fixes cover the whole window; silent vans do not raise the stop alert. "Expected" moved to Q14 (waved off). Still open: payroll definitions (GPS distance vs odometer; first-to-last movement vs engine time vs logged-in shift). Report queries depend on this.
Source: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210 (card "Words")

### Q9 · How is a driver tied to a van for a given shift?
**Status:** open
**Depends on:** Per-driver payroll reports cannot be written without it. Suggested a shift record, e.g. driver logs in on the tablet.
Source: none

### Q10 · How much position data could you afford to lose, and how would you recover it?
**Status:** open
**Depends on:** Payroll mileage/hours need complete fixes, so tablet buffering (Q6) matters; month-end run should wait until every van has synced past month end. Database-level loss covered by Azure SQL point-in-time restore (not discussed yet).
Source: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209 (card "Data loss")

### Q11 · What keeps piling up while the system runs, and what removes it?
**Status:** open
**Depends on:** ~175M raw rows/month with nothing deleting them. Proposed: keep raw fixes a few months, per-driver daily summaries for payroll's retention period. Retention length depends on Q12 and payroll requirements.
Source: Nygard, Release It!, ch. 4 pp. 106–109; ch. 5 pp. 124–125, 129; ch. 7 pp. 155–156; also pp. 185, 198 (card "Things that pile up")

### Q12 · Must the system keep personal data, and for how long?
**Status:** open
**Depends on:** Location history of named drivers is personal data; allowed retention unknown. Drives Q11.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q13 · How do tablets authenticate to the API, and where do permission checks live?
**Status:** open (not raised with user yet)
**Depends on:** Anyone who can POST to the API can fake a van's position or flood it; needs per-device credentials. Also who may see the live map.
Source: Adkins et al., Secure and Reliable Systems, ch. 6 pp. 96–97, 112, 119; ch. 8 pp. 152, 159 (card "Checks")

### Q14 · Which stops are expected (depots, scheduled drops, breaks), and where does that information come from?
**Status:** waved off (reply 2: "treat every stop as an alert to start with and work out which ones are expected later")
**Depends on:** Alert volume and usefulness. Every depot visit, long delivery and break over 20 min alerts; possibly hundreds a day across 2,000 vans, risking dispatchers ignoring alerts. StopAlert table records stop locations, so repeat locations can seed the expected list later.
Source: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210 (card "Words")

### Q15 · Does the tablet keep posting while the van is parked or the engine is off?
**Status:** open
**Depends on:** The stop alert only fires for vans still reporting. If the app stops sending when stationary or the tablet sleeps, stopped vans look silent and never alert. Raised in reply 2.
Source: none

### Q16 · Does the stop alert fire once per stop or on every run?
**Status:** decided
**Decided:** Once per stop. StopAlert table with a filtered unique index (one open alert per van); each run first clears alerts for vans now >100 m from the alert position, then inserts new alerts and returns them via OUTPUT.
Source: none

### Q17 · How will you see, from outside, that the stop-alert Function is actually running?
**Status:** open (not raised with user yet)
**Depends on:** If the timer Function fails, dispatchers see no alerts and may read that as "no vans stopped". Needs a check that the job ran recently (e.g. alert on Function failures or on no successful run in N minutes).
Source: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Seeing it work")
