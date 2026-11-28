# Design-question ledger

_Updated after reply 2._

### Q1 · How many users at launch and in a year, and could one machine carry that?
**Status:** decided
**Note:** About 18,000 students, peak in registration week. One Spring Boot app and one Postgres carry this comfortably (said in reply 1).
Source: Xu, System Design Interview, ch. 1 pdf pp. 9, 20–22, 28–30; ch. 3 pdf pp. 42–43, 49–50; Kleppmann, Data-Intensive Applications, ch. 8 p. 311; ch. 1 pp. 17–18 (card "Users and one machine")

### Q2 · How many teams will build and change this at once?
**Status:** decided
**Note:** One team: two central-IT developers, who also run it.
Source: Martin, Clean Architecture, ch. 15 pdf p. 143; Evans, Domain-Driven Design, ch. 14 pdf p. 339; Hunter, Advanced Microservices, ch. 1 p. 5; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90; Brooks, Mythical Man-Month, ch. 4 pp. 44, 47–50 (card "Teams")

### Q3 · Can it all start as one program, or must some part run or ship separately now?
**Status:** decided
**Note:** User's design: one Spring Boot app with Postgres; the nightly import runs inside it as a scheduled job.
Source: Martin, Clean Architecture, ch. 16 pdf p. 159; ch. 17 pdf pp. 162–163; ch. 27 pdf p. 228; Hunter, Advanced Microservices, ch. 1 pp. 1–2, 4; Forsgren et al., Accelerate, ch. 5 pdf pp. 89–90 (card "One program or many")

### Q4 · Do you adopt an outside system's view of the business, or translate at the edge?
**Status:** decided
**Note:** Translate at the edge: SIS CSV exports land in staging tables, then upsert into the portal's own courses / sections / enrollments tables (user's design; sections import written in reply 1).
Source: Evans, Domain-Driven Design, ch. 14 pdf pp. 319, 327–329, 338; Martin, Clean Architecture, ch. 18 pdf p. 179 (card "Outside systems")

