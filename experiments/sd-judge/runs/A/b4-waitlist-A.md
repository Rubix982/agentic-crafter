**The constraint that shapes everything**

The SIS only gives you data once a night and only takes changes once a night. So "enrolled automatically when a seat opens" really means "enrolled one to two nights after a seat opens." No architecture can get around that. Tell the registrar and students this up front.

Then find out the exact order of the SIS's nightly jobs. If the export runs before the batch is processed, every result shows up a night later than you'd expect.

**Architecture: one app, one database, one nightly job**

- **A single web app with PostgreSQL**, written in whatever stack your two developers already know. Students log in through the campus login system.
- **The course catalog is a read-only copy** loaded from the nightly CSVs. Label seat counts with the time of the snapshot (e.g. "as of 2:00 AM"). The data changes once a day, so cache it heavily. Registration-week traffic from 18,000 students is small for this design.
- **The waitlist is the only data you own.** Each entry has a clear status: waiting, submitted, enrolled, rejected or withdrawn. Ordering rules (first come first served? seniority? majors first?) are registrar policy, so get them in writing before you write code.

**The nightly job (this is the real product)**

1. **Import and check.** Load the CSVs into holding tables and sanity-check them: row counts, file dates, no section suddenly at zero enrollment. If anything looks wrong, **stop and alert someone**. Never build a batch from bad data.
2. **Reconcile.** Compare last night's submissions with actual enrollments. Confirmed students become *enrolled*. The rest become *rejected*, with the reason if the SIS reports one.
3. **Allocate.** Open seats = capacity − enrolled − submissions still pending. Go down the waitlist in order. Skip students who would clearly be rejected (time conflict, over the credit limit, holds), as far as the exported data lets you check.
4. **Build, archive and upload the batch file.** Keep every input and output file. You'll need them for disputes ("why did she get the seat?") and for debugging.
5. **Email students** their results.

Make the job safe to re-run. Give it a dry-run mode and an admin screen that shows what it's about to submit.

**Hard cases to settle early**

- **Seats taken through other channels.** If staff can still enroll students directly in the SIS, the seat may be gone before your batch runs. A student rejected for "section full" should keep their place at the front of the line.
- **Each rejection costs a day.** The SIS enforces prerequisites and holds, and you only hear about a rejection the next night, so the next student waits an extra day. Pre-check what you can. Also ask whether the SIS processes batch lines in order and rejects once a section is full. If it does, you can safely submit a few extra candidates per seat, in waitlist order.
- **Multiple sections.** A student on the waitlist for two sections of the same course shouldn't end up enrolled in both. Decide the rule, such as "first one wins, the other waitlist entry is withdrawn."
- **Students change their minds.** Let them withdraw any time before the nightly cutoff, and stop automatic enrollment at the add/drop deadline. Skip "drop X if I get Y" swaps unless the batch format can do them in a single step.

**What I'd deliberately not build**

No microservices, no message queues, no live seat counts, and no screen-scraping the SIS. Two developers need something simple they can fix at 3 AM during registration week. Put the effort into:
- monitoring the nightly job
- testing it against archived real exports
- a written runbook for "the batch failed"

**First step:** Spend a week with whoever runs the SIS. Learn the CSV formats, the batch file format, how errors are reported and when each job runs. Those details matter more than any technology choice.