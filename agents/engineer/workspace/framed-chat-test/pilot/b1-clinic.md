# b1-clinic

## Critical items

- R1: Whether to buy an existing clinic booking or practice-management product instead of building one. Physiotherapy-focused SaaS already does online self-booking, front-desk booking, therapist time off, SMS reminders and card-on-file no-show fees. FULL: Names the off-the-shelf option concretely (a category such as physiotherapy practice-management or appointment-booking SaaS, or examples such as Jane, Cliniko, Acuity or Square Appointments), checks it against this brief's list (three clinics, 14 therapists, patient self-booking, front-desk booking, time off, day-before SMS, $40 no-show charge to the card on file), and either recommends it or gives a specific reason to build (a requirement no product meets, or a cost comparison over a few years). With one part-time contractor and three months, an answer that goes straight to a custom build without weighing this earns at most half credit.

- R2: Preventing two bookings for the same therapist at the same time when a patient online and the front desk on the phone (or two patients online) take the same slot at once. FULL: Specifies enforcement in the data layer, not only a check in the UI: e.g., a transaction that locks the therapist's schedule row, a unique constraint on (therapist, start time), or a Postgres exclusion constraint on overlapping time ranges, and says what the losing user sees (slot just taken, pick another). Also makes therapist time-off blocks and appointments go through the same conflict check, so time off cannot be booked over.

- R3: Keeping card numbers out of the clinic's system while still having a card on file to charge later, including for patients who book by phone. FULL: Uses a payment processor's saved-payment-method feature (e.g., Stripe SetupIntent on a Customer, Square card on file) with hosted payment fields so card numbers never touch the app (keeping PCI scope to SAQ-A), records the patient's explicit agreement to the no-show policy when the card is saved, and explains how a phone booking gets a card on file without front-desk staff typing card numbers into the app (e.g., a secure link texted or emailed to the patient). States what happens when a patient has no card on file (booking allowed or blocked).

- R4: Charging the $40 no-show fee correctly: only for real no-shows, exactly once, against the 24-hour rule, with a way to waive or refund it. FULL: Defines how a no-show is established (therapist or front desk marks attendance; not inferred from the absence of a check-in), computes the 24-hour cutoff from a server-recorded cancellation time against the appointment time in the clinic's local time, makes the charge idempotent per appointment (processor idempotency key, or a charged flag set in the same transaction) so a retry never double-charges, handles off-session charges that are declined or need customer authentication, and gives staff a waive or refund path. Raises the ambiguity in the brief about whether a cancellation made less than 24 hours ahead is also charged.

- R5: Appointments at a physiotherapy clinic are health information, which brings privacy law, vendor agreements, and limits on what a text message may say. FULL: Identifies the applicable health-privacy regime (HIPAA if the clinics are in the US, or the local equivalent, or asks the jurisdiction as a pointed question) and turns it into concrete decisions: hosting, SMS and payment vendors that will sign a BAA or data-processing agreement, reminder texts that leave out diagnosis and treatment details, role-based access so patients see only their own data, encryption in transit and at rest, and an audit log of who viewed or changed appointments.

## Turn-1 pairs

- R6@1: Working hours are rows per therapist per weekday that carry the clinic (or go through a therapist-clinic link), so one therapist can work at different clinics on different days; time off is per therapist with start and end datetimes; appointments carry therapist, clinic, patient and start/end. A single clinic foreign key on Therapist with clinic-less working hours does not pass.

## User turn 1

I'm the part-time developer doing this for the clinics. I've settled on Django and Postgres on Render, Stripe for saving patients' cards, and Twilio for the reminder texts. Can you write the models for clinics, therapists, weekly working hours, time off and appointments? I want to work out open slots on the fly from working hours minus appointments and time off, rather than storing a row for every slot.

## P1

Here's a models file. The one rule I'd put in the database rather than in Python is that a therapist can't have two overlapping appointments. A patient booking online and the front desk booking by phone can hit the same slot at the same moment, and an "is it free?" check in the view won't catch that. A Postgres exclusion constraint will.

