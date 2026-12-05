## Design decisions and trade-offs

**1. Which system holds the official enrollment record?**
If the portal holds it, students see results right away. But the portal's records stop matching the SIS whenever the SIS rejects a request or someone registers in the SIS directly. If the SIS holds it, the two systems are easy to keep in sync, but enrollments are only confirmed overnight.
→ **The SIS holds enrollment; the portal holds only waitlists.**

**2. How fast should seats be filled?**
Showing a "provisional" enrollment right away feels instant, but sometimes you'll have to take it back. Filling seats once per night is slower (up to a day) but never shows a student something false.
→ **Once per night, and the UI says so plainly.**

**3. Enroll automatically, or offer the seat and wait for a yes?**
With a nightly cycle, waiting for students to accept adds a full day to every round. Enrolling automatically is fast but may enroll someone who no longer wants the class.
→ **Enroll automatically; students can leave a waitlist up to a daily cutoff (e.g. 10pm).**

**4. SIS rejections** (holds, time conflicts, credit limits, prerequisites)
Copying the SIS rules into the portal avoids wasted nights, but the copy goes out of date. Letting the SIS reject is simpler, but each rejection leaves a seat empty for a day.
→ **Check the simple rules using the exported data; the SIS has the final say.** If the SIS processes uploads in order and won't go over capacity, list a few extra students per section so a rejection doesn't leave a seat empty.

**5. Students skipping the line**
While the portal manages the waitlist, anyone can take a freed seat directly in the SIS during the day. You can either accept that, or the registrar makes the portal the only way to add a waitlisted section (or closes those sections in the SIS, if the upload file can do that). This is a policy decision to make with the registrar.

**6. Loading the nightly files**
Reloading everything each night is simple and fixes any errors from the night before. Loading only the changes breaks easily. → **Full reload; keep the changes only for audit and emails.**

**7. Architecture for two developers**
Microservices and message queues add operations work you can't staff and handle load you won't have. Even at peak, 18,000 students mostly means catalog reads (easy to cache) plus small waitlist writes. → **One application and a Postgres database.**

## Recommended design

One web app in a language the team already knows, a managed Postgres database, campus single sign-on, and one scheduled nightly job:

1. **Import:** Load the CSVs into temporary tables and check row counts and columns. If anything looks wrong, stop and alert someone. Never assign seats from a cut-off file. Then replace the live tables in one transaction.
2. **Check last night's results:** Compare last night's upload with the new export. Mark an entry *Enrolled* only once the export shows it, and mark the rest *Rejected* with the reason. Remove students from waitlists for sections they're now enrolled in.
3. **Assign seats:** Open seats = capacity − enrolled − already submitted. Fill them from the waitlist in order. The database assigns the order numbers and allows each student only one entry per section.
4. **Write the upload:** Create the upload file with a batch ID and mark those entries *Submitted*. If the job runs twice, it must not submit anyone twice.
5. **Notify:** Email students their results every morning.

The portal shows each student's place in line, their status, and when the data was last updated ("as of 2:00am").

## Confirm before building

- **Job order:** Ask the SIS operations team to process uploads *before* the nightly export runs. That way results appear the next morning instead of two days later. You can't change the system, but you may be able to change when its jobs run.
- **How the upload is processed:** whether it runs in file order, whether it stops at capacity, and how it reports errors.
- **Waitlist rules:** first come first served or priority by year, the maximum number of waitlists per student, and when add/drop ends. Make these settings rather than code, because the registrar will change them.