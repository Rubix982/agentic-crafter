# Design recommendation: waitlist portal on a nightly-batch SIS

## The constraint that shapes everything

The portal cannot enroll anyone. It can only ask the SIS once a night, and it learns whether the request worked from the next night's export. A seat freed Monday morning shows up in Monday night's export; the student goes into Tuesday's batch, the SIS processes it Tuesday night, and Wednesday's export confirms it. That is roughly a day and a half from drop to enrollment, longer if the export and batch run in an unhelpful order. In registration week that is a large share of the add/drop window.

So promise students enrollment "within about two days, in waitlist order", not instantly. The SIS is always the source of truth: the portal never assumes an enrollment happened until the export shows it.

## Architecture: keep it boring

Build one web application, one Postgres database, and a few scheduled jobs. Nothing upstream is real time, so websockets, message queues and microservices buy nothing.

1. **Importer.** Loads the nightly CSVs into staging tables and validates them (schema, row counts against yesterday) before swapping them live. If validation fails, it stops and alerts; allocating from a truncated file is worse than skipping a night.
2. **Web portal.** SSO login, course browsing, joining and leaving waitlists, and a status page showing position, what was submitted and what happened. Every seat count shows its timestamp ("as of 4:00 this morning").
3. **Allocator.** Runs at a fixed evening cutoff. For each section, open seats = capacity − enrolled (from the export) − pending requests whose outcome isn't visible yet. It walks the waitlist in order, skips students the export shows are ineligible (already enrolled, time conflict, credit limit, hold), and writes the batch file.
4. **Uploader and reconciler.** Uploads the batch. After the next export, it matches each submitted row to an outcome, marks the entry enrolled or failed with a reason, and emails the student.

Model each waitlist entry as a state machine: waiting → submitted (batch ID) → enrolled or failed, plus withdrawn and expired. Keep every imported and uploaded file permanently. Never resubmit a row until the export confirms the previous attempt did not take. When students dispute their position, the record of join times and batch contents settles it.

## The biggest risk: racing live registration

I'm assuming that "keep checking back" means students check the SIS's own self-service, which sees freed seats immediately. If that stays open for waitlisted sections, a student refreshing the SIS takes the seat hours before the portal's batch runs, and the waitlist will rarely deliver. The options are:

- The registrar closes waitlisted sections to direct registration in the SIS (a closed or permission-only flag, ideally settable through the batch file), so freed seats only go through the waitlist.
- Accept the race and call the waitlist best effort, which is not the product described.

Settle this with the registrar before building anything else.

## Policy decisions that belong to the registrar

- **Ordering.** Pure first-come invites a stampede at opening, for a system that acts only at night. Consider ordering by day joined, then class standing or lottery within the day. That removes the reason to script requests and flattens peak load.
- **Consent and swaps.** Auto-enrollment adds a course and may add tuition, so students should accept that explicitly when joining. Let them say "drop X if I get Y"; otherwise a student holding another section at the same time can never be enrolled.
- **Multiple waitlists.** Cap how many a student can join and let them rank them, so two conflicting seats opening the same night have a defined winner.
- **Failures.** When a request fails, does the student keep their place?
- **Cutoffs.** When the list freezes for tonight's batch (later changes apply tomorrow, and the UI says so), and when waitlists close for the term.
- **Restricted sections.** Exclude prerequisite or permission-only sections unless the export carries enough data to check them.

## Questions for the SIS team

1. When does the export run relative to batch processing? This sets the real latency.
2. Can either run more than once a day during registration week? Twice a day roughly halves the delay.
3. Does batch processing produce a per-row result file, or must outcomes be inferred from the next export?
4. Does the SIS enforce capacity, time conflicts and holds on batch adds? If not, a portal bug can over-enroll a section.
5. Does one bad row reject that row or the whole file?
6. Are rows processed in file order, so a drop and an add for the same student can share a batch?

## Load and operations

18,000 students is small. The catalog changes once a day, so cache it. The only contended write is joining a waitlist, a single insert with a unique (student, section) constraint. One Postgres instance and two application instances will handle registration week; load-test to that peak anyway and rate-limit per student.

The part that will actually fail is the nightly pipeline, and a missed night costs every waitlisted student a day. Alert on every step, add a dry-run mode that builds the batch without uploading it, have a person approve the batch for the first few cycles, and write a runbook so either developer can recover alone.

The exports hold FERPA-covered records: use SFTP, encryption at rest and access logging.

## Assumptions

- Students still register for open seats directly in the SIS, and drops happen there; the portal sees both only through the export.
- The export includes capacity, enrollment, schedules and holds. Without schedules and holds, more requests will fail, and each failure costs a student a day.
