**What this is:** the booking core for a small group of therapy clinics. Patients or front-desk staff pick a therapist and a free time. A card is kept on file with Stripe, and Twilio texts a reminder the day before. These models need to let you work out free times on the fly, and they need to make it impossible for two patients to book the same therapist at the same time.

**Build or buy, before you start:** Jane App and Cliniko sell exactly this to therapy clinics. That covers booking against working hours and leave, SMS reminders and cards on file with no-show fees, plus clinical notes and invoicing. They cost very roughly US$50–200 a month per clinic, depending on how many practitioners there are. If you build it, you'll be maintaining a system holding health data and payment details on your own, part-time, so it's worth building only if the clinics need something those products can't do. The rest of this assumes you've decided to build.

## Decisions built into the models

- **The database stops double-booking, not the slot list.** Two patients can both see 10:00 as free and both submit. Postgres's default isolation will let both inserts through, because each check sees no clash. A Postgres exclusion constraint on `(therapist, time range)` rejects the second insert. You don't need serializable transactions or a row per slot, so working slots out on the fly stays safe.
- **Times are stored in the clinic's local time.** Each `Clinic` stores its time-zone name (e.g. `Europe/London`). Working hours are local times, so 9:00 stays 9:00 when the clocks change. Each appointment stores the local date and time the patient agreed to; the UTC `start_at`/`end_at` are worked out from that. Governments sometimes change daylight-saving rules with only weeks of notice. If you stored UTC alone, a booking made before such a change would move by an hour.
- **A `Practice` sits above `Clinic`.** If all the clinics are one business, you'll have a single `Practice` row and lose nothing. If they're separate businesses, `Practice` is what keeps their data apart. Either way, a therapist working at two locations has one calendar, so they can't be double-booked across locations.
- **Rows are cancelled, not deleted.** Foreign keys use `PROTECT`, and a cancellation records when it happened and who did it. You'll need that when a patient disputes a late-cancellation fee.
- **Tables keep integer primary keys.** A separate random `public_id` goes in the links you send by text.

