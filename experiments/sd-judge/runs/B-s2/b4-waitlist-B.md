**Build or buy first.** Some vendors sell registration front-ends that sit on top of old student information systems (SIS). Civitas Learning's College Scheduler is one example. Ask whether any can read your nightly files, and get a quote. My guess is five figures a year, but I have no source for that. If nothing fits, build this:

**The key fact: the portal doesn't enroll anyone. It asks the SIS to.** The SIS stays the official record for enrollments and seats. The portal is the official record only for the waitlist (Kleppmann, DDIA p. 453). A seat freed on Monday shows up in Monday night's export. It goes into Tuesday's upload, the SIS processes it Tuesday night, and Wednesday's export confirms it. Tell students in the portal itself: "Seats move overnight. Allow 1–2 days."

1. **One app, one Postgres database, university single sign-on.** 18,000 known users don't need database replicas or a caching tier (DDIA p. 311). The course catalogue changes once a day, so cache it. Mark personal pages `Cache-Control: private`: a CDN rule once let other people see about 34,000 Steam users' pages. Take the student ID from the session, never from the URL (OWASP). Load-test the first hour of registration week.

2. **A translation layer.** Load the CSV files into staging tables, then map them into your own data model (Evans, DDD p. 338). Keep every raw export and every batch file unchanged, so any night can be checked and rerun (DDIA p. 414).

3. **Check the export, and skip a night rather than guess.** Check the headers, that the file is complete, and the row counts against yesterday's. If the export is missing or looks wrong, upload no batch that night. "Stale data is almost always better than incorrect data" (SRE Workbook p. 284).

4. **Limit the damage one bad night can do.** A cut-off export looks like "every seat is free" and would enroll whole waitlists at once. Google had a similar bug, where an empty list was read as "every machine" (SRE Workbook p. 196). Promote at most the free seats minus promotions still pending. Stop and alert if the count is far above normal.

5. **A promotion stays pending until the export confirms it.** Some will fail: holds, prerequisites, time clashes, credit limits, or someone took the seat in the old system first. Give each promotion an ID. If it fails, the seat goes to the next student the following night. Never re-send a pending one (DDIA p. 517). Judge success by the export, not by the upload (SRE Workbook p. 270).

6. **Keep the waitlist as a history that is only ever added to** (joined, left, promoted, confirmed, failed). Students will dispute their place in line, and you'll need to show what happened (DDIA p. 461). Add a database rule that a student can be on a section's waitlist only once.

7. **Make the nightly job safe to run twice.** Key each run to its export date, and never let two runs overlap. Alert if the upload hasn't happened by its deadline: a job that never starts never fails, so nothing else will tell you (Kubernetes CronJob docs). Email students whatever happens to their request.

8. **Meet the WCAG 2.2 AA accessibility standard.**

I've left out microservices, message queues, live updates and multiple regions on purpose. The overnight batch sets the pace, not traffic.

**Open questions**
- Can students still add sections directly in the SIS? If so, a freed seat goes to whoever checks first, not to the waitlist. Ask the registrar to block direct adds to sections with a waitlist. *Open; affects points 4–5.*
- Does the SIS process our batch before or after it exports, and does it report errors for each row? *Open; decides whether the cycle is 1 or 2 days, and how we match results.*
- Fill exactly the free seats, or overbook slightly to cover failures? "Whether the cost of the apology is acceptable is a business decision" (DDIA p. 527). *Open; for the registrar.*
- Waitlists on several sections, and "drop A if I get B" swaps. *Left for version 2.*
- Build or buy. *Open.*

**Not covered** by the design cards I checked against: FERPA, and which accessibility law applies to you.

I read SRE Workbook pp. 196 and 284 and DDIA p. 527 myself, and they say what I quote. The other citations rely on earlier recorded checks of each source.