**My recommendation: try existing software before you build anything.**

Physiotherapy practice software like Jane and Cliniko already does everything on your list: multiple locations, separate availability for each therapist, online and front-desk booking, text reminders, and no-show fees charged to a saved card. These products also handle the hardest parts: health-privacy law, card security, text-message consent rules, and keeping the system running. Trial one at a single clinic for two weeks. Only build if you find something it can't do.

**Why building is risky for you**

- **Time:** At about 20 hours a week, your contractor has roughly 250 hours over three months. That's enough for a demo, but tight for software that stores health data and charges cards.
- **Support:** When booking stops working at 8am on a Monday, who fixes it? One part-time developer means one point of failure.
- **Privacy law:** Appointment records count as health information. Depending on where you are (HIPAA in the US, PIPEDA and provincial law in Canada), you'll need approved hosting, signed agreements with vendors, a log of every change, and a plan for data breaches.

**If you build, keep it simple**

- **One app, one database.** At your size, use a common framework (Rails, Django or Laravel) with managed hosting and a managed Postgres database. Don't split it into many small services.
- **Stop using Google Calendar as the master copy.** Keeping two calendars in sync both ways causes conflicts, duplicates and lost edits. At most, send a read-only copy to Google so therapists can see their schedules.
- **Prevent double-booking in the database itself.** A Postgres rule that rejects overlapping times for the same therapist stops two patients from grabbing one slot at once.
- **What to store:** clinics, therapists, weekly schedules, time off, appointment types, patients, and appointments (booked, cancelled, attended or no-show). Also keep a record of who changed what. You'll need it when a patient disputes a fee.
- **Payments:** Use Stripe. It saves the card at booking and lets you charge it later without the patient present. Card numbers never touch your own servers, which keeps most card-security rules off your plate.
- **Text messages:** Use Twilio or a similar service, sent automatically once a day. Keep messages short, like "Appointment tomorrow 10:00, Northside clinic. Reply C to cancel," with no treatment details. Record each patient's consent and honour STOP replies.
- **Login:** Patients sign in with a link or code sent to their email or phone, so there's no password to forget. Staff get accounts with role-based access and two-step login.

**No-show fees are mostly a policy question**

- When the card is saved, get the patient's clear agreement to the $40 fee and the 24-hour rule.
- Don't charge automatically. The front desk marks the no-show, someone checks it (cancellations by phone, emergencies, staff mistakes), and then charges with one click.
- Decide what happens when a charge fails. Make sure phone cancellations are logged with the time they came in.

**Suggested schedule if you build**

1. Weeks 1–6: front-desk booking, therapist time off, and moving existing appointments over from Google Calendar.
2. Weeks 7–10: patient self-booking and cancellation, plus text reminders.
3. Weeks 11–12: a pilot at one clinic, with phone booking still running alongside.
4. After launch: saved cards and one-click no-show charges. Until then, collect fees manually.

**One question:** which country or province are you in? That decides your privacy and text-message consent rules, and could change some of the details above.