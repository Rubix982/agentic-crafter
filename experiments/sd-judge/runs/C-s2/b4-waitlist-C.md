Here's a design for your two developers. One line to set expectations with the registrar: this works as an overnight cycle, not as instant enrollment.

**First, check what you already own.** Many 1990s student information systems (Banner, PeopleSoft, Colleague) came with a waitlist module that was never licensed or is switched off. Ask the vendor before you build anything. Commercial registration front-ends cost five to six figures a year and still face the same nightly batch limit. If the vendor has nothing, build it yourselves.

**Tell students the real timing.** A seat freed on Monday shows up in Monday night's export. Your batch then goes in, and the enrollment appears in a later export. If the SIS processes uploads after it exports, that takes one night; if it processes them before, two. Find out both times exactly, and promise students "within 1–2 days", not "instantly".

**The biggest risk is that nobody holds the freed seat.** Between a drop and your batch, anyone adding directly in the SIS can take the seat. Waitlist order is then ignored and your add is rejected. Ask whether the batch format can reserve seats, change capacity or issue permission overrides. If it can't, the registrar has to choose: accept the gap (you tell the student and keep their place), or require that all adds to waitlisted sections go through the portal. You can't stop it technically.

**Who owns what.** The SIS stays the official record for enrollment, capacity and eligibility. The portal owns only the waitlists. Load the CSVs into staging tables, check them, then switch them in as tonight's snapshot. Do the translation in one import module so the CSV quirks stay there. Keep every waitlist change as a permanent history (waiting → submitted → enrolled or rejected, with the reason). Students will ask "why did she get in before me?"

**Most of the work is the nightly job:**
1. **Check the input first.** Every file must be there, with the expected columns and row counts within about 10% of last night. If not, upload nothing and alert whoever is on call. Stale data is better than wrong data: a missing enrollment file read as "every section is empty" would enroll whole waitlists. Any run with more than about 3× a normal night's adds waits for a person to approve it.
2. **Settle last night's batch.** Enrolled: mark it, remove their other waitlist entries for that course, and email them. Seat taken: put them back at their original position. Not eligible: skip them and tell them why (use the SIS error report if there is one).
3. **Submit.** Open seats = capacity − enrolled − still pending. Take the top N students who pass your own checks (holds, time conflicts, credit limit). The SIS still has the final say.
4. **Make each night's run safe to repeat.** A rerun produces the same file, and an "uploaded" flag stops a second upload. Alert if no batch exists by the upload deadline, because a job that never starts never reports a failure.

When students join a waitlist, they agree to automatic enrollment (it may affect their tuition). They can leave until their entry is submitted.

**The load is modest.** Course data changes once a night, so cache the rendered pages. One app server and a managed Postgres database are enough for 18,000 students. The only write that many students make at once is joining a waitlist. That's one insert, with one entry allowed per student per section and position taken from a sequence. Load-test the moment registration opens, with every student arriving within ten minutes.

**Security.** Use the university's single sign-on. On every request, check that the waitlist entry belongs to the signed-in student. Import only the columns you need, since these are protected student records (FERPA in the US).

**Test the riskiest part first.** You can't run the SIS whenever you like, so day-to-day tests use a fake built from the batch file spec. In week one, push one real add for a test student through the actual SIS, because the spec may be wrong. Then run for one term without uploading: generate the batches each night and compare them with what really happened.

Open questions:
- What are the exact export and upload processing times? Does the upload produce an error report, and are rows processed in file order?
- Can the batch reserve seats or block direct adds? If not, will the registrar accept the gap or route those adds through the portal?
- Do students need "drop A only if I get into B" swaps at launch, or later?

Sources: SRE Workbook pp. 196, 284; Kleppmann, *Designing Data-Intensive Applications* p. 527; Freeman & Pryce, *Growing Object-Oriented Software* p. 88; Kubernetes CronJob documentation.