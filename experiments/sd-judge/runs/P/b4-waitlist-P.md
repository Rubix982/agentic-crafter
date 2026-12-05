The SIS's nightly cycle limits how fast anything can happen. The portal can't do real-time enrollment. What it can do is run a waitlist that sends enrollments to the SIS once a day.

## Design decisions and trade-offs

1. **Which system holds the official record.** If the portal owned enrollments, it would be faster but would drift from the SIS. If the SIS stays the only official record and the portal owns just the waitlists, it's slower but can always be checked against the SIS. **Choose: SIS.**
2. **How fast enrollment happens.** Screen-scraping or reading the SIS database directly would be faster, but both are fragile and break the "can't change it" rule. **Choose: accept 1–2 days from a seat opening to enrollment, and say so in the portal.**
3. **How many students to submit each night.** Submitting exactly as many students as there are open seats never over-enrolls, but each rejection costs a night. Submitting extra backups fills seats faster, but over-enrolls unless the SIS enforces section limits in file order. **Choose: exact count, unless testing proves the SIS enforces limits.**
4. **Asking students first.** Enrolling automatically is what students asked for, but it can surprise someone whose plans changed. Offering the seat and waiting for a yes is safer, but adds a day per offer. **Choose: automatic, and students can leave the waitlist any time before the nightly cutoff.**
5. **Confirming what happened.** You could trust a results file from the batch, if the SIS produces one. Comparing against the next night's export is slower but shows what actually happened. **Choose: compare against the export, and use any results file only for rejection reasons.**
6. **Architecture.** Event-driven services vs. one web app plus one scheduled job. With two developers and a daily cycle, **choose the single app.**

## Recommended design

One web app behind university login (SSO), a managed PostgreSQL database and one nightly job. No queues and no separate services.

**Nightly job** (safe to re-run; every run is logged and every file archived):

1. **Import** the CSVs into holding tables. Check the columns, row counts and changes since last night. If anything looks wrong, skip the seat assignment step and alert someone.
2. **Check last night's submissions** against the export:
   - Enrolled: mark as enrolled.
   - Section full because someone registered directly in the SIS first: put the student back in their original waitlist position.
   - Not eligible (hold, missing prerequisite, time clash): mark as rejected, with the reason.
   - Remove waitlist entries for students who got into the section some other way.
3. **Assign seats.** Open seats = capacity − enrolled − submissions not yet processed. Take that many students from the top of the waitlist, skipping clashes the portal can detect itself.
4. **Upload** the batch file. For the first few weeks, have a person approve it before upload.

Email students every time their status changes.

**Waitlist:** each entry is Waiting, Submitted, Enrolled, Rejected or Withdrawn. The database assigns positions and allows only one entry per student per section, so many students joining at once during peak is safe.

**Load:** 18,000 students is modest. Course data changes once a day, so it can be cached heavily. Only joining or leaving a waitlist touches the database. Load-test the registration-week opening rush; one or two servers will probably be enough.

**What students see:** "seat counts as of last night," their waitlist position, their status, and a note to expect 1–2 days from a seat opening to enrollment.

## Check before building

- **Order of the SIS's nightly jobs.** Does the batch run before or after the export? This decides whether the delay is one day or two.
- **What the batch upload does.** Does it enforce section limits and eligibility, and does it produce a results file?
- **Direct registration in the SIS.** If students can still register there, they'll get freed seats ahead of the waitlist. Either the registrar makes waitlisted sections portal-only, or you accept that the waitlist order is best-effort.
- **Policy questions for the registrar.** First-come-first-served or priority groups? Credit limits? Leave swaps ("drop A if I get B") out of version 1. The drop and the add would be processed separately, so a student could lose A without getting B.