```python
# scheduling/models.py   (Django 5.1+; on 4.2 use check= instead of condition=)
import uuid
from datetime import datetime, timedelta, timezone as dt_timezone
from zoneinfo import ZoneInfo, available_timezones

from django.conf import settings
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeBoundary, RangeOperators
from django.core.exceptions import ValidationError
from django.db import models
from django.db.models import F, Func, Q


class TsTzRange(Func):
    function = "TSTZRANGE"
    output_field = DateTimeRangeField()


class Practice(models.Model):
    """The business that owns clinics, staff and patients."""
    name = models.CharField(max_length=200)


class Clinic(models.Model):
    practice = models.ForeignKey(Practice, on_delete=models.PROTECT, related_name="clinics")
    name = models.CharField(max_length=200)
    timezone = models.CharField(max_length=64, help_text='IANA name, e.g. "Europe/London"')
    address = models.TextField(blank=True)

    def clean(self):
        if self.timezone not in available_timezones():
            raise ValidationError({"timezone": "Unknown time zone."})

    @property
    def tz(self):
        return ZoneInfo(self.timezone)


class Therapist(models.Model):
    practice = models.ForeignKey(Practice, on_delete=models.PROTECT, related_name="therapists")
    user = models.OneToOneField(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL)
    display_name = models.CharField(max_length=200)
    bookable_online = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)  # deactivate, never delete


class WorkingHours(models.Model):
    """One block of a therapist's usual week, in the clinic's local time.
    A split day (9-12, 13-17) is two rows. New rota: end-date the old rows, add new ones."""
    class Weekday(models.IntegerChoices):  # same numbering as date.weekday()
        MON = 0, "Monday"; TUE = 1, "Tuesday"; WED = 2, "Wednesday"; THU = 3, "Thursday"
        FRI = 4, "Friday"; SAT = 5, "Saturday"; SUN = 6, "Sunday"

    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="working_hours")
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT, related_name="working_hours")
    weekday = models.PositiveSmallIntegerField(choices=Weekday.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()
    valid_from = models.DateField()
    valid_until = models.DateField(null=True, blank=True)  # inclusive; empty = until further notice

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(start_time__lt=F("end_time")), name="hours_start_before_end"),
            models.CheckConstraint(condition=Q(valid_until__isnull=True) | Q(valid_until__gte=F("valid_from")),
                                   name="hours_valid_period"),
        ]
        indexes = [models.Index(fields=["therapist", "weekday"])]

    def applies_on(self, day):
        return (day.weekday() == self.weekday and self.valid_from <= day
                and (self.valid_until is None or day <= self.valid_until))


class TimeOff(models.Model):
    """A therapist's leave, or (therapist empty) a whole clinic closed, e.g. a bank holiday.
    Entered in clinic time and stored as instants."""
    therapist = models.ForeignKey(Therapist, null=True, blank=True, on_delete=models.CASCADE, related_name="time_off")
    clinic = models.ForeignKey(Clinic, null=True, blank=True, on_delete=models.CASCADE, related_name="closures")
    start_at = models.DateTimeField()
    end_at = models.DateTimeField()
    note = models.CharField(max_length=200, blank=True)  # staff only
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name="+")

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(start_at__lt=F("end_at")), name="timeoff_start_before_end"),
            models.CheckConstraint(
                condition=Q(therapist__isnull=False, clinic__isnull=True) | Q(therapist__isnull=True, clinic__isnull=False),
                name="timeoff_therapist_xor_clinic"),
        ]
        indexes = [models.Index(fields=["therapist", "start_at"]), models.Index(fields=["clinic", "start_at"])]


class Patient(models.Model):
    practice = models.ForeignKey(Practice, on_delete=models.PROTECT, related_name="patients")
    full_name = models.CharField(max_length=300)
    preferred_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    mobile = models.CharField(max_length=16, blank=True, help_text="E.164, e.g. +447700900123")
    sms_consent_at = models.DateTimeField(null=True, blank=True)
    sms_consent_wording = models.CharField(max_length=50, blank=True)  # version of the checkbox text shown
    sms_opted_out_at = models.DateTimeField(null=True, blank=True)
    stripe_customer_id = models.CharField(max_length=255, blank=True)  # the card stays at Stripe
    created_at = models.DateTimeField(auto_now_add=True)


class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "booked"; CANCELLED = "cancelled"; COMPLETED = "completed"; NO_SHOW = "no_show"

    public_id = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)  # for links in texts/emails
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT, related_name="appointments")
    therapist = models.ForeignKey(Therapist, on_delete=models.PROTECT, related_name="appointments")
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="appointments")

    # What was agreed, in the clinic's local time. This is the source of truth.
    local_date = models.DateField()
    local_start_time = models.TimeField()
    duration_minutes = models.PositiveSmallIntegerField()

    # Derived from the above + clinic.timezone. Used for queries, the constraint and reminders.
    start_at = models.DateTimeField(editable=False)
    end_at = models.DateTimeField(editable=False)

    status = models.CharField(max_length=16, choices=Status.choices, default=Status.BOOKED)
    booked_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                                  on_delete=models.SET_NULL, related_name="+")
    created_at = models.DateTimeField(auto_now_add=True)
    cancelled_at = models.DateTimeField(null=True, blank=True)
    cancelled_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True,
                                     on_delete=models.SET_NULL, related_name="+")
    reminder_sent_at = models.DateTimeField(null=True, blank=True)
    fee_payment_intent_id = models.CharField(max_length=255, blank=True)

    class Meta:
        constraints = [
            ExclusionConstraint(
                name="no_double_booking",
                expressions=[
                    (TsTzRange("start_at", "end_at", RangeBoundary()), RangeOperators.OVERLAPS),
                    ("therapist", RangeOperators.EQUAL),
                ],
                condition=~Q(status="cancelled"),
            ),
            models.CheckConstraint(condition=Q(duration_minutes__gt=0), name="appt_positive_duration"),
        ]
        indexes = [
            models.Index(fields=["therapist", "start_at"]),
            models.Index(fields=["clinic", "start_at"]),
            models.Index(fields=["start_at"], name="appt_reminder_due",
                         condition=Q(status="booked", reminder_sent_at__isnull=True)),
        ]

    def set_instants(self):
        local = datetime.combine(self.local_date, self.local_start_time, tzinfo=self.clinic.tz)
        # Convert to UTC before adding: Python adds timedeltas to zoned datetimes in local clock time.
        self.start_at = local.astimezone(dt_timezone.utc)
        self.end_at = self.start_at + timedelta(minutes=self.duration_minutes)

    def save(self, *args, **kwargs):
        self.set_instants()
        super().save(*args, **kwargs)
```