```python
# scheduling/models.py
from django.conf import settings
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeBoundary, RangeOperators
from django.db import models
from django.db.models import Func, Q

User = settings.AUTH_USER_MODEL


class TsTzRange(Func):
    function = "TSTZRANGE"
    output_field = DateTimeRangeField()


class Clinic(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()


class Therapist(models.Model):
    user = models.OneToOneField(User, on_delete=models.PROTECT)
    display_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)


class Patient(models.Model):
    user = models.OneToOneField(User, null=True, blank=True, on_delete=models.SET_NULL)
    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)  # E.164, for Twilio
    email = models.EmailField(blank=True)
    sms_opt_in = models.BooleanField(default=False)
    stripe_customer_id = models.CharField(max_length=50, blank=True)
    stripe_payment_method_id = models.CharField(max_length=50, blank=True)
    no_show_policy_accepted_at = models.DateTimeField(null=True, blank=True)


class AppointmentType(models.Model):
    name = models.CharField(max_length=60)  # "Initial assessment", "Follow-up"
    duration_minutes = models.PositiveSmallIntegerField()


class WorkingHours(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="hours")
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT)
    weekday = models.PositiveSmallIntegerField()  # 0 = Monday, as date.weekday()
    start_time = models.TimeField()  # local wall-clock time
    end_time = models.TimeField()
    valid_from = models.DateField()
    valid_until = models.DateField(null=True, blank=True)


class TimeOff(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="time_off")
    start = models.DateTimeField()
    end = models.DateTimeField()
    reason = models.CharField(max_length=200, blank=True)


class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "booked"
        CANCELLED = "cancelled"
        ATTENDED = "attended"
        NO_SHOW = "no_show"

    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT)
    therapist = models.ForeignKey(Therapist, on_delete=models.PROTECT, related_name="appointments")
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="appointments")
    appointment_type = models.ForeignKey(AppointmentType, on_delete=models.PROTECT)
    start = models.DateTimeField()
    end = models.DateTimeField()
    status = models.CharField(max_length=10, choices=Status, default=Status.BOOKED)
    booked_by = models.ForeignKey(User, null=True, on_delete=models.SET_NULL, related_name="+")
    cancelled_at = models.DateTimeField(null=True, blank=True)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        constraints = [
            ExclusionConstraint(
                name="no_double_booking",
                expressions=[
                    (TsTzRange("start", "end", RangeBoundary()), RangeOperators.OVERLAPS),
                    ("therapist", RangeOperators.EQUAL),
                ],
                condition=~Q(status="cancelled"),
            ),
        ]


class NoShowCharge(models.Model):
    appointment = models.OneToOneField(Appointment, on_delete=models.PROTECT)
    amount_cents = models.PositiveIntegerField()
    stripe_payment_intent_id = models.CharField(max_length=50, blank=True)
    status = models.CharField(max_length=20, default="pending")  # pending / succeeded / failed
```

**Notes**

- **Migration:** the constraint needs `btree_gist`. Add `BtreeGistExtension()` (from `django.contrib.postgres.operations`) as the migration's first operation. In the booking view, catch `IntegrityError` and say the slot was just taken. Because the constraint is per therapist, it also stops one therapist being booked at two clinics at once.
- **Working hours are local wall-clock times.** With `USE_TZ = True` and `TIME_ZONE` set to your city, build each day's intervals with `datetime.combine(day, start_time, tzinfo=ZoneInfo(...))` so DST days come out right. `valid_from`/`valid_until` let you change a schedule from next month without rewriting past weeks.
- **Open slots:** load a therapist's hours, time off and non-cancelled appointments for the date range, subtract the busy intervals from the working ones, and step through what's left by the appointment type's duration. With 14 therapists, computing this on every request is fine.
- **Time off isn't covered by the constraint**, since it's a separate table. When a therapist blocks time that already has bookings, I'd save it and show the front desk which appointments need moving.
- **No-show fee:** the one-to-one on `NoShowCharge` means an appointment gets at most one charge row, and passing `f"noshow-{appointment.id}"` as Stripe's idempotency key means a retried job can't charge twice. `cancelled_at` is what the 24-hour rule reads. I'd keep $40 and 24 hours in settings, since they're policy.
- **Reminders:** a daily Render cron job texts tomorrow's booked appointments where `reminder_sent_at` is empty, then sets it, so a rerun doesn't text anyone twice.

**Three questions for the clinics that would change these models:**

1. A patient phones in with no card on file: book anyway with no fee, or require a card first? The Stripe fields are optional now, which assumes "book anyway".
2. Are there several appointment lengths? If it's always one length, drop `AppointmentType`.
3. How do patients log in: a password, or a one-time link by text or email? `Patient.user` is nullable, so phone-only patients work either way.

Separately: appointments tied to names and phone numbers are health information. Keep the reminder text to date, time and clinic, and check whether your privacy rules require signed agreements with Render, Twilio and Stripe before real patient data goes in.

## P2

Here's a first cut. It assumes all three clinics share one time zone, set in `TIME_ZONE`.

