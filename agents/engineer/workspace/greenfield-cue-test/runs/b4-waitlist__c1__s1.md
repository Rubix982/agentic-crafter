# Waitlist portal on a nightly-batch SIS

## What the constraint means

The SIS stays the system of record, and you can talk to it once a night in each direction. So the portal never enrolls anyone itself. It holds the waitlists, reads each night's export to see which seats are free, decides who gets them, and sends those adds in the next upload. Assuming the export runs after the night's batch processing, a seat freed on Monday appears in Monday night's export, goes out in Tuesday's upload, is processed Tuesday night and shows as enrolled on Wednesday morning. Tell students "usually within two days," not "automatically."

## Settle these first

**Is the waitlist the only way into a full section?** I assume students can still register directly in the SIS, in real time. If so, the students who keep checking back will take freed seats during the day, before your export sees them, and the waitlist only gets seats nobody grabbed. The fix is a policy: once a section has a waitlist, it is closed to direct registration and filled only through the batch. Find out whether the batch can close a section and whether batch adds can override a closure. If the SIS can't support that, the portal still helps, but don't promise students their place in line is honored.

**What does the SIS do with your file?** Find out whether it enforces section capacity, whether it processes lines in file order, whether one bad line rejects the whole file, and whether it returns a results file. If it enforces capacity and processes in order, you can list one or two backup students per section, so a seat isn't lost for a day when the first student fails a prerequisite check. If it doesn't enforce capacity, never send more adds than free seats. If there's no results file, you only learn outcomes by comparing the next export with what you sent.

## Architecture

Keep it small: two people have to run it through registration week.

- One web app in a stack the developers already know, behind university single sign-on, with one PostgreSQL database. No microservices, queues or Kubernetes.
- **Import job.** Load the CSVs into staging tables, check them, then swap them in within one transaction. Keep every night's raw files. Compare row counts and totals against the previous night; a truncated export taken at face value can make full sections look half empty. If the checks fail, keep yesterday's data and skip allocation that night.
- **Allocation job,** after a good import. Free seats are capacity minus enrolled minus adds still in flight. Walk each waitlist in order, skip students who would obviously fail (already enrolled, a time conflict with their current schedule, holds if the export carries them), and write the batch file. Give each line an ID.
- **Reconciliation,** after the next import. Match what you sent against the export. Enrolled students leave the waitlist and get an email. Students rejected for their own reasons (prerequisite, hold, credit limit) are removed and told why. Anyone turned away because the section filled, or by a system error, keeps their place.
- **Upload.** Automate it if the SIS can take files over SFTP or similar; a manual nightly step during registration week is a risk to raise now. Start with registrar staff approving each batch on an admin screen before it goes, and drop that step once you trust the output.
- **Student pages:** course search, join or leave a waitlist, and your waitlists with your position and the date the data is from. Never show other students' names (FERPA).
- **Admin pages:** view and edit waitlists, pause a section, see each batch and its results.
- **An append-only event log.** Students will dispute their position, and you need to show exactly what happened.

## Load

18,000 students is small for this. Course data changes once a day, so browsing can be cached almost entirely, and joining a waitlist is one small insert. Take the join timestamp from the database, not the browser, so order is decided in one place. When registration opens, the likelier bottleneck is single sign-on, so load-test the login path with the identity team.

## Policy decisions for the registrar

- **Auto-enroll or offer-and-accept.** Offer-and-accept adds at least a day per offer on a nightly cycle, and a seat sits idle while a student ignores email. I'd auto-enroll, with explicit consent at join time and the ability to leave until the nightly cutoff.
- **Conflicting waitlists.** If two of a student's waitlisted sections meet at the same time and both open the same night, send only one. Either block joining the second or let students rank them. Check credit limits across waitlists the same way.
- **Swaps** ("drop my 9 a.m. section only if I get the 11 a.m."). Build them only if the batch can drop and add atomically; otherwise a student can lose both. I'd leave them out of version one.
- **Ordering.** Pure first-come, or priority by year or major? Reserved seats break the simple capacity arithmetic.
- **Cutoff.** Stop allocating at the add/drop deadline and expire waitlists then.

## Also watch

- Linked sections (a lecture that requires a lab), cross-listed courses and combined sections. Learn how they appear in the export and how the batch must enroll them. This is often the messiest part.
- Nightly jobs need alerts that reach a person, a short runbook and one switch to hold the batch.

## Order of work

1. Get the export and batch specifications, sample files and a test SIS if one exists, and answer the questions above.
2. Ship read-only course browsing. It's low risk and gets a real load test during registration.
3. Pilot waitlists with a few departments, staff approving each batch, then open to everyone and automate the upload.
