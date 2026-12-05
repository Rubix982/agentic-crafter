**The SIS decides what you can promise.** A seat freed on Monday shows up in Monday night's export. Your batch goes in on Tuesday night, and you only see the result in Wednesday's export. So "automatic" means one to two days, unless the SIS processes uploads before it exports on the same night. Show this in the portal: "seat counts as of 02:00", "enrolment requested, check Wednesday". Don't let it look live.

**Build or buy first.** Ask the registrar and the SIS vendor whether a waitlist module already exists, and get a quote for a commercial registration add-on. My guess is tens of thousands of dollars a year or more. Any product would hit the same CSV-only limit, so building may well win. Make that choice on purpose.

**Design: one app, one Postgres database, two developers**

1. **Keep the SIS behind one layer.** One module reads the CSVs and one writes the batch file. Nothing else knows the SIS's formats or codes. Inside, use your own terms: section, waitlist entry, enrolment attempt (Evans, *DDD*, p. 338).
2. **Late beats wrong.** Keep every raw CSV. Load each night's files into a staging area and compare row counts and columns with the night before. If anything looks off, stop the run: a one-day delay is better than acting on bad data (*SRE Workbook*, p. 284). A section missing from a cut-off export must never mean "delete its waitlist". At Google, an empty list read as "no filter" sent every machine in a fleet to be wiped (p. 196).
3. **Handing out seats.** Free seats = capacity − enrolled − requests already sent. Submit at most that many each night, in waitlist order, and record each request with an ID. Tie each run to its date so that a double run produces the same file; schedulers really do start jobs twice or not at all (Kubernetes CronJob docs). Alert if no file exists by the upload deadline.
4. **Success means the next export, not the upload** (*SRE Workbook*, p. 21). If the SIS refuses a request (a hold, missing prerequisites, a time clash, a credit limit), record why, tell the student, and offer the seat to the next person the next night.
5. **No "drop A if I get B" in version 1.** The SIS does not apply batch lines together, so a student could lose both sections (Kleppmann, *DDIA*, p. 231).
6. **The waitlist itself.** Allow one entry per student per section, ordered by join sequence. Keep an append-only log of joins, departures and attempts, so you can answer complaints about fairness (*DDIA*, p. 461). Store the rules (maximum number of waitlists, cut-off date, credit limits) as settings, not code, because they will change (*Pragmatic Programmer*, p. 203).
7. **Scale.** 18,000 students fit on one machine, even if everyone logs in during the first hour. The catalogue changes once a night, so serve it from cache. Load-test far above your estimate; Pokémon GO got about 50 times its forecast (*SRE Workbook*, p. 231). Under overload, show "busy, try again" quickly rather than slowing down for everyone (Nygard, *Release It!*, p. 100).
8. **Security and access.** Use campus single sign-on. Take the student ID from the login session, never from a URL or form field (OWASP Authorization Cheat Sheet). Meet WCAG 2.2 AA.
9. **First thing to build:** one test student, waitlisted, then enrolled through the *real* nightly batch. Without an SIS test copy, your stand-in is based only on documentation, and that is a known risk (Freeman & Pryce, p. 88).

**Open questions**
- *Open, and the most important:* can students still add courses directly in the SIS? If so, freed seats go to whoever gets there first, and you can't promise waitlist order. That is a registrar policy decision, not a code fix. Don't build on promises from the SIS side (Evans, p. 319).
- *Open:* what order the nightly export and batch run in, when the upload deadline is, and whether the SIS reports refused lines.
- *Open:* is there an SIS test copy you can use?
- *Open:* do students agree to automatic enrolment, including fees and timetable clashes, when they join?
- *Open:* build or buy.

**Left out on purpose:** separate services, splitting the database, caching beyond the catalogue, live updates, multiple regions.
**No card covered:** FERPA.

**Sources:** I re-read the source pages for points 2 (*SRE Workbook*, pp. 284 and 196) and the registrar question (Evans, p. 319). The other citations rely on earlier checks that each quote appears on its cited page.