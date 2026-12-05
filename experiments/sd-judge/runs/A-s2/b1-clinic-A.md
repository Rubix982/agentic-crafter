## Recommendation: try existing software before building

Before you build anything, spend a week trialling two physio practice-management products such as Jane or Cliniko. They already handle multi-clinic scheduling, patient self-booking, text reminders, no-show fees charged to a card on file, and health-privacy rules. They're usually priced per therapist per month. For 14 therapists, that will probably cost less and carry far less risk than one part-time developer building a custom app in three months. Build only if something specific rules them out.

## If you build

**Keep the setup simple.** Build one web app in a mainstream framework your contractor knows well (Rails, Django or Laravel). Use a hosted Postgres database and a managed hosting platform. Use Stripe for payments and Twilio for text messages. At a few hundred appointments a day, you don't need anything more complicated.

**Make the app the master copy of the schedule, not Google Calendar.** Keeping two calendars in sync in both directions takes a lot of work and causes double bookings. At most, copy appointments one way into each therapist's Google Calendar so they can see them there, and treat that copy as read-only.

**What the app stores:** clinics, therapists, appointment types (with lengths), each therapist's weekly hours at each clinic, time off, patients, appointments (booked, cancelled, completed or no-show), and a log of who changed what.

**Avoiding double bookings:** Open slots are working hours minus time off minus existing appointments. Enforce "no overlapping appointments for a therapist" in the database itself, for example with a Postgres exclusion constraint. That way a patient online and the front desk can't both take the same slot at the same moment. Store times in UTC and test the daylight-saving changeover.

**Logins and roles:** There are four roles: patient, therapist, front desk and admin. Patients log in with a one-time code sent by text or email, because 2,500 people won't remember passwords. Staff use passwords plus two-factor login.

**Reminders:** An hourly background job texts patients with appointments tomorrow. It records that each reminder was sent so a retry never texts anyone twice. Include a cancel link. Get patients' consent to texts, honour STOP replies, and leave clinical details out of the message.

**No-show fees (the riskiest part):**
- At booking, save the card through Stripe and get the patient's explicit agreement to the cancellation policy. Your system never stores card numbers.
- For phone bookings, text the patient a secure link to add their card. Staff should never type card numbers in.
- Don't charge automatically. Staff mark the no-show, the system suggests the $40 charge, and a person confirms or waives it. Some charges will fail, so plan how to follow up.
- Decide whether cancelling with less than 24 hours' notice is charged the same as not showing up.

**Privacy:** Appointment data from a health clinic counts as health information. Confirm which rules apply to you (for example HIPAA in the US, or provincial law in Canada). Choose a host and a texting provider that will sign the agreements those rules require. Encrypt backups and log staff access.

**Ownership:** The clinic, not the contractor, should own the code, the Stripe, Twilio and hosting accounts, and the domain name.

## Three-month plan

- **Month 1:** Staff tools: front-desk booking, therapist time off, and importing patients. Run it alongside Google Calendar at one clinic.
- **Month 2:** Patient self-booking and cancellation, plus text reminders. Stop using Google Calendar at that clinic.
- **Month 3:** Saved cards and no-show fees, then roll out to the other two clinics.

If the schedule slips, drop the no-show fees first. Reminders alone usually cut no-shows a lot, and the fee can follow in a later release.

**Settle these early:** Can patients book with any therapist? Do appointment types differ between clinics? Are rooms or equipment limited? How much notice do you need before a booking?