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
