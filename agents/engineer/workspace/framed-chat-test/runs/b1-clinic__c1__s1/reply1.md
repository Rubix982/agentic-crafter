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