Add `"django.contrib.postgres"` to `INSTALLED_APPS`. Put `BtreeGistExtension()` (from `django.contrib.postgres.operations`) as the first operation in the migration that creates `Appointment`. `btree_gist` is a trusted extension, so Render's database owner can create it.

## Working out free slots and booking

```python
# scheduling/availability.py
from datetime import datetime, time, timedelta, timezone as dt_timezone
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.utils import timezone
from .models import Appointment, TimeOff

STEP = timedelta(minutes=15)
MIN_NOTICE = timedelta(hours=2)

class SlotTaken(Exception):
    pass

def open_slots(therapist, clinic, first_day, last_day, duration, now=None):
    """UTC start times when the therapist is free for `duration` at `clinic`, first_day..last_day."""
    tz = clinic.tz
    win_start = datetime.combine(first_day, time.min, tzinfo=tz)
    win_end = datetime.combine(last_day + timedelta(days=1), time.min, tzinfo=tz)
    hours = list(therapist.working_hours.filter(clinic=clinic, valid_from__lte=last_day)
                 .filter(Q(valid_until__isnull=True) | Q(valid_until__gte=first_day)))
    busy = list(Appointment.objects.filter(therapist=therapist, start_at__lt=win_end, end_at__gt=win_start)
                .exclude(status=Appointment.Status.CANCELLED).values_list("start_at", "end_at"))
    busy += TimeOff.objects.filter(Q(therapist=therapist) | Q(clinic=clinic),
                                   start_at__lt=win_end, end_at__gt=win_start).values_list("start_at", "end_at")
    earliest = (now or timezone.now()) + MIN_NOTICE
    slots, day = [], first_day
    while day <= last_day:
        for h in hours:
            if not h.applies_on(day):
                continue
            t = datetime.combine(day, h.start_time, tzinfo=tz).astimezone(dt_timezone.utc)
            block_end = datetime.combine(day, h.end_time, tzinfo=tz).astimezone(dt_timezone.utc)
            while t + duration <= block_end:
                if t >= earliest and not any(s < t + duration and t < e for s, e in busy):
                    slots.append(t)
                t += STEP
        day += timedelta(days=1)
    return sorted(slots)

def book(*, clinic, therapist, patient, local_date, local_start_time, duration_minutes,
         booked_by=None, staff_override=False):
    if not (clinic.practice_id == therapist.practice_id == patient.practice_id):
        raise ValueError("cross-practice booking")
    appt = Appointment(clinic=clinic, therapist=therapist, patient=patient, local_date=local_date,
                       local_start_time=local_start_time, duration_minutes=duration_minutes, booked_by=booked_by)
    appt.set_instants()
    if not staff_override and appt.start_at not in open_slots(
            therapist, clinic, local_date, local_date, timedelta(minutes=duration_minutes)):
        raise SlotTaken
    try:
        with transaction.atomic():
            appt.save()
    except IntegrityError as e:
        if "no_double_booking" in str(e):
            raise SlotTaken from e
        raise
    return appt
```