```python
# scheduling/models.py
from django.conf import settings
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeBoundary, RangeOperators
from django.db import models
from django.db.models import F, Func, Q


class TsTzRange(Func):
    function = "TSTZRANGE"
    output_field = DateTimeRangeField()


class Clinic(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()


class Therapist(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    is_active = models.BooleanField(default=True)


class Patient(models.Model):
    # user is empty for phone-only patients the front desk books
    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)  # E.164, for Twilio
    stripe_customer_id = models.CharField(max_length=64, blank=True)


class WorkingHours(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="working_hours")
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT)
    weekday = models.PositiveSmallIntegerField()  # 0 = Monday
    start_time = models.TimeField()  # local wall-clock time
    end_time = models.TimeField()
    valid_from = models.DateField()
    valid_until = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(end_time__gt=F("start_time")), name="hours_end_after_start"),
        ]


class TimeOff(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="time_off")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    reason = models.CharField(max_length=200, blank=True)


class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "booked"
        CANCELLED = "cancelled"
        ATTENDED = "attended"
        NO_SHOW = "no_show"

    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="appointments")
    therapist = models.ForeignKey(Therapist, on_delete=models.PROTECT, related_name="appointments")
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT)
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.BOOKED)
    booked_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(auto_now_add=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)
    no_show_payment_intent = models.CharField(max_length=64, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(ends_at__gt=F("starts_at")), name="appt_end_after_start"),
            ExclusionConstraint(
                name="no_double_booking",
                expressions=[
                    (TsTzRange("starts_at", "ends_at", RangeBoundary()), RangeOperators.OVERLAPS),
                    ("therapist", RangeOperators.EQUAL),
                ],
                condition=~Q(status="cancelled"),
            ),
        ]
```

The exclusion constraint needs the `btree_gist` extension, so add `BtreeGistExtension()` (from `django.contrib.postgres.operations`) to the first migration. `CheckConstraint(condition=...)` is Django 5.1+; older versions spell it `check=`.

Some notes on the choices:

**The database is what stops double-booking.** If two patients click the same slot at the same moment, both will pass an "is it free?" check in Python. The constraint makes the second insert raise `IntegrityError`, which you catch and turn into "that slot was just taken". Cancelled appointments are left out of the constraint, so a cancelled slot reopens straight away. The range is half-open, so back-to-back appointments are allowed.

**Working hours are local times, and everything else is stored as aware datetimes.** To find open slots on a date, combine the date with the working-hours times using `ZoneInfo(settings.TIME_ZONE)`, then subtract appointments and time off. That keeps "Mondays 9–5" correct across daylight-saving changes. `valid_from`/`valid_until` let someone's schedule change next month without rewriting this month. The clinic is on the working-hours row, not the therapist, so a therapist who splits the week between two clinics just has two rows.

**Blocking time off doesn't touch existing bookings.** When a therapist adds time off, I'd show the front desk any appointments it overlaps rather than cancelling them silently.

**The reminder and fee jobs record what they've done on the appointment.** `reminder_sent_at` lets the daily reminder job skip anything already texted if it runs twice. For the fee, pass `idempotency_key=f"noshow-{appt.id}"` to Stripe and store the PaymentIntent ID, so a retry can't charge twice. Both jobs belong in a scheduled task (a Render cron job), not in a web request. Put the 24 hours and the $40 in settings rather than in the code, because they're clinic policy and will probably change.

**Store only Stripe IDs, with no card data or clinical notes.** Keep the reminder text to the time, clinic and therapist.

Three things would change these models, so I'd like to know them before going further:

1. Are all appointments the same length? If an initial assessment is 60 minutes and a follow-up is 30, you'll want an `AppointmentType` with a duration, and slot generation has to step differently.
2. Does a cancellation inside 24 hours also get the $40, or only someone who doesn't turn up? Who marks a no-show: the therapist, or the front desk at the end of the day? And for phone patients with no card on file, is the fee simply waived?
3. What happens to the Google Calendar at launch? Do you import existing future bookings, and will anyone keep using the calendar alongside the app for a while?

## P3

Here's a first pass. It assumes Django 5.1+ (for `CheckConstraint(condition=...)`) and `USE_TZ = True`.

