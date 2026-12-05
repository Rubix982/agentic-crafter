**Start by pricing a product before planning a build.** Nothing in your spec is specific to your clinics. Jane App and Cliniko are both built for physio practices with several locations. Out of the box they handle:
- online booking by therapist and location
- front-desk booking
- therapist time off
- text reminders
- cards on file and no-show fees
- charting and insurance billing, which you'll probably want next

For 14 therapists, expect very roughly $250–600 a month including texts (check current prices). You could be live within weeks, and your contractor would spend their time moving you off Google Calendar instead of building a scheduler. Trial both, and build only if a trial finds something you need that they can't do.

**If you build anyway**, keep it small:

- **Shape:** one web app (Django, Rails or Laravel) on a managed Postgres database with point-in-time backups. You'll have about 150 bookings a day, so one server and nothing more complicated.
- **Double booking is the rule that matters.** A patient booking online and the front desk booking by phone can both see 10:00 as free and both save it. Checking first and then saving won't catch this in Postgres. Instead:
  - Put appointments and time-off blocks in one table.
  - Add a constraint that stops two active rows for the same therapist from overlapping in time (`EXCLUDE USING gist (therapist_id WITH =, slot WITH &&)`, which needs the btree_gist extension). The database then refuses the second booking.
  - Show the patient "that slot was just taken".
- **Time:** store each appointment's local date and time with its time zone name (`America/…`), not just UTC. Store therapists' working hours as weekly rules. Daylight saving still shifts reminder times in a single city.
- **Saving cards:** use Stripe's own card fields (Checkout in setup mode, or Elements), so card numbers never reach your servers. That keeps you on the shortest yearly card-security form (PCI SAQ A).
  - Patients who book by phone get a text link to add their card. Staff never type card numbers into your app.
  - Record the wording of the no-show policy the patient agreed to, and when. You'll need it when patients dispute a charge with their bank.
- **No-show fee:**
  - The front desk marks a no-show, and only then is the card charged.
  - Each charge carries the appointment ID as its idempotency key (a Stripe feature), so a retry can never charge twice.
  - Make $40 and 24 hours editable settings, and allow waivers.
  - Keep a history of who booked, cancelled or moved each appointment, and when. That's your evidence when someone says "I did cancel."
  - Handle declined cards. Check the signature on Stripe's webhook calls and ignore repeated events.
- **Reminders:**
  - Run one daily job (say 10:15) and mark each appointment as reminded, so a repeated run doesn't text twice. Get an alert if the job doesn't run at all.
  - Keep treatment details out of the message and honour STOP replies.
  - In the US, start Twilio's business texting registration (A2P 10DLC) in week one, because approval can take weeks.
  - Text only your own country's numbers. Rate-limit any form that sends codes by text, because fraudsters use those forms to send paid texts at your expense.
- **Access and privacy:**
  - Patients see only their own appointments. The server must check who owns each appointment on every request; being logged in isn't enough.
  - Use three roles: patient, therapist, front desk.
  - Physio appointments count as health information. Under US law (HIPAA), that means signed agreements (BAAs) with your host, your text provider and your email provider.

**Roll it out in stages:**
1. **Months 1–2:** staff-only scheduling replaces Google Calendar. Import future appointments, make the old calendar read-only, and optionally give therapists a calendar feed for their phones.
2. **Months 2–3:** patient self-booking and reminders.
3. **Last:** no-show charging, once patients have cards on file and you've announced the policy.

Before anything is designed, have your contractor spend a day at a front desk.

**Questions for you:**
- Does cancelling within 24 hours count as a no-show, or carry a different fee?
- Which country and province or state are you in? That decides the health-privacy and texting-consent rules.
- Can patients book any therapist, or only their own after an assessment?

Sources: Evans, *Domain-Driven Design*, pp. 322 and 353–356; Kleppmann, *DDIA*, p. 247; Skeet, "Storing UTC is not a silver bullet"; Stripe's PCI guide and its idempotency and webhook docs; Kubernetes CronJob docs; Twilio on SMS pumping.