The check in `book()` enforces working hours and time off and gives a friendly error. The constraint is the actual guarantee. One race remains: staff adding time off at the same moment a patient books into it. You don't need to prevent that, just sort it out afterwards (next section).

## Around the models

- **Changing hours or adding time off.** When staff save time off or end-date working hours, list the booked appointments that now fall outside the hours or inside the leave, so someone can contact those patients. Don't cancel them automatically, and don't let the slot list quietly hide them.
- **Timezone rule updates.** Run a small command on each deploy (Render's pre-deploy command) or nightly. It calls `set_instants()` on future booked appointments and logs any whose `start_at` changed. The timezone rules come with the server image, so you won't always know when they've been updated.
- **Reminders.** Run a Render Cron Job every 15 minutes: `send_due_reminders(now)` picks booked appointments starting within 24 hours with `reminder_sent_at` empty.
  - Claim each one first with `Appointment.objects.filter(pk=..., reminder_sent_at__isnull=True).update(reminder_sent_at=now)`, and send only when that returns 1. Scheduled runs can fire twice or not at all; with the claim, a double run doesn't double-text and a missed run is caught up by the next one.
  - If the Twilio call fails, clear the claim. A rare duplicate text costs less than a no-show.
  - Clear `reminder_sent_at` when an appointment is rescheduled.
  - Ping a heartbeat monitor at the end of each run, so you hear about it when the job stops running.
  - Taking `now` as a parameter lets tests run the job at any time.
  - A reminder sent 24 hours ahead lands at the same clock time as the appointment, which is inside opening hours, so you don't need quiet-hours logic.
- **Texts.** Put only the clinic, date, time, a cancel link built from `public_id`, and "Reply STOP to opt out" in the message. Nothing clinical. The cancel-link page should show just the time, clinic and therapist, because the link itself is the only check. Record consent per patient, and when Twilio rejects a send because the number replied STOP (error 21610), copy that into `sms_opted_out_at`. In Twilio's geographic permissions, allow only your own country, so a bot making fake bookings can't run up texts to premium-rate numbers abroad.
- **Stripe.** Collect cards with Checkout in setup mode, or the Payment Element with a SetupIntent (`usage="off_session"`). Card numbers then never reach Django, which keeps you on the shortest yearly PCI questionnaire (SAQ A). Charge fees with an off-session PaymentIntent and the idempotency key `fee-{public_id}`, so a retry or double click can't charge twice. Keep treatment details out of Stripe descriptions and metadata.
- **If the practices are separate businesses**, logging in and having a staff role doesn't stop one practice's staff reaching another's records. Every staff query should go through one helper scoped to `request.user`'s practice. Add a test showing that practice A's staff get a 404 for practice B's appointment.

## Questions for you

- Are the clinics one business with several locations, or separate businesses sharing your app? That decides whether the practice scoping above is a security boundary.
- Which country are they in? That decides HIPAA or GDPR, and SMS rules:
  - **US:** register for A2P 10DLC now, because unregistered texts are blocked and vetting takes time. You'll need a BAA with Render and Twilio, and both offer one only on certain plans.
  - **UK/EU:** you'll need processor contracts with your vendors.
- Do therapists share treatment rooms? If so, rooms need the same no-overlap constraint.
- What are the booking rules: slot step, minimum notice, buffer between patients, how far ahead patients can book, and appointment lengths?

Sources: Kleppmann, *Designing Data-Intensive Applications* pp. 247–249; Skeet, "Storing UTC is not a silver bullet"; W3C, "Working with Time and Timezones"; Evans, *Domain-Driven Design* p. 133; Kubernetes CronJob docs; Stripe PCI guide and "Idempotent requests"; AWS, *SaaS Tenant Isolation Strategies* p. 2; Twilio on SMS pumping; 47 CFR 64.1200.