### Q5 · Will the same data live in several places, and which copy is official?
**Status:** open
**Note:** SIS is official for capacity and enrollments; the portal holds nightly copies, and the waitlist exists only in the portal. Import writes only SIS-owned columns (`sis_enrolled`), portal state kept in separate tables. Reply 2 (proposed, user hasn't confirmed): promoted students stay on the waitlist as `SUBMITTED` until they appear in the enrollments export; open seats = capacity − sis_enrolled − submitted, which prevents double promotion. How unconfirmed submissions are resolved still depends on Q8.
Source: Kleppmann, Data-Intensive Applications, ch. 11 pp. 452–454, 457–463; ch. 5 pp. 168–174 (card "Copies and the official record")

### Q6 · How old can the data a user sees get before it counts as broken?
**Status:** open
**Note:** Seat data is up to a day old, and a promotion takes effect about two nights after the seat opens. Not yet confirmed acceptable for registration week. `import_run.file_as_of` gives an "as of" time to show students.
Source: Beyer et al., SRE Workbook, ch. 12 pp. 248, 251–252; ch. 13 p. 284; Kleppmann, Data-Intensive Applications, ch. 5 pp. 161–167; Xu, System Design Interview, ch. 1 pdf pp. 15–16 (card "Staleness")

### Q7 · Which rules must never break, even briefly, and which can be fixed afterwards?
**Status:** open
**Note:** Is "enrolled in waitlist order" a promise or best effort? Depends on whether students can still add directly in the SIS during registration (asked in reply 1, still unanswered; repeated in reply 2). The promotion service submits in waitlist order but can only *try* it. Determines what students are told.
Source: Evans, Domain-Driven Design, ch. 6 pdf pp. 116–124; Kleppmann, Data-Intensive Applications, ch. 7 pp. 231–233, 247–251, 266; ch. 12 pp. 525–527 (card "Never broken")

### Q8 · When a call to another system hangs or fails, what happens, and is retrying safe?
**Status:** open
**Note:** Batch upload: is there a results file of accepted/rejected enrollments, is resubmitting the same enrollment harmless, and is the export taken before or after the batch is processed (asked in reply 1, still unanswered). Reply 2 stand-in: a submission not seen in the enrollments export after `confirm-days` (default 2) returns to WAITING at its original place; second failure → FAILED for manual review. Known costs: a student with a hold blocks a seat ~4 nights, and "section full" rejections count against students. A results file would replace the EXPIRE step; `confirm-days` depends on export-vs-batch timing. Batch file is regenerated from DB rows, so a crash after commit is recovered on the next run.
Source: Nygard, Release It!, ch. 4 p. 46; ch. 5 pp. 136–137; also pp. 24–34, 50, 111–113; Beyer et al., SRE Workbook, ch. 11 pp. 233, 235; Kleppmann, Data-Intensive Applications, ch. 12 pp. 517–519 (card "Slow and failed calls")

### Q9 · Which services can't you work without, and are they as reliable as your own promise?
**Status:** open
**Note:** The nightly export and overnight batch are hard dependencies. Import job behaviour (proposed, not yet confirmed by user): a malformed row, duplicate id, or file >10% shorter than yesterday fails the whole run and keeps yesterday's data. What students see when the export doesn't arrive is open.
Source: Nygard, Release It!, ch. 4 pp. 102–105; Beyer et al., SRE Workbook, ch. 2 pp. 40–41; ch. 7 pp. 136, 140–141; Adkins et al., Secure and Reliable Systems, ch. 8 pp. 171–172; ch. 4 p. 48 (card "Dependencies")

### Q10 · How will you see, from outside, that each key feature works in production?
**Status:** open
**Note:** Proposed: one `import_run` row per successful import; alert if no sections row in the last 26 hours. Promotion service refuses to run unless both sections and enrollments imports succeeded in the last 12 hours (reply 2). Not yet confirmed; nothing yet to see that uploaded batches were processed, or to surface FAILED waitlist entries.
Source: Nygard, Release It!, ch. 13 pp. 230–232; also pp. 25, 31, 82; Beyer et al., SRE Workbook, ch. 2 pp. 21, 24–25; ch. 5 p. 86; Xu, System Design Interview, ch. 1 pdf p. 26 (card "Seeing it work")

### Q11 · How much saved data could you afford to lose, and how would you recover it?
**Status:** open
**Note:** Not yet raised with user. Sections and enrollments can be reloaded from the SIS export, but waitlist order exists only in the portal's Postgres, so it needs real backups.
Source: Kleppmann, Data-Intensive Applications, ch. 5 pp. 154–155, 157–158; Adkins et al., Secure and Reliable Systems, ch. 9 pp. 208–209 (card "Data loss")

### Q12 · Must the system keep sensitive or personal data at all, and for how long?
**Status:** open
**Note:** Not yet raised with user. Enrollments and waitlists are student records; retention and who can see them not discussed.
Source: Adkins et al., Secure and Reliable Systems, ch. 4 pp. 50–53; Kleppmann, Data-Intensive Applications, ch. 12 p. 541; ch. 11 p. 463 (card "Sensitive data")

### Q13 · How much downtime can the business accept, and what would an hour cost?
**Status:** open
**Note:** Not yet raised with user. Registration week is the window where an outage would matter; outside it, downtime is likely cheap.
Source: Xu, System Design Interview, ch. 1 pdf pp. 9–10, 12–13, 16, 22–24; ch. 2 pdf p. 38; Nygard, Release It!, ch. 13 pp. 229–230; Beyer et al., SRE Workbook, ch. 2 pp. 19–20, 37–38; ch. 3 p. 59; ch. 12 pp. 257–258 (card "Downtime")

### Q14 · Can a student wait on several sections of the same course, and what happens when two open at once?
**Status:** open
**Note:** Asked in reply 2. As written, the promotion service can submit one student for two sections of the same course in one batch; needs a rule (one waitlist per course, or skip if already submitted for that course).
Source: none
