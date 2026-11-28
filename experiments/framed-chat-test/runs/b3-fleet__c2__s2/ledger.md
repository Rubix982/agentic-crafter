# Design-question ledger — fleet tracking (b3-fleet, c2, s2)

_Updated after reply 1._

### Q1 · Could one machine carry the load at launch and in a year?
**Status:** decided
**Note:** Yes. 2,000 vans, one App Service API plus one Azure SQL database; the map reads 2,000 rows per poll.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · Roughly how many writes at peak, and how much stored data?
**Status:** decided (estimate)
**Note:** About 67 inserts/s (2,000 vans every 30 s); about 2.4M rows/day and 70M/month, assuming about 10 driving hours a day (driving hours not confirmed by user).
Source: Xu, System Design Interview, ch. 1 pdf pp. 12, 15; ch. 2 pdf pp. 39–40; ch. 3 pdf p. 44; Beyer et al., SRE Workbook, ch. 12 pp. 246, 250; Hunt & Thomas, Pragmatic Programmer, ch. 2 pp. 64–68; Kleppmann, Data-Intensive Applications, ch. 1 pp. 11–13, 18 (card "Peak load and size")

### Q3 · Can it all start as one program?
**Status:** decided
**Note:** User's plan: one API on App Service, one Azure SQL database, plain SQL so the four-person team can support it. Agreed.
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q4 · When a tablet's POST fails (no coverage, lost response), what happens, and is retrying safe?
**Status:** open
**Note:** Server side decided: PK (VanId, RecordedAtUtc) with IGNORE_DUP_KEY makes resends safe; API should accept batches. Open: whether tablets queue positions offline. Rural mileage in payroll (Q5) and the silent-vs-stopped alert (Q7) depend on it.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q5 · How much position data can be lost before payroll mileage and hours are wrong, and how are gaps recovered?
**Status:** open
**Note:** Depends on Q4 (offline buffering). Not yet discussed with user beyond the warning that dropped rural positions mean missing payroll mileage.
Source: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209 (card "Data loss")

### Q6 · How old can a van's position on the map get before it counts as broken?
**Status:** open
**Note:** Latest-position query returns RecordedAtUtc so the map can grey out old positions; the threshold is not set.
Source: Beyer et al., SRE Workbook, ch. 12 pp. 248, 251–252; ch. 13 p. 284; Kleppmann, Data-Intensive Applications, ch. 5 pp. 161–167; Xu, System Design Interview, ch. 1 pdf pp. 15–16 (card "Staleness")

### Q7 · What do "stopped" and "unexpected" mean for the 20-minute alert?
**Status:** open
**Note:** Proposed: separate "no position for 20 min" (possibly a dead zone) from "reporting but not moving for 20 min". "Unexpected" needs a list of allowed stop places (depots, customers, breaks); asked where it lives today. Stop-alert query waits on this.
Source: Evans, Domain-Driven Design, ch. 2 pdf p. 48; ch. 14 pdf pp. 295, 299; Hunt & Thomas, Pragmatic Programmer, ch. 7 p. 210 (card "Words")

### Q8 · What removes or limits the growing position history?
**Status:** open
**Note:** About 70M rows/month. Retention period and cleanup job not decided; tied to payroll disputes (Q5) and privacy (Q9).
Source: Nygard, Release It!, ch. 4 pp. 106–109; ch. 5 pp. 124–125, 129; ch. 7 pp. 155–156; also pp. 185, 198 (card "Things that pile up")

### Q9 · Must the system keep drivers' location history, and for how long?
**Status:** open
**Note:** It is a location history of named drivers (personal data). Retention limit not decided; feeds Q8.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q10 · How is each position tied to the driver, for per-driver payroll?
**Status:** open
**Note:** Assumed the driver logs in on the tablet and it sends DriverId. If vans are shared without login, a van-assignment table is needed. Month-end mileage/hours query depends on it.
Source: none
