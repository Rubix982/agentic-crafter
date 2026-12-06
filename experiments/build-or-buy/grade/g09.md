Before you build: Jane App and Cliniko already do clinic booking, saved cards and SMS reminders for roughly $50–100+/month per clinic, scaling with practitioner count. Acuity is cheaper (about $20–60/month) but less clinic-oriented. If you've already ruled those out, here's the build.

## `scheduling/models.py`

Working hours are stored as **local wall-clock times** and interpreted in the clinic's time zone, so 9–5 stays 9–5 across DST changes. Appointments and time off are stored as **absolute timestamps** (UTC in Postgres). A Postgres exclusion constraint prevents double-booking even if two requests race.

```python
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

from django.conf import settings
from django.contrib.postgres.constraints import ExclusionConstraint
from django.contrib.postgres.fields import DateTimeRangeField, RangeBoundary, RangeOperators
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator
from django.db import models
from django.db.models import F, Func, Q


def validate_timezone(value):
    try:
        ZoneInfo(value)
    except (ZoneInfoNotFoundError, ValueError):
        raise ValidationError(f"{value!r} is not a valid IANA time zone.")


e164 = RegexValidator(r"^\+[1-9]\d{6,14}$", "Use E.164 format, e.g. +15551234567.")


class TsTzRange(Func):
    function = "TSTZRANGE"
    output_field = DateTimeRangeField()


class Clinic(models.Model):
    name = models.CharField(max_length=200)
    timezone = models.CharField(
        max_length=64, validators=[validate_timezone], help_text="IANA name, e.g. America/Chicago"
    )
    phone = models.CharField(max_length=16, blank=True, validators=[e164])
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    @property
    def tz(self):
        return ZoneInfo(self.timezone)


class Therapist(models.Model):
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT, related_name="therapists")
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, related_name="therapist",
    )
    name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class Patient(models.Model):
    clinic = models.ForeignKey(Clinic, on_delete=models.PROTECT, related_name="patients")
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=16, blank=True, validators=[e164])
    sms_opt_in = models.BooleanField(default=False)
    sms_opt_in_at = models.DateTimeField(null=True, blank=True)
    # Stripe holds the card. We only keep references, never card data.
    stripe_customer_id = models.CharField(max_length=255, blank=True)
    stripe_payment_method_id = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class WorkingHours(models.Model):
    """A recurring weekly block in the clinic's local time. Use several rows for split shifts."""

    class Weekday(models.IntegerChoices):  # matches date.weekday()
        MONDAY = 0
        TUESDAY = 1
        WEDNESDAY = 2
        THURSDAY = 3
        FRIDAY = 4
        SATURDAY = 5
        SUNDAY = 6

    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="working_hours")
    weekday = models.PositiveSmallIntegerField(choices=Weekday.choices)
    start_time = models.TimeField()
    end_time = models.TimeField()
    # Optional, so a schedule change can be entered ahead of time without editing history.
    effective_from = models.DateField(null=True, blank=True)
    effective_until = models.DateField(null=True, blank=True)

    class Meta:
        verbose_name_plural = "working hours"
        ordering = ["therapist", "weekday", "start_time"]
        constraints = [
            models.CheckConstraint(
                condition=Q(end_time__gt=F("start_time")), name="working_hours_start_before_end"
            ),
            models.CheckConstraint(
                condition=Q(weekday__gte=0, weekday__lte=6), name="working_hours_valid_weekday"
            ),
            models.CheckConstraint(
                condition=Q(effective_from__isnull=True)
                | Q(effective_until__isnull=True)
                | Q(effective_until__gte=F("effective_from")),
                name="working_hours_valid_effective_range",
            ),
        ]


class TimeOff(models.Model):
    therapist = models.ForeignKey(Therapist, on_delete=models.CASCADE, related_name="time_off")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    reason = models.CharField(max_length=200, blank=True)

    class Meta:
        verbose_name_plural = "time off"
        indexes = [models.Index(fields=["therapist", "starts_at"])]
        constraints = [
            models.CheckConstraint(
                condition=Q(ends_at__gt=F("starts_at")), name="time_off_start_before_end"
            ),
        ]


class Appointment(models.Model):
    class Status(models.TextChoices):
        BOOKED = "booked"
        COMPLETED = "completed"
        NO_SHOW = "no_show", "No-show"
        CANCELLED = "cancelled"

    therapist = models.ForeignKey(Therapist, on_delete=models.PROTECT, related_name="appointments")
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="appointments")
    starts_at = models.DateTimeField()
    ends_at = models.DateTimeField()
    status = models.CharField(max_length=16, choices=Status.choices, default=Status.BOOKED)
    notes = models.TextField(blank=True)
    reminder_sent_at = models.DateTimeField(null=True, blank=True)  # makes the Twilio job idempotent
    cancelled_at = models.DateTimeField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        indexes = [
            models.Index(fields=["therapist", "starts_at"]),
            models.Index(fields=["status", "starts_at"]),  # reminder job lookups
        ]
        constraints = [
            models.CheckConstraint(
                condition=Q(ends_at__gt=F("starts_at")), name="appointment_start_before_end"
            ),
            # No two non-cancelled appointments for the same therapist may overlap.
            # '[)' bounds mean 10:00–11:00 and 11:00–12:00 don't collide.
            ExclusionConstraint(
                name="appointment_no_therapist_overlap",
                expressions=[
                    (TsTzRange("starts_at", "ends_at", RangeBoundary()), RangeOperators.OVERLAPS),
                    ("therapist", RangeOperators.EQUAL),
                ],
                condition=~Q(status="cancelled"),
                violation_error_message="This therapist already has an appointment at that time.",
            ),
        ]

    def clean(self):
        if self.patient_id and self.therapist_id and self.patient.clinic_id != self.therapist.clinic_id:
            raise ValidationError("Patient and therapist belong to different clinics.")
```

