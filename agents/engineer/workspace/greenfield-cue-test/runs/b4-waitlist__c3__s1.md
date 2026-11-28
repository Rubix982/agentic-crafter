# Course waitlist portal: recommendation

## What the old system lets you promise

The portal learns that a seat opened only from the nightly export, and can enrol someone only through the overnight batch. So what it can actually promise is this: a seat that is open in tonight's export goes to the first eligible student on that section's waitlist, who shows up as enrolled in the SIS the next morning at best.

A second limit matters more in registration week. Unless the SIS can stop direct registration into a section that has a waitlist, a seat that opens during the day goes to whoever refreshes the SIS first. The waitlist then gets only the seats nobody grabbed. The registrar should decide this before you build.

I'm assuming students still register for open sections in the SIS, and the portal adds browsing and waitlists.

## How I'd build it

One web application, one PostgreSQL database, one server, and a nightly job in the same codebase. Two developers and 18,000 students need nothing more. Use the framework you both know best.

Keep two kinds of data apart in the schema:

- **The SIS copy** (sections, capacity, enrolments): read-only, replaced each night, always shown with its "as of" time. The SIS is the official record.
- **The waitlists** (entries, order, every status change, every batch sent): the portal is the only record. Losing it loses people's places in line.

## The nightly job

The screens are ordinary; the nightly job needs the care. Write the allocation step as plain functions with no file or database access, so it can be tested on fixtures.

1. **Import** the CSVs into staging tables and check them before replacing anything: all files present, row counts near last night's. If a check fails, keep yesterday's data, send no batch, and alert. A truncated enrolment file would make every section look empty and trigger hundreds of enrolments. A day late is better than wrong.
2. **Reconcile.** For each student sent in an earlier batch, check whether they now appear enrolled. If yes, mark it done and email them. If not, mark it "not enrolled by SIS", tell them, and move to the next person. Otherwise a student with a registration hold gets resent every night and blocks the seat for good.
3. **Allocate.** Open seats = capacity − enrolled − seats already sent in a batch the SIS hasn't processed yet. Take that many waiting students in order, skipping anyone already enrolled and anyone failing checks you can run from the CSVs, such as a time clash. The SIS stays the final judge.
4. **Write the batch** with add rows only; the code refuses anything else, so a bug can never drop a student. Archive the file with that night's CSVs and each waitlist's order. That archive answers appeals ("I was third, why didn't I get in?") and rebuilds the order if the database is lost.
5. **Upload**, and email a summary (seats found, students sent, confirmed, rejected) to you and the registrar.

Make the job safe to rerun by hand for a given night. For the first term, have registrar staff read the summary before the file goes up.

Show students the nightly cut-off: someone who leaves the waitlist after it may still be enrolled.

## Rules that must not break

- Nobody is sent ahead of an earlier, eligible student on the same list. Take order from a database sequence at join time, with a unique constraint on student and section for active entries.
- Never send more adds than open seats. An administrative batch loader may ignore capacity limits; test what yours does.
- Students sign in through university single sign-on and can change only their own entries. Take the student ID from the login session, never from the request.

## Scale and uptime

Even if most students arrive in the first hours, peak load is perhaps 100–200 requests a second, which one server handles. Course data changes once a day, so browse pages can be cached all day; only joining and leaving write anything. Load-test the opening hour at ten times your estimate, once.

The nightly job matters more than web uptime, since a missed night costs every waiting student a day. Alert when it has not reported success by a fixed morning hour, and run an outside check that logs in and searches. Back up nightly, archive the database's write-ahead log off the server, and do a test restore before registration week.

Enrolment records are protected student records (FERPA, if you're in the US). Import only the columns you need, log every admin override, and purge the archive after a set number of terms.

## First slice

Prove the round trip before building screens. Import a real export, enter one waitlist entry by hand for a test student, generate a one-line batch, let the SIS process it, and confirm the student appears in the next export. That settles the timing, the file formats, and whether the SIS rejects or quietly accepts bad rows. Ship it with automated deploys and settings kept outside the code from the start.

## Open questions for the registrar

1. Can a batch uploaded after tonight's export be processed tonight? If not, each open seat stays open to direct registration for an extra day.
2. Can a section be closed to direct registration once it has a waitlist?
3. Does the batch produce a results or error file? If so, reconcile from it.
4. Is order purely by join time, or do seniors or majors come first? Keep the rule as configuration.
5. Should a student waitlisted for two sections of one course be able to get both?
6. Is there an SIS test environment?
