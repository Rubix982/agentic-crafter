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
