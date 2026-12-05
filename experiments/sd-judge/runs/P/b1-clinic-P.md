## Main design decisions and trade-offs

1. **Build or buy.** Clinic software such as Jane or Cliniko already does online booking, text reminders and no-show fees. Buying gets you live in weeks, with most of the privacy and security work done for you. The downsides are a monthly fee per therapist and less control. Building fits your clinics exactly, but your one part-time contractor would own payments, health-data privacy and support alone.

2. **Where the schedule lives.** Keeping Google Calendar as the master copy is familiar, but keeping it in sync with a new app both ways leads to double bookings. Making the app's own database the master is reliable, but staff have to change habits.

3. **How open slots are worked out.** Creating a fixed set of slots in advance is simple but rigid. Working them out from each therapist's weekly hours, minus booked appointments and time off, is flexible and only a little more work.

4. **Preventing double bookings.** Checking in the app's code is easy but can fail when two people grab the same slot at the same moment. A rule enforced by the database itself can't be bypassed.

5. **Patient login.** Passwords are familiar but lead to "I forgot my password" calls. One-time codes sent by text or email are easier for patients, but only work if the messages arrive.

6. **No-show fees.** Charging automatically saves staff time. But charging someone by mistake (for example, they came but weren't checked in) leads to disputes and refund demands through their bank. Having staff confirm the no-show and then charge with one click takes seconds and prevents most mistakes.

7. **Overall structure.** One app on a managed hosting service is cheap and one person can run it. Splitting it into many separate services adds nothing at your size.

## Recommendation

**First, get quotes for ready-made clinic software.** What you've described is standard in that market. With three months and a part-time developer, buying is the lower-risk choice. I'd only build if you have ways of working those products can't handle.

**If you build:**

- **Technology:** a web framework your contractor already knows (Django, Rails or Laravel), a managed Postgres database and hosting, and a background task runner for reminders. Use Stripe for cards and Twilio for texts.
- **Data:** clinics, therapists (some work at more than one clinic), weekly schedules, time off, appointment types with set lengths, appointments, patients, and a log of who changed what. The app's database is the master copy, with a database rule that blocks overlapping appointments. While you switch over, copy changes one way into Google Calendar, then stop using it.
- **Roles:** patient, therapist, front desk and admin. The front desk uses the same booking screens, plus a patient search. Patients log in with one-time codes.
- **Payments:** save cards through Stripe and never store card numbers yourself. Patients must clearly accept the fee policy. Existing patients add a card at their next booking. A charge made when the patient isn't present can fail (expired card, or the bank asks for verification), so flag failures for the front desk.
- **Cancellations:** your wording suggests that cancelling less than 24 hours ahead is charged the same as a no-show. Please confirm that. Let patients cancel online at any time, and mark late cancellations as eligible for the fee.
- **Reminders:** send one batch around 5pm the day before. Record each patient's consent to texts, honour STOP replies, and keep clinical details out of the messages.
- **Privacy:** appointment data is health information. Choose hosting, text and email providers that meet your local rules (in the US, that means signing HIPAA business associate agreements).

**Timeline:** three months part-time is tight, so work in phases:

- **Weeks 1–6:** staff scheduling, replacing Google Calendar.
- **Weeks 7–10:** patient booking, saving cards, reminders.
- **Weeks 11–12:** no-show charging, importing patients and future appointments, and a week running the new and old systems side by side.

Leave waitlists, two-way texting and recurring bookings for later.