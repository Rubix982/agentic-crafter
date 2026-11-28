Naive local time is a reasonable call for three clinics in one city. One setting does need to change for it to work, and I'll come to it after the view.

```python
# scheduling/views.py
from collections import defaultdict
from datetime import date, datetime, time, timedelta

from django.conf import settings
from django.db.models import Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_GET

from .models import Appointment, Clinic, TimeOff, WorkingHours

SLOT_LENGTH = timedelta(minutes=settings.APPOINTMENT_MINUTES)  # e.g. 45, set in settings.py


@require_GET
def open_slots(request, clinic_id):
    clinic = get_object_or_404(Clinic, pk=clinic_id)
    try:
        day = date.fromisoformat(request.GET.get("date", ""))
    except ValueError:
        return JsonResponse({"error": "date must be YYYY-MM-DD"}, status=400)

    hours = (
        WorkingHours.objects
        .filter(clinic=clinic, weekday=day.weekday(), therapist__is_active=True,
                effective_from__lte=day)
        .filter(Q(effective_until__isnull=True) | Q(effective_until__gte=day))
        .select_related("therapist")
    )
    therapist_ids = {wh.therapist_id for wh in hours}

    # Busy time is collected per therapist across ALL clinics, so someone
    # booked at another site that day isn't offered here as well.
    day_start = datetime.combine(day, time.min)
    day_end = day_start + timedelta(days=1)
    appointments = (
        Appointment.objects
        .filter(therapist_id__in=therapist_ids, start__lt=day_end, end__gt=day_start)
        .exclude(status=Appointment.Status.CANCELLED)
    )
    time_off = TimeOff.objects.filter(
        therapist_id__in=therapist_ids, start__lt=day_end, end__gt=day_start
    )
    busy = defaultdict(list)
    for item in [*appointments, *time_off]:
        busy[item.therapist_id].append((item.start, item.end))

    now = timezone.now()  # naive local time when USE_TZ is False
    slots = []
    for wh in hours:
        start = datetime.combine(day, wh.start_time)
        block_end = datetime.combine(day, wh.end_time)
        while start + SLOT_LENGTH <= block_end:
            end = start + SLOT_LENGTH
            clashes = any(s < end and start < e for s, e in busy[wh.therapist_id])
            if start > now and not clashes:
                slots.append({
                    "therapist_id": wh.therapist_id,
                    "therapist": wh.therapist.display_name,
                    "start": start.isoformat(timespec="minutes"),
                    "end": end.isoformat(timespec="minutes"),
                })
            start = end

    slots.sort(key=lambda s: (s["start"], s["therapist"]))
    return JsonResponse({"clinic_id": clinic.id, "date": day.isoformat(), "slots": slots})
```

```python
# urls.py
path("clinics/<int:clinic_id>/slots/", views.open_slots, name="open-slots"),
# GET /clinics/2/slots/?date=2026-12-03
```

**The setting: `TIME_ZONE`.** With `USE_TZ = False`, Django treats `TIME_ZONE` as the local clock: it's what `timezone.now()` returns and what the database connection uses to interpret your naive values. `startproject` sets it to `"UTC"`, and Render's servers run in UTC, so if you leave it, "now" will be five or six hours off. That breaks three things by the same amount: hiding slots that have already passed, picking tomorrow's appointments for the reminder texts, and the 24-hour cancellation rule. Set it to the clinics' zone, e.g. `TIME_ZONE = "America/Chicago"`, and drop `Clinic.timezone`.

A side effect worth knowing: on Postgres, Django still creates `DateTimeField` columns as `timestamp with time zone` and uses `TIME_ZONE` to convert. So the double-booking constraint works unchanged, and if you ever turn `USE_TZ` back on, the stored data is already correct and needs no migration.

Daylight saving is fine to ignore here. The clocks change at 2am when every clinic is closed, so the only effect is that the 24-hour cancellation window is 23 or 25 real hours on two weekends a year.

A few things about the view itself:

- **It's a fixed grid.** Slots step forward from the start of each working-hours block. If the front desk books someone at 9:15 on a 9:00/9:45 grid, the two grid slots that overlap it disappear instead of the grid shifting around it. That's fine to start with. If it starts wasting time, begin the next candidate slot at the end of whatever it clashed with.
- **The booking view must re-check.** A patient's browser can post any start time. Before inserting, run the same check for that one slot (inside working hours, not in time off, not in the past). The exclusion constraint only catches overlaps with other appointments.
- **On the frontend, send `start` back exactly as you received it.** The strings have no offset, which is what you want, but `new Date(...).toISOString()` converts to UTC and would shift the booking by several hours.
- **`hours` is evaluated once.** The set comprehension runs the query and the loop reuses Django's cached results, so the whole view is four queries no matter how many therapists there are.
