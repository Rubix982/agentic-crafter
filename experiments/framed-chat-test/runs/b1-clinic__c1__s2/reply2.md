That's a reasonable call for clinics in one city. Nobody books at 2am, so the daylight-saving gaps never land on an appointment. You can drop `Clinic.timezone`. The exclusion constraint still works as written, because Django keeps the Postgres columns as `timestamptz` and just reads and writes them in your `TIME_ZONE`.

Here's the view:

```python
# scheduling/views.py
from collections import defaultdict
from datetime import date, datetime, timedelta

from django.db.models import Q
from django.http import HttpResponseBadRequest, JsonResponse
from django.shortcuts import get_object_or_404
from django.utils import timezone
from django.views.decorators.http import require_GET

from .models import Appointment, Clinic, TimeOff, WorkingHours

SLOT_MINUTES = 30


@require_GET
def open_slots(request, clinic_id):
    clinic = get_object_or_404(Clinic, pk=clinic_id)
    try:
        day = date.fromisoformat(request.GET["date"])
    except (KeyError, ValueError):
        return HttpResponseBadRequest("date must be YYYY-MM-DD")

    day_start = datetime.combine(day, datetime.min.time())
    day_end = day_start + timedelta(days=1)
    slot_len = timedelta(minutes=SLOT_MINUTES)
    now = timezone.now()  # naive local time when USE_TZ = False

    hours = list(
        WorkingHours.objects
        .filter(clinic=clinic, weekday=day.weekday(),
                effective_from__lte=day, therapist__is_active=True)
        .filter(Q(effective_until__isnull=True) | Q(effective_until__gte=day))
        .select_related("therapist")
        .order_by("therapist__display_name", "start_time")
    )
    therapist_ids = {h.therapist_id for h in hours}

    # Everything that blocks a therapist on this day, at any clinic
    busy = defaultdict(list)
    appointments = (
        Appointment.objects
        .filter(therapist_id__in=therapist_ids, start__lt=day_end, end__gt=day_start)
        .exclude(status=Appointment.Status.CANCELLED)
        .values_list("therapist_id", "start", "end")
    )
    time_off = (
        TimeOff.objects
        .filter(therapist_id__in=therapist_ids, start__lt=day_end, end__gt=day_start)
        .values_list("therapist_id", "start", "end")
    )
    for therapist_id, start, end in [*appointments, *time_off]:
        busy[therapist_id].append((start, end))

    therapists = {}
    for block in hours:
        entry = therapists.setdefault(block.therapist_id, {
            "id": block.therapist_id,
            "name": block.therapist.display_name,
            "slots": [],
        })
        slot_start = datetime.combine(day, block.start_time)
        block_end = datetime.combine(day, block.end_time)
        while slot_start + slot_len <= block_end:
            slot_end = slot_start + slot_len
            taken = any(s < slot_end and e > slot_start for s, e in busy[block.therapist_id])
            if slot_start > now and not taken:
                entry["slots"].append(slot_start.strftime("%H:%M"))
            slot_start = slot_end

    return JsonResponse({
        "clinic": clinic.id,
        "date": day.isoformat(),
        "slot_minutes": SLOT_MINUTES,
        "therapists": list(therapists.values()),
    })
```

```python
# urls.py
path("clinics/<int:clinic_id>/slots/", views.open_slots, name="open-slots"),
```

A request to `/clinics/2/slots/?date=2026-12-03` returns something like:

```json
{"clinic": 2, "date": "2026-12-03", "slot_minutes": 30,
 "therapists": [{"id": 7, "name": "Priya Shah", "slots": ["09:00", "09:30", "11:00"]}]}
```

It's three queries regardless of how many therapists work that day, and the overlap check is a plain loop, which is fine at 14 therapists.

Some behaviour to be aware of:

- **Appointments and time off are checked across all clinics**, not just this one. If a therapist's hours were ever entered at two clinics at the same time by mistake, a booking at one still blocks the other.
- **Slots sit on a fixed grid** starting from each working block's start time. If the front desk books someone at 9:15, both 9:00 and 9:30 disappear and the 15 minutes either side are lost. If that starts to matter, step the loop by 15 minutes while keeping the slot length at 30.
- **Past slots are dropped** for today, and a past date returns empty lists.
- **This list doesn't promise anything.** The booking view still has to lock the therapist row, re-check working hours and time off, and let the exclusion constraint catch a race.

On the time zone side, two things keep the "everything is local" assumption true:

1. **Check that the server really runs in your local time.** Render's machines run in UTC. Django normally fixes this at startup by setting the process time zone from `TIME_ZONE`, but that relies on the zone files being present. Open a Render shell once, run `python manage.py shell -c "from django.utils import timezone; print(timezone.now())"`, and confirm it shows local time. If it shows UTC, every "is this slot in the past" check and every reminder will be off by several hours.
2. **Convert outside timestamps on the way in.** Stripe and Twilio send times as Unix timestamps or UTC strings. Turn them into local naive datetimes in one helper so UTC values don't get mixed in with your local ones.

The only place I'd expect you to notice the shortcut is the 24-hour cancellation rule on the two daylight-saving weekends, where it will be off by an hour. I'd accept that.
