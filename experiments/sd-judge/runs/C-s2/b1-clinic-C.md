I'd start by trialling Jane App and Cliniko rather than building. If you still build, there are five things a part-time contractor is likely to get wrong.

**Try both products for two weeks.** Both are made for physio clinics. They already handle online booking by clinic and therapist, front-desk booking, time off, SMS reminders and charging a card on file; test the no-show fee step during the trial. Both also sign the health-privacy contracts you'll need. For 14 therapists, expect a few hundred dollars a month (get current quotes). Three months of a part-time contractor costs roughly $20–40k, and then you maintain the system forever. Booking software isn't what makes your clinics different, so build only if the trial shows a gap you can't live with.

**If you build:**

*Shape.* One web app in whatever framework your contractor knows best. Use PostgreSQL, a managed host, Stripe for payments, Twilio for texts and an email service. The load is tiny, about 150 appointments a day, so a background-job runner is the only extra piece.

*Google Calendar.* From switch-over day, the app is the only calendar. Copy future appointments across once. If therapists want Google Calendar, give them a one-way, read-only feed. Never sync both ways: the two copies drift apart without any error. Switch over one clinic at a time.

*Double booking.* A patient online, the front desk on the phone and a therapist blocking time off can all claim 10:00 at the same moment. "Check for a clash, then save" doesn't catch this at PostgreSQL's default settings. Keep appointments and time off in one table, and add a database rule (an exclusion constraint) that rejects any two overlapping entries for the same therapist.

*Times.* Store each appointment as a local time plus the clinic's time zone. Work out the 24-hour cutoff and the reminder time from that.

*Patient sign-in.* Use a one-time code or emailed link, not passwords. Every view or cancel request must check that the appointment belongs to the signed-in patient. If anyone can type a phone number and get a text, fraudsters will use the form to send texts that run up your bill. Allow only your own country's numbers, limit how often each number and connection can ask, and set a spending alert.

*Reminders.* An hourly job texts appointments 20–28 hours away and marks each one as reminded. If the job runs twice, nobody gets two texts; if it misses an hour, the next run catches up. Get an alert if it hasn't succeeded in three hours. Say only the time and clinic, never the treatment. In the US, the required registration for business texting can take weeks, so start it in week one.

*No-show fee.*
- Collect cards through Stripe's own payment fields (Checkout or Elements). Card numbers then never reach your server, and your yearly card-security paperwork stays at the shortest form, SAQ A.
- The front desk must never type card numbers into your app; that moves you to the longest form. Instead, text the patient a link to add a card.
- Show the 24-hour policy when the patient saves a card, and record that they agreed, with the time. That record is your evidence if someone disputes a charge.
- Charge only after staff mark an appointment as a no-show, not automatically.
- Tag each charge with the appointment's ID (Stripe calls this an idempotency key), so a retry can't charge twice.
- Check that payment notifications really come from Stripe, ignore repeats, and put declined charges on a list for the front desk.

*Health data.* Appointment records are health information. Sign data-protection contracts with your host, text and email providers (in the US this contract is called a BAA). Keep patient names and phone numbers out of error logs, and test restoring a backup before launch.

*Order.*
- Month 1: staff booking replaces Google Calendar at one clinic.
- Month 2: patients book and cancel online, and reminders start, at all three clinics.
- Month 3: cards and no-show fees, the riskiest part.

**Questions for you**
- Which country are you in? That decides which health-privacy law applies.
- Do bookings need to flow into an existing system for clinical notes or billing?
- Does cancelling less than 24 hours ahead also cost $40, and who can waive the fee?
- Can patients pick any therapist, and do appointment types have different lengths?

Sources: Kleppmann, *Designing Data-Intensive Applications* pp. 247–249, 453; Stripe's PCI guide and idempotency docs; Kubernetes CronJob docs; Twilio on SMS fraud; Skeet, "Storing UTC is not a silver bullet"; Evans, *Domain-Driven Design* ch. 15.