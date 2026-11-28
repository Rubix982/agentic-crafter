# Recommendation: a waitlist portal over a nightly-batch SIS

Build one web application, one PostgreSQL database and one nightly job, in one codebase on one server. The load is small. The hard part is that the SIS talks to you once a night in each direction, so the design is mostly about running that nightly cycle safely and being honest with students about timing.

## What "automatically" can mean here

The SIS stays the official record of enrollment, and you can read and change it only once a night. A seat freed by a Monday drop shows up in Monday night's export. Your job submits the next student, and the SIS enrolls them that night or the next, depending on whether it processes uploads before or after it exports. Expect one to two days from drop to confirmed enrollment, and say so on the site.

The bigger problem is fairness. I assume students still add and drop directly in the SIS during the day. A freed seat is open there immediately, so a student who keeps checking takes it before your nightly run sees it, and the waitlist loses to the behaviour it was built to replace. Before building, decide with the registrar how freed seats get reserved for the waitlist: the batch closes waitlisted sections to direct adds (if the SIS supports that), the portal becomes the only way to add, or the waitlist is openly best-effort. Without one of these, the waitlist only gets the seats nobody grabbed first.

## Keep it small

18,000 students, a few thousand sections. Even if every student arrives in the first hour of registration week, that is at most a few hundred requests per second, mostly reads of a catalog that is the same for everyone until tomorrow. One machine carries it, and a waitlist join is a single-row insert. No microservices, no queues. Use the framework the two developers already know, server-rendered accessible pages, university SSO, and the existing hosting and email relay.

Website downtime in registration week is annoying but recoverable. A missed nightly run costs every waitlisted student a day, so alert on each of its steps: export arrived, import passed, file uploaded, results reconciled.

## The nightly job

One idempotent job, with each step recorded in a run table:

1. **Import** the CSVs into staging tables and validate before using them: files present, row counts close to last night's, no duplicate keys. On failure, stop and alert. A truncated export must never be read as "everyone dropped".
2. **Reconcile** last night's submissions against the new enrollments: enrolled, or not enrolled with the reason.
3. **Compute open seats** per section.
4. **Pick candidates** in waitlist order, skipping anyone visibly ineligible (time conflict, already enrolled, hold, credit limit) or still pending.
5. **Write and upload** the batch file.
6. **Notify** students only after reconciliation confirms. Submitting someone is not enrolling them.

Archive every raw CSV and batch file, so you can replay a night and settle disputes.

Learn early, against an SIS test environment if one exists, how the batch import behaves. Does it enforce capacity and prerequisites, or will it over-enroll? Does it process lines in file order? Does it write an error file? If it enforces capacity in file order, submit a few extra candidates per seat, so one ineligible student doesn't cost the next one a day. If it doesn't, submit exactly the number of open seats.

## Data

The portal owns one thing that matters: the waitlist. Store it as an append-only log of join and leave events with server-assigned timestamps, plus a current-state table. The log is your answer when a student says "I joined before her". Use point-in-time database backups, because losing waitlist order is the worst loss this system can suffer. Catalog and enrollment data are copies of the SIS, shown with their "as of" time and rebuilt from the next export.

Give each state its own word: waiting, submitted, enrolled, not enrolled (with reason). Clear waitlists when the add period ends, and keep history only as long as records policy requires.

## Security

FERPA applies. The likeliest attackers are students trying to jump the queue, so the server checks that students act only on their own entries, assigns every timestamp, and rate-limits joins. The batch upload is the most dangerous capability, since it can enroll or drop anyone: keep its credential server-side, generate only add lines tied to real waitlist entries, and log every file. Registrar staff get an admin screen where every action is audited.

## Build order

1. Spike the batch round-trip with hand-written files. The answers may change the design.
2. SSO, nightly import and course browsing, deployed with automated build, deploy and rollback, and configuration in version control.
3. Join, leave and see your position.
4. Run the job in dry-run mode for a few weeks: the registrar reviews each batch file, and nothing is uploaded.
5. Turn uploads on before registration week, not during it.

Test the job end to end with fixture CSVs in and expected batch files out, through the same entry point production uses. Build this version to keep; it is small enough to grow.

## Open questions

- Can direct SIS adds be blocked for waitlisted sections?
- When do the export and the import run each night, and in which order?
- Is waitlist order first come, first served, or by class year or major?
- How many waitlists may one student join, and what if several clear the same night?
- Swaps ("enroll me in B only if A is dropped") need a paired drop and add in the batch. Leave them out of v1.
- When does waitlist processing stop each term?
