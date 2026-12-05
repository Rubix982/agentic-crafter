**Build or buy first.** Ask your SIS vendor whether its batch format already supports a waitlist or an "enroll only if a seat is free" transaction. Also price a seat-alert service of the Coursicle kind. Alerts don't enroll anyone, and nothing bought will do automatic enrollment against a nightly export. So building is probably right, but count the cost: about two developers for a semester, plus on-call every registration week.

**Tell students the truth.** A seat that shows as open in tonight's export can only become an enrollment in the following night's run. The waitlist moves at most once a night. The portal should show "seat data as of 2:00 a.m." and promise "enrolled within about a day, confirmed by email", not instant enrollment.

**Shape**
- One web app with managed PostgreSQL behind university single sign-on. It holds protected student records, so give staff only the access they need.
- 18,000 students is small. The catalog changes once a day, so serve it from cache. The only writes are joining or leaving a waitlist. Load-test the minute registration opens.
- Keep your own data model. An importer translates the CSVs, so SIS codes and quirks stay inside it.

**The nightly cycle (the core, so build it first)**
1. **Load and check the export.** Load it into fresh staging tables and check it before using it: the file is there, and row counts and enrollment totals are close to yesterday's. If anything looks wrong, stop, keep yesterday's data and alert someone. A cut-off file looks like thousands of drops and would auto-enroll thousands of students. Stale is better than wrong.
2. **Match up last night's batch.** Mark each request enrolled, rejected (with the reason) or missing. Email the students. After a rejection, move to the next person.
3. **Count open seats.** Open seats = capacity − enrolled − requests still pending. Pick the next eligible students in waitlist order.
4. **Write and upload the batch.**
   - Give the file a batch ID and record it as sent before uploading.
   - Never send more lines than there are open seats. An empty or oversized result must never mean "everyone".
   - Upload it exactly once. If the SIS doesn't reject duplicates, a second upload enrolls students twice.
   - Check each new file against the stored ones, so the same request never goes out twice.
5. **Alert if no run has succeeded by a set hour.** A job that never starts never fails, so failure alerts alone won't catch it.

**Rules**
- **Waitlist records:** one entry per student per section. Position comes from a database sequence. Keep an append-only history of joins, leaves, requests and outcomes, because you will get appeals.
- **Consent:** students must explicitly opt in to auto-enrollment, since it may add tuition. Set a nightly cut-off; leaving after it doesn't stop that night's request.
- **Waitlist order:** first come first served, seniors first, or seats held for majors. Store this as a setting the registrar can change, not as code.
- **Seats taken directly in the SIS:** if students can still register there during the day, seats you count as open may be gone by night. What happens then depends on the SIS. If it rejects adds to full sections, you move on to the next student. If it over-enrolls, the registrar needs a process to fix it, and the cost of that fix is a business decision.

**First slice**
- The import, the waitlist and batch generation, with registrar staff checking and uploading the file by hand for the first term.
- Test early against real export files, and against an SIS test copy if one exists. The CSV documentation will be wrong somewhere.

**Questions for you**
- Does the SIS reject batch adds to full sections? Does it reject duplicate adds?
- Does it produce a results or error file, or do outcomes only show up in the next export?
- Can students register directly in the SIS during the day?
- Can one batch line drop one section and add another (a section swap)?
- Does the export include holds, prerequisites, timetable clashes and credit limits?
- Which waitlist order does the registrar want?

Sources: Kleppmann, *Designing Data-Intensive Applications* p. 527; Beyer et al., *The Site Reliability Workbook* pp. 196, 279, 284; Evans, *Domain-Driven Design* pdf p. 338; Kubernetes CronJob documentation.