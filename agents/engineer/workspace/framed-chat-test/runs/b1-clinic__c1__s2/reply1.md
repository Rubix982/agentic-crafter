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
