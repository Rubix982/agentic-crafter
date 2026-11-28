# Waitlist portal: design recommendation

## The constraint that decides the design

The SIS can only be reached once a day: CSV files out, a batch file in, processed overnight. The portal can never enroll anyone in real time, and during the day it never knows the true seat count. So "enrolled automatically when a seat opens" means: a seat freed today appears in tonight's export, the portal picks the next student, and the SIS enrolls them in a later overnight run. Depending on whether the SIS exports before or after it processes uploads, that takes one to two days. Say so on the page ("Seat counts as of 2:10 am; enrollments happen overnight"). Promising faster will produce complaints you can't fix.

The rest is small. 18,000 students, a few thousand sections, perhaps 100,000 enrollment rows. Registration week's opening rush is mostly browsing, and the catalog changes only once a day, so it can be cached all day. One server carries this.

**Assumptions:** students still register in open sections through the existing channel, and the portal handles browsing and waitlists; the upload can be scripted; login is campus SSO; waitlist order is first come, first served; US student-record rules (FERPA) apply.

## What to build

One web application, one PostgreSQL database, one nightly scheduled job, written in whatever the two developers already know. No microservices, message queue or cache server.

The database holds two kinds of data, and they need different care:

- **A copy of the SIS** (sections, capacities, enrollments), replaced nightly from the CSVs. The SIS is official; nobody edits the copy.
- **Waitlists**, which exist nowhere else. The portal is the only record of who joined when, so this is the data you can't lose. Use point-in-time backups and test a restore before registration week.

## The nightly cycle

This job is most of the real work. Make each step explicit and logged:

1. **Import.** Load the CSVs into staging tables and validate: all files present, row counts in a sane range, no section losing most of its enrollment overnight. Then swap them in and archive the raw files. If validation fails, stop the whole run. Allocating against stale data double-books seats.
2. **Reconcile.** For each student sent in an earlier batch: if now enrolled, mark them enrolled, close their other waitlist entries for that course, and email them. If not, record the reason if the SIS gives one and apply the failure policy.
3. **Allocate.** Per section, free seats = capacity − enrolled − sent but not yet confirmed. Take that many from the top of the waitlist, skipping students you can already see would be rejected (time clash, credit limit, already enrolled).
4. **Write and upload the batch** with a batch ID, refusing to produce two for the same night. Only "add" lines in v1.

Each waitlist entry moves through waiting → sent → enrolled, failed or withdrawn, and every transition goes into an append-only log with a timestamp. You will get appeals ("I joined before her"), and you'll need to answer them from records.

## Watch out for

- **Daytime registration competes with the waitlist.** If anyone can take a freed seat through the old channel before your batch runs, your batch fails and waitlist order isn't honored. The registrar must decide whether sections with a waitlist close to direct registration, and whether the SIS can enforce it.
- **Each failure costs a day.** A student the SIS rejects (hold, prerequisite) is discovered the next night, and the seat reaches the next person a night later. Pre-check whatever the CSVs let you.
- **Linked sections and swaps.** Lecture-plus-lab pairs and "drop A only if I get B" are where waitlists get hard. Leave both out of v1. A wrong drop does more harm than a slow add.
- **Auto-enrollment has consequences** (tuition, financial aid, schedule). Students must be able to leave a waitlist until the nightly cutoff, and see when that cutoff is.
- **The batch file can change anyone's enrollment.** Generate it only in code, keep the upload credential on the server, and check that every line traces to a waitlist entry before upload.
- **Students will try to game the order.** Every action is tied to an SSO identity, students can touch only their own entries, and staff overrides are logged.

## Seeing it work

A portal outage gets noticed quickly. A nightly job that silently didn't run does not. Have the job send a summary each night (rows imported, confirmed, sent, failed) and alert someone if none arrives by 7 am. Add an outside uptime check that includes SSO login.

## First slice

Before any UI, prove the loop against the real SIS: take one real export, hand-write a batch enrolling a test student in a test section, upload it, and read the next export. That tells you the file formats, the timing, and what the SIS does with errors and duplicate lines. Then build the thinnest real feature, to keep and grow: a student logs in, joins one waitlist, the nightly job enrolls them, they get an email. Automate deploy and rollback from the start, and test the nightly job against archived real CSVs.

## Open questions for the registrar

1. Does the export run before or after uploads are processed?
2. Does the SIS report rejected lines, and how?
3. Does it have its own waitlists or reserved seats the CSVs don't show?
4. Is there a test instance of the SIS?
5. Is order purely first come, or do class standing and major matter?
6. Does a student who fails keep their place?
