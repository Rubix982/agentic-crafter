# Clinic booking app: design recommendation

## Assumptions

- US or Canada (the $ fee), one time zone. Appointments at a physio clinic are health information, so health privacy law applies.
- 14 therapists at about 30 appointments a week each is roughly 20,000 appointments a year and a few requests a second at peak. One small server and one database will carry this for years.
- One part-time developer during and after the build; nobody on call at night.

## Buy before you build

Online booking, front-desk booking, time off, SMS reminders and no-show fees on a stored card are standard in physio practice-management products such as Jane or Cliniko (confirm the no-show charge works as you want). For 14 therapists a subscription will likely cost less than building and maintaining your own, and it comes with the vendor's security, privacy agreements and support. Build only if you can write down, in a paragraph, what your clinics need that those products can't do. The rest assumes you build.

## Shape

One web app in a mainstream framework the contractor knows well (Django, Rails, Laravel), one PostgreSQL database, on a managed host with automatic backups and point-in-time recovery. A scheduled job runner for reminders and charges; nothing more. Stripe stores the cards, so you keep only a customer ID and never handle card numbers. Twilio or similar sends the texts. The clinic, not the contractor, owns the code repository and the hosting, Stripe, SMS and domain accounts, so someone else can take over.

## Rules that must never break

**No double booking.** A patient online and the front desk on the phone can take the same slot in the same second, and "check it's free, then insert" will sometimes let both through. Put the rule in the database: keep appointments and time-off blocks in one table, with a Postgres exclusion constraint on therapist and time range that skips cancelled entries. The second insert fails and that person is offered another slot.

**Never charge twice.** Use the appointment ID as Stripe's idempotency key and allow one fee record per appointment, so a double click or a retried job can't charge again.

**The 24-hour rule** compares the server-recorded cancellation time with the appointment time. Keep the fee amount and the window as settings, since they're policy and may change.

## The no-show fee is the risky part

It charges someone who isn't there, so complaints and chargebacks start here.

- A person marks the no-show, not a timer, and at first the front desk reviews each charge before it goes out.
- When patients save a card they accept the cancellation policy; store which version and when, because you'll need it in a dispute.
- Most of your 2,500 patients have no card on file. Decide how you collect one (required for online booking? a text link after phone bookings?) and what happens to people who decline.
- Ship it last. If three months is tight, this is what slips.

## Privacy and access

- Store contact details, appointments and a Stripe customer ID; no clinical notes. Reminder texts give clinic, date and time, not the treatment.
- If HIPAA applies, you need business associate agreements with the host and SMS provider; check before choosing them.
- Four roles: patient, therapist, front desk, owner. One permission check runs on every request and denies by default. Patients see only their own appointments, and the public slot view shows free times, never names. Staff use two-factor login. Waiving or refunding fees is owner-only, and every booking, cancellation and charge goes in an audit log with who did it.
- Patients sign in with a one-time code by text or email. Cap how many future appointments one patient can hold and rate-limit booking, so a bot can't empty the calendar.

## When things fail

Booking and cancelling must keep working; reminders and charges can run late. Give every Stripe and SMS call a timeout, mark failed jobs pending and retry them with backoff, and record each reminder as sent so a retry can't text twice. An outside uptime check on the booking page and alerts on failed jobs are enough monitoring. Restore a backup once before launch. If the app is down, staff fall back to the phone and a schedule emailed to the front desk each morning.

## Leaving Google Calendar

Make the app the only official calendar from a fixed cutover date. Avoid two-way sync: two systems writing the same appointments drift apart, and the double bookings come back. Import future appointments once and check them by hand. Therapists who want their schedule on their phones get a read-only calendar feed.

## Build order

1. Front desk books and cancels for a patient, deployed to the real host with the double-booking constraint, automated deploys and backups.
2. Therapist hours and time off; cut over from Google Calendar with staff only, for a week or two.
3. Patient self-booking and cancellation.
4. Day-before text reminders. In the US, start the carrier registration for business texting in week one; approval can take weeks.
5. Cards on file, consent, no-show marking and reviewed charges.

Test each step through the real web pages, using Stripe's test mode, a fake SMS sender and a clock the tests control for the 24-hour rule and reminders. Three part-time months realistically covers steps 1–4.

## Open questions

- What happens to booked appointments when a therapist blocks that time? I'd refuse the block until the front desk moves them.
- Do therapists work at more than one clinic? Are rooms or equipment limited?
- Can new patients book online, or only returning ones?
- Which country's privacy law applies?
- Who handles contested fees, and who maintains the app after launch?