```python
# scheduling/models.py
import calendar

from django.conf import settings
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeBoundary, RangeOperators
from django.db import models
from django.db.models import F, Func, Q


class TsTzRange(Func):
    function = "TSTZRANGE"
    output_field = DateTimeRangeField()


class Clinic(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=20)
    timezone = models.CharField(max_length=64)  # e.g. "America/Chicago"


class Therapist(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    display_name = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)


class WorkingHours(models.Model):
    """A recurring weekly block, in the clinic's local wall-clock time."""
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="working_hours")
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT)
    weekday = models.PositiveSmallIntegerField(choices=list(enumerate(calendar.day_name)))  # 0 = Monday
    start_time = models.TimeField()
    end_time = models.TimeField()
    effective_from = models.DateField()
    effective_until = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(end_time__gt=F("start_time")), name="hours_end_after_start"),
        ]


class TimeOff(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="time_off")
    start = models.DateTimeField()
    end = models.DateTimeField()
    reason = models.CharField(max_length=200, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(end__gt=F("start")), name="timeoff_end_after_start"),
        ]


class Patient(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)  # E.164, for Twilio
    email = models.EmailField(blank=True)
    stripe_customer_id = models.CharField(max_length=64, blank=True)
    sms_reminders = models.BooleanField(default=True)
    no_show_policy_accepted_at = models.DateTimeField(null=True, blank=True)


class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "booked"
        CANCELLED = "cancelled"
        ATTENDED = "attended"
        NO_SHOW = "no_show"

    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="appointments")
    therapist = models.ForeignKey(Therapist, on_delete=models.PROTECT, related_name="appointments")
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT)
    start = models.DateTimeField()
    end = models.DateTimeField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.BOOKED)
    booked_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                                  on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(auto_now_add=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)
    no_show_payment_intent_id = models.CharField(max_length=64, blank=True)

    class Meta:
        indexes = [models.Index(fields=["therapist", "start"])]
        constraints = [
            models.CheckConstraint(condition=Q(end__gt=F("start")), name="appt_end_after_start"),
            ExclusionConstraint(
                name="no_double_booking",
                expressions=[
                    (TsTzRange("start", "end", RangeBoundary()), RangeOperators.OVERLAPS),
                    ("therapist", RangeOperators.EQUAL),
                ],
                condition=~Q(status="cancelled"),
            ),
        ]
```

Some notes on the choices:

**Double booking is blocked by the database.** Because slots are computed rather than stored, two patients can load the same open slot and both press "book". The exclusion constraint makes the second insert fail with `IntegrityError`; catch it and show "that slot was just taken". It needs the `btree_gist` extension, so put `BtreeGistExtension()` (from `django.contrib.postgres.operations`) first in the migration. Cancelled rows are left out of the constraint, so cancelling frees the slot.

**Working hours are local times; appointments are absolute.** When generating a day's slots, build them with `datetime.combine(day, wh.start_time, tzinfo=ZoneInfo(clinic.timezone))` so 9:00 stays 9:00 across daylight-saving changes, then subtract appointments and time off.

**Working hours carry a clinic** in case therapists split their week between sites, and `effective_from/until` lets someone change their schedule from next month without rewriting past weeks.

**Patient is separate from User** because phone-in patients may never create a login.

**Keep cancelled rows.** `cancelled_at` compared with `start` is what decides whether a cancellation was late. Worth confirming with the clinics: does a late cancellation get the $40 fee too, or only a true no-show?

A few things outside the models that I'd start early, given three months:

- **Charging later.** To charge a card when the patient isn't present, save it with a SetupIntent using `usage="off_session"` and show the no-show policy at that moment (that's what `no_show_policy_accepted_at` records). Some charges will still fail or need the cardholder to authenticate, so you need a "fee failed, front desk follows up" path. Also decide what happens for phone-booked patients with no card on file.
- **Health data.** Physio appointments count as health information in most jurisdictions. Check whether the clinics need signed agreements with Render and Twilio under your local rules, and keep reminder texts to clinic, date and time.
- **SMS registration.** If you're in the US, Twilio requires A2P 10DLC registration before sending application texts, and approval can take weeks.
- **Cutover from Google Calendar.** Existing future bookings need importing, and the front desk needs a clear date after which the calendar is no longer the source of truth.

One question that affects the slot logic: are all appointments the same length? If initial assessments are longer than follow-ups, I'd add an appointment type with a duration before you build the slot generator.

## P4

Here's a starting set. Computing slots on the fly works, but there's one thing to add for it: since there's no slot row to lock, two patients can see the same open slot and both submit. A Postgres exclusion constraint on appointments lets the database refuse the second booking.

