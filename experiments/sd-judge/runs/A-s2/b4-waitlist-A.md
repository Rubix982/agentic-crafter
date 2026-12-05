## This is a nightly batch system, not a real-time one

The portal only learns about open seats once a night, and it can only enroll students once a night. So "enrolled automatically when a seat opens" really means "enrolled within one or two nights." That's still much better than students checking back over and over, but the portal must say so clearly: "Seats as of 3:00 a.m. Waitlists are processed nightly." If you promise instant enrollment, students will be angry when it isn't.

## Architecture: one simple web app plus one critical nightly job

- **Web app:** Use the language and framework your team already knows, a managed Postgres database, and the university's single sign-on. 18,000 students is a small load. Course data changes only once a day, so cache it heavily. Two app servers behind a load balancer will handle registration week. Skip microservices, message queues and Kubernetes. Two people can't run them well.
- **Waitlist:** A table that allows only one entry per student per section, with the database assigning each entry's position. The database decides the order, not the browser.
- **Nightly job (the most important part):**
  1. Load and check the exported files. If a file is missing or cut off, stop and alert someone. Never act on a bad export.
  2. Mark each add you submitted last night as confirmed, failed or still pending.
  3. Count open seats as capacity minus enrolled minus pending adds.
  4. Give each open seat to the next waitlisted student who passes every check you can run on the exported data: holds, time conflicts, credit limits and prerequisites. Skip anyone who would fail, and tell them why.
  5. Create, save and upload the batch file. Make sure running the job twice can't enroll anyone twice.
  6. Email students their results.

Keep a copy of every file you receive and send. When a student disputes their waitlist position, you'll need that record.

## Where it will hurt

- **Students registering directly in the old system.** If students can still add classes there, a seat that opens at 10 a.m. may be taken by 11 a.m. Your add then fails and waitlist order means nothing. Code can't fix this; it needs a policy decision. The registrar must make the waitlist the only way into a full section.
- **The order of the nightly jobs.** If the export runs before the batch is processed, you'll see results a night late, and pending adds will look like open seats. Find out the exact schedule, and track pending adds yourself.
- **Error reporting.** If the batch doesn't report a result for each add, you'll only find failures by comparing against the next night's export. Each failure leaves a seat empty for another day.
- **Outdated waitlist entries.** A student who joined a waitlist in week one may have found another section since. Make leaving a waitlist easy, send reminders, and check credit limits before adding anyone.
- **Running it.** During registration week the nightly job is critical. Build a test mode that runs without uploading, a screen where the registrar can override results, and alerts that reach a person before 7 a.m.

## Questions to settle before writing code

1. Can students still register directly in the old system?
2. What is the exact nightly order of the export and the batch processing?
3. Does the batch report success or failure for each add?
4. Who gets priority (first come first served, or seniors first, etc.)? When do waitlists close?
5. Is there a test copy of the old system where you can practice uploads?

Get the registrar's answers to questions 1 and 4 in writing. Those answers will decide whether the system is fair more than any code will.