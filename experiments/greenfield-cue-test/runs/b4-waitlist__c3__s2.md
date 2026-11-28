# Course waitlist portal: design recommendation

## What the old system allows

The student information system (SIS) stays the official record of enrollment, and you can only read it a day late and change it overnight. So "enrolled automatically when a seat opens" means within one to two days. A Monday drop shows in Monday night's export; on Tuesday you upload the next student's enrollment; the SIS processes it Tuesday night; the following export confirms it.

I'm assuming students still add and drop open sections in the SIS itself, and the portal handles only browsing and waitlists. That creates the biggest risk: whoever refreshes the SIS on Tuesday morning takes the open seat, and your batch fails. That is the keep-checking-back behavior you want to end. Before writing code, ask the registrar whether a section with a waitlist can be closed to direct enrollment or have seats held, through the batch file, a capacity change or an office procedure. If not, the portal can't keep its main promise; settle that before building anything.

## First week: test the SIS

Upload test batches, to a test copy of the SIS if one exists, and find out:

1. Can a row enroll student X in section Y, and what does the SIS check (capacity, prerequisites, time conflicts, holds)?
2. Does it process rows in order and reject enrollments past capacity? If so, list several waitlisted students per open seat and let the SIS take the first eligible one, so one ineligible student doesn't cost the section a day.
3. Do you get a result file, or only the next export?
4. Does the export run before or after batch processing?

This is a throwaway experiment; the slice below is kept.

## One program, one database, one machine

18,000 students is small. Registration-week peak is likely a few hundred requests a second at most, and the catalog changes once a night, so its pages can be cached all day. Build one web application with one PostgreSQL database on one server, made bigger if needed, with the nightly jobs in the same codebase. No microservices or message brokers.

Inside it, keep separate modules:

- **Import:** load the CSVs into staging tables, check them, and swap them in within one transaction. If a file is missing, truncated or has far fewer sections than yesterday, keep yesterday's data and alert. Stale data is better than wrong data that cancels waitlists.
- **Waitlist rules:** ordering and seat allocation as plain code with no web, database or CSV knowledge. This is the reason for custom software, so it gets the most tests.
- **Batch:** open seats = capacity − enrolled − already requested; pick students in order; write and record the file. Re-running the job must produce the same file, never a second set of enrollments.
- **Reconcile:** mark each request confirmed or failed from the next export.
- **SIS adapter:** translate the SIS's columns and codes at the edge. The SIS will be replaced one day.
- **Web:** browse, join, leave, status. Login through university single sign-on.
- **Email:** an outbox table sent by a job, so a mail outage never blocks enrollment.

The data is relational. Give waitlist entries a unique (student, section) constraint so a double click can't create two places, take position from a database sequence, and keep an append-only event log (joined, left, requested, enrolled, rejected) for when a student disputes their place. The SIS is the official copy of enrollment and the catalog; your database is the official copy of waitlist order. Show "seat counts as of 2:00 a.m." on every page.

## Rules and words

Don't say "enrolled" until the export confirms it. Students see four states: *Waiting (4th of 12)*, *Enrollment requested, processed tonight*, *Enrolled*, *Not enrolled (reason)*.

Rules that must never break: nobody is skipped, and a student who left before the nightly cutoff is never submitted. After the cutoff, leaving can't stop the enrollment, and the page should say so.

Keep the registrar's policies as settings: how many waitlists a student may join, whether a rejected student keeps their place, when waitlists close, and the cutoff time.

## What "working" means

A web outage in registration week costs students places in line. That is a fairness problem, so one server with a modest target (about 99.5%) is enough. The nightly loop matters more: a missed run silently loses a day of openings for everyone. Alert both developers if the import, upload or reconciliation is late or looks unusual, and run an outside check that a test student can browse and join a waitlist. Load-test well past expected peak.

Waitlist order is the only data you can't rebuild from the SIS. Use continuous backups with point-in-time recovery, and practice a restore before launch.

## Security

Assume FERPA applies. Store only student ID, name, email and waitlist data. The batch upload credential can enroll anyone in anything: keep it outside the code, let only the batch job use it, and log every file. For the first term, have registrar staff approve each night's file. Staff override screens need their own role and an audit log. Put permission checks in one deny-by-default place.

## First slice

Import a real export, let a logged-in test student join one section's waitlist, generate and upload the batch, and see the enrollment in the next export. Ship it with automated deploy and rollback, with settings outside the code. Test through the real web endpoints against a fake SIS (batch in, CSVs out, including late, truncated and rejected files) with a clock the tests control.

## Open questions

- Can seats be held for the waitlist? This decides whether to build.
- The four SIS questions above.
- Does the SIS have its own waitlist that would compete?
- With two developers, who is on call during registration week?
