# Design recommendation: clinic booking app

## 1. First, check whether to build at all

Everything on your list (multi-location online booking, time off, front-desk booking, SMS reminders, card on file, no-show fees) is standard in off-the-shelf physio practice software such as Jane or Cliniko. Building it means a part-time contractor owns patient-data security, card payments and SMS compliance for as long as the system runs. I'd spend a week trying two or three of these products. Build only if they can't do something specific you need, and write that reason down, because it's where the custom effort should go.

The rest assumes you build.

## 2. Keep it small

Fourteen therapists at roughly ten appointments a day means about 150 bookings a day, and 2,500 patients is a few megabytes. One web application, one PostgreSQL database, one managed host. No microservices, queues or caching. Use whichever mainstream framework the contractor knows best (Django, Rails, Laravel) with server-rendered pages. Stripe for cards and Twilio or similar for SMS, each behind one small module.

## 3. The rules that matter

**Must never break:**

- No therapist is double-booked. Enforce this in the database (a PostgreSQL exclusion constraint on therapist and time range for active appointments), not only in code, because a patient and the front desk will eventually book the same slot at once.
- No one is charged without having accepted the policy, or charged twice for one appointment.

**Today's policy, likely to change:** the 24-hour window, the $40 fee, reminder timing. Keep them as settings, not code.

Compute open slots on each request from working hours minus time off minus appointments. At this size it's fast and never stale. Store times in UTC, display local time, and test the daylight-saving weekends.

## 4. Payments

- Never handle card numbers. Use Stripe's hosted card form to save a card for later charges, and record that the patient accepted the cancellation policy (when, and which wording).
- For phone bookings, the front desk texts or emails the patient a link to add a card. Staff shouldn't type card numbers.
- Don't auto-charge at first: a wrong charge costs goodwill and invites a dispute. The therapist marks a no-show; the front desk confirms each charge from a list; the appointment ID is the idempotency key, so a retry can't double-charge. Declines go back on the desk's list.
- If time runs short, launch without fees and charge manually from the Stripe dashboard.

## 5. Reminders

A daily scheduled job sends reminders for tomorrow's appointments and records each send, so a rerun can't send twice. A booking made for tomorrow after the job has run gets its reminder immediately. The message carries clinic, time and a link to manage the booking, with no treatment details. Collect SMS consent and honor STOP replies. In the US, carrier registration for business texting (A2P 10DLC) can take weeks; start it in week one.

## 6. Privacy and security

Appointment records at a health clinic are health information. Confirm which law applies (HIPAA in the US, provincial law in Canada) and choose hosting, SMS and email vendors that will sign the required agreement (a BAA under HIPAA).

- Staff accounts with roles (front desk, therapist, admin) and two-factor login. Permission checks live in one server-side layer that denies by default, including when a check errors.
- Patients sign in with a one-time code by SMS or email and see only their own appointments. The public slot view shows no names.
- Rate-limit login and booking so codes can't be guessed and bots can't fill the calendar.
- An audit log of who booked, cancelled, marked no-shows and charged.

## 7. Replace Google Calendar; don't sync with it

Two-way sync gives you two schedules that can disagree about who is booked when. Pick a cutover date, import future appointments by script, and freeze the shared calendar. If therapists want appointments on their phones, give them a read-only calendar feed without patient names.

## 8. Order of work

1. **Weeks 1–4: staff scheduling.** Clinics, therapists, working hours, time off, front-desk booking, a therapist day view. Deploy to production and move one clinic onto it. It's the thinnest real slice.
2. **Weeks 5–8: patient self-booking and cancellation**, with card capture and policy consent. Move the other clinics.
3. **Weeks 9–12: SMS reminders, no-show marking, staff-confirmed charges.**

From the first deploy: automatic deploys from git, a staging copy using Stripe and Twilio test modes, configuration in version control, managed database backups with point-in-time restore, and one restore actually tested. Test slot calculation, double-booking, the cancellation window and fee eligibility through the real web endpoints. Treat this as code to keep and grow.

## 9. Knowing it works

- An outside uptime check on the booking page.
- An alert if the reminder job didn't run or sent fewer messages than appointments due.
- A daily email to you: online bookings, reminders sent, no-shows, charges, declines.
- A printable next-day schedule, so an outage means phone bookings on paper.

An hour down costs a few missed online bookings, so one server with good backups is enough.

## Open questions (assumptions in brackets)

- Does a cancellation inside 24 hours carry the fee, like a no-show? [Yes; patients can still cancel online, with a warning.]
- Must every patient have a card on file to book? [Online, yes; phone bookings get a link but aren't blocked.]
- Are rooms or equipment limited, or only therapist time? [Only therapist time.]
- Appointment types and lengths; do patients pick a therapist? [A few fixed types; a named therapist or "first available".]
- Do therapists split days between clinics? [Supported: hours are set per clinic.]
- Insurance billing and clinical notes? [Out of scope.]
- Which country? [Decides privacy law and SMS registration.]