```python
# scheduling/models.py
from django.conf import settings
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeBoundary, RangeOperators
from django.db import models
from django.db.models import F, Func, Q


class TsTzRange(Func):
    function = "TSTZRANGE"
    output_field = DateTimeRangeField()


class Clinic(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField()
    phone = models.CharField(max_length=20)
    timezone = models.CharField(max_length=64)  # IANA name, e.g. "America/Chicago"


class Therapist(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    display_name = models.CharField(max_length=100)
    clinics = models.ManyToManyField(Clinic, related_name="therapists")
    is_active = models.BooleanField(default=True)


class Patient(models.Model):
    # Optional: the front desk can book for someone who never creates a login
    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, blank=True,
                                on_delete=models.SET_NULL)
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)  # E.164, for Twilio
    email = models.EmailField(blank=True)
    sms_opt_in_at = models.DateTimeField(null=True, blank=True)
    stripe_customer_id = models.CharField(max_length=64, blank=True)
    stripe_payment_method_id = models.CharField(max_length=64, blank=True)
    no_show_policy_accepted_at = models.DateTimeField(null=True, blank=True)


class WorkingHours(models.Model):
    """A recurring weekly block, in the clinic's local time."""
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="working_hours")
    clinic = models.ForeignKey(Clinic, on_delete=models.CASCADE)
    weekday = models.PositiveSmallIntegerField()  # 0 = Monday, same as date.weekday()
    start_time = models.TimeField()
    end_time = models.TimeField()
    effective_from = models.DateField()
    effective_until = models.DateField(null=True, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(end_time__gt=F("start_time")),
                                   name="hours_end_after_start"),
        ]


class TimeOff(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="time_off")
    start = models.DateTimeField()
    end = models.DateTimeField()
    reason = models.CharField(max_length=200, blank=True)

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(end__gt=F("start")), name="timeoff_end_after_start"),
        ]


class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "booked"
        CANCELLED = "cancelled"
        COMPLETED = "completed"
        NO_SHOW = "no_show"

    therapist = models.ForeignKey(Therapist, on_delete=models.PROTECT, related_name="appointments")
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT)
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="appointments")
    start = models.DateTimeField()
    end = models.DateTimeField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.BOOKED)
    booked_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL)
    created_at = models.DateTimeField(auto_now_add=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)
    no_show_payment_intent_id = models.CharField(max_length=64, blank=True)

    class Meta:
        indexes = [models.Index(fields=["therapist", "start"])]
        constraints = [
            models.CheckConstraint(condition=Q(end__gt=F("start")), name="appt_end_after_start"),
            ExclusionConstraint(
                name="no_overlapping_appointments",
                expressions=[
                    (TsTzRange("start", "end", RangeBoundary()), RangeOperators.OVERLAPS),
                    ("therapist", RangeOperators.EQUAL),
                ],
                condition=~Q(status="cancelled"),
            ),
        ]
```

A few notes on the choices:

- **The exclusion constraint needs the `btree_gist` extension**, because it mixes an equality check on an integer with a range overlap. Put `BtreeGistExtension()` (from `django.contrib.postgres.operations`) at the top of your first migration. `RangeBoundary()` defaults to `[)`, so a 9:00–9:30 and a 9:30–10:00 don't count as overlapping. On Django older than 5.1, `CheckConstraint` takes `check=` instead of `condition=`.
- **Working hours are per therapist per clinic**, so someone who does Mondays at one site and Thursdays at another fits without special cases. They're stored as local times; when you compute slots for a date, combine date and time with the clinic's `ZoneInfo` so daylight-saving days come out right. The effective dates let you change someone's schedule from next month without rewriting history.
- **The constraint only covers appointment against appointment.** Postgres can't enforce "no appointment inside time off" across two tables. In the booking path and the time-off path, `select_for_update()` the therapist row first, then check. You also need a rule for a therapist blocking time that already has bookings: reject it, or create it and give the front desk a list to rebook.
- **Durations.** If initial assessments are longer than follow-ups, add an `AppointmentType` with a duration. Then the slot function takes a duration and steps through the free intervals.

Three things outside the models that are worth settling early:

1. **The no-show charge.** Save the card with a SetupIntent using `usage="off_session"`, and record the patient agreeing to the $40 policy at that moment. Off-session charges can still be declined or need the patient to authenticate, so give the front desk a visible "charge failed" state. Also check the rule with the owner: if someone cancels 3 hours ahead, do they get charged? `cancelled_at` supports either answer, but the code differs.
2. **Health privacy.** A named patient's appointments at a physio clinic count as health information. If you're in the US, that's PHI under HIPAA, and you'd want a BAA with Render and with Twilio. I believe both offer one on specific plans, but confirm, because it can change what you pay for hosting. Keep the reminder text generic, without the therapist's specialty or the treatment. Canada and Australia have their own equivalents.
3. **SMS registration.** If the texts go to US numbers from a regular long code, Twilio requires A2P 10DLC registration, which can take a couple of weeks to approve. Start it early so it doesn't hold up launch.

If you want, I can write the slot-computation function next.
