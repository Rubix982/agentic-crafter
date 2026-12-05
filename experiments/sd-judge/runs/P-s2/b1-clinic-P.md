## Main design decisions and trade-offs

1. **Build or buy.** Physio clinic software (Jane and Cliniko, for example) already offers online booking, text reminders and saved cards for a monthly fee per therapist. It's quick to set up and the vendor handles compliance, but you can't customize much and you depend on them. A custom build fits exactly, but it's a lot for one part-time developer in three months, and you'd own its maintenance and security permanently.
2. **Which calendar is the master.** If Google Calendar stays the master, staff habits don't change, but two-way syncing is where double bookings and odd bugs come from. If the app is the master and copies bookings one way to Google, it's reliable, but staff must make changes in the app.
3. **Storing cards.** If Stripe stores the cards, you never handle card numbers and your card-security (PCI) obligations stay small. The downside is that some later charges will fail or need the patient to confirm.
4. **Charging no-shows.** Automatic charges save staff time, but they'll hit patients who came but weren't checked in, which means refunds and disputed charges. Having staff confirm each no-show costs one click and is much safer.
5. **Patient login.** Passwords bring reset requests. One-time codes by text or email are easier for patients who book a few times a year.
6. **Privacy rules.** This is health data, so HIPAA applies in the US and PIPEDA plus provincial laws in Canada. Vendors must sign the required agreements, reminders shouldn't include clinical details, and texting needs patient consent and STOP handling.
7. **Architecture.** For 14 therapists and 2,500 patients, one app and one database is plenty. Splitting it into separate services would add cost and nothing else.

## Recommendation: buy, unless a trial turns up a dealbreaker

Your requirements are standard for physio clinics. Vendors have already solved the hard parts: payments, privacy compliance, reliable texting and preventing double bookings. Trial two products with your front desk and a couple of therapists, and check that each one handles:

- three locations
- therapist time off
- front-desk booking for patients who phone in
- a 24-hour cancellation cutoff
- $40 no-show fees charged to the saved card
- text reminders
- exporting your data

Then pay your contractor to move over patients and future appointments, set things up and train staff. That fits comfortably in three months.

## If you build anyway, keep it simple

- **Stack:** one app (Django, Rails or Laravel) with a Postgres database, on a hosting provider that will sign a health-data agreement.
- **Data:** clinics, therapists, weekly availability, time off, appointment types, patients and appointments. The database itself should block double bookings, not just the app code, so two people can't grab the same slot at once.
- **Calendar:** the app is the master and copies bookings to each therapist's Google Calendar so they can still see their day there.
- **Payments:** use Stripe to save the card at booking, along with the patient's clear agreement to the no-show policy. The front desk marks a no-show, then the app charges $40 and records the result.
- **Reminders:** use Twilio for texting. A daily job texts the next day's patients and records each text so a retry never sends a second one.
- **Times:** store times in a single standard format and calculate the 24-hour cutoff in your local time.

**Rough plan:**
- Weeks 1–4: data model, front-desk booking, therapist time off
- Weeks 5–8: patient booking and cancelling, login, Stripe
- Weeks 9–10: text reminders, Google Calendar copy, import of existing data
- Weeks 11–12: pilot at one clinic, then roll out to the other two

That schedule has no slack. If it slips, drop the Google Calendar copy first, then charge no-shows by hand from Stripe's dashboard.

Either way, your current patients have no card on file. Collect their cards and policy agreement at their next visit, and don't charge a no-show fee to anyone who hasn't agreed to the policy.