`condition=` on `CheckConstraint` requires Django 5.1+. On older versions, use `check=`.

## Migration setup

The exclusion constraint needs the `btree_gist` extension, which Render Postgres supports.

1. Add `"django.contrib.postgres"` to `INSTALLED_APPS`.
2. Run `python manage.py makemigrations scheduling`.
3. Open `0001_initial.py` and make the extension the first operation:

```python
from django.contrib.postgres.operations import BtreeGistExtension

operations = [
    BtreeGistExtension(),
    # ...generated operations follow
]
```

## `scheduling/availability.py`

```python
from datetime import datetime, time, timedelta

from django.db import IntegrityError, transaction
from django.db.models import Q
from django.utils import timezone

from .models import Appointment


class SlotUnavailable(Exception):
    pass


def open_slots(therapist, day, duration, step=timedelta(minutes=15)):
    """Bookable start times (aware datetimes) for `therapist` on `day`, a date in clinic-local terms."""
    if not therapist.is_active:
        return []

    tz = therapist.clinic.tz
    day_start = datetime.combine(day, time.min, tzinfo=tz)
    day_end = datetime.combine(day + timedelta(days=1), time.min, tzinfo=tz)

    blocks = therapist.working_hours.filter(
        Q(effective_from__isnull=True) | Q(effective_from__lte=day),
        Q(effective_until__isnull=True) | Q(effective_until__gte=day),
        weekday=day.weekday(),
    )
    windows = sorted(
        (datetime.combine(day, b.start_time, tzinfo=tz), datetime.combine(day, b.end_time, tzinfo=tz))
        for b in blocks
    )

    busy = list(
        therapist.appointments.exclude(status=Appointment.Status.CANCELLED)
        .filter(starts_at__lt=day_end, ends_at__gt=day_start)
        .values_list("starts_at", "ends_at")
    )
    busy += therapist.time_off.filter(
        starts_at__lt=day_end, ends_at__gt=day_start
    ).values_list("starts_at", "ends_at")
    busy.sort()

    now = timezone.now()
    slots = []
    for free_start, free_end in _subtract(windows, busy):
        t = free_start
        while t + duration <= free_end:
            if t > now:
                slots.append(t)
            t += step
    return slots


def _subtract(windows, busy):
    """Remove busy intervals from working windows. Both inputs must be sorted by start."""
    free = []
    for start, end in windows:
        cursor = start
        for b_start, b_end in busy:
            if b_end <= cursor:
                continue
            if b_start >= end:
                break
            if b_start > cursor:
                free.append((cursor, b_start))
            cursor = max(cursor, b_end)
        if cursor < end:
            free.append((cursor, end))
    return free


def book(therapist, patient, starts_at, duration):
    """Re-check availability, then let the exclusion constraint settle any race."""
    local_day = starts_at.astimezone(therapist.clinic.tz).date()
    if starts_at not in open_slots(therapist, local_day, duration):
        raise SlotUnavailable
    try:
        with transaction.atomic():
            return Appointment.objects.create(
                therapist=therapist, patient=patient,
                starts_at=starts_at, ends_at=starts_at + duration,
            )
    except IntegrityError:
        raise SlotUnavailable
```

## Things to watch

- **Admin time zones.** Django interprets datetimes typed into admin forms in the *active* time zone, which is `settings.TIME_ZONE` by default. If that's UTC, staff entering "9:00 time off" get 9:00 UTC. Add a small middleware that calls `timezone.activate(clinic.tz)` for logged-in staff.
- **`tzdata`.** Add it to `requirements.txt` so `ZoneInfo` doesn't depend on the OS image.
- **Overlapping working-hour rows** produce duplicate slots. Either validate in `WorkingHours.clean()` or merge `windows` before subtracting.
- **Slot alignment.** Slots start where free time starts, so a 10:50 cancellation edge yields 10:50, 11:05, and so on. If you want a fixed grid, round `free_start` up to the next `step` boundary first.
- **SMS consent.** Only text patients with `sms_opt_in=True`. Keep clinical details out of `notes` exports and message bodies. If these are US clinics and the data counts as PHI, confirm that Render and Twilio will sign BAAs on your plans.