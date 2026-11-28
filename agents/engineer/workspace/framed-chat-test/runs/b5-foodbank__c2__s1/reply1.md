Your plan fits the job. Forty volunteers is a small load for one Flask app and one SQLite file, and keeping the stack this plain makes it easier for someone else to take over later.

Three files to start:

```
foodbank/
  app.py
  schema.sql
  templates/shifts.html
```

**schema.sql**

```sql
CREATE TABLE volunteers (
    id    INTEGER PRIMARY KEY,
    name  TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE
);

CREATE TABLE shifts (
    id        INTEGER PRIMARY KEY,
    starts_at TEXT NOT NULL,              -- 'YYYY-MM-DD HH:MM', local time
    ends_at   TEXT NOT NULL,
    task      TEXT NOT NULL,              -- e.g. 'Sorting', 'Distribution'
    needed    INTEGER NOT NULL DEFAULT 1  -- fewer than this = short-staffed
);

CREATE TABLE signups (
    id           INTEGER PRIMARY KEY,
    shift_id     INTEGER NOT NULL REFERENCES shifts(id) ON DELETE CASCADE,
    volunteer_id INTEGER NOT NULL REFERENCES volunteers(id),
    UNIQUE (shift_id, volunteer_id)       -- no signing up twice for one shift
);
```

A signup has to point at a person, so I added a small `volunteers` table. Dropping out later is just deleting the signup row. Dates are stored as text in exactly that format, because then sorting and comparing them as text gives the right order.

**app.py**

```python
import sqlite3
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
from flask import Flask, render_template

BASE = Path(__file__).parent
DATABASE = BASE / "foodbank.db"
LOCAL_TZ = ZoneInfo("America/New_York")   # change to your timezone

app = Flask(__name__)

def get_db():
    db = sqlite3.connect(DATABASE)
    db.row_factory = sqlite3.Row            # rows act like dicts
    db.execute("PRAGMA foreign_keys = ON")
    return db

@app.cli.command("init-db")
def init_db():
    db = get_db()
    db.executescript((BASE / "schema.sql").read_text())
    db.close()
    print("Created foodbank.db")

@app.route("/")
def upcoming_shifts():
    now = datetime.now(LOCAL_TZ).strftime("%Y-%m-%d %H:%M")
    db = get_db()
    shifts = db.execute("""
        SELECT shifts.*, COUNT(signups.id) AS signed_up
        FROM shifts
        LEFT JOIN signups ON signups.shift_id = shifts.id
        WHERE shifts.ends_at >= ?
        GROUP BY shifts.id
        ORDER BY shifts.starts_at
    """, (now,)).fetchall()
    db.close()
    return render_template("shifts.html", shifts=shifts)
```

The `LEFT JOIN` keeps shifts with nobody signed up on the list, showing 0. The timezone line matters because PythonAnywhere's servers run on UTC; without it, shifts would drop off the list hours early or late. (On Windows you may also need `pip install tzdata`.)

**templates/shifts.html**

```html
<!doctype html>
<title>Upcoming shifts</title>
<h1>Upcoming shifts</h1>
<table>
  <tr><th>When</th><th>Task</th><th>Signed up</th></tr>
  {% for s in shifts %}
  <tr>
    <td>{{ s.starts_at }} to {{ s.ends_at[11:] }}</td>
    <td>{{ s.task }}</td>
    <td>{{ s.signed_up }} of {{ s.needed }}
        {% if s.signed_up < s.needed %}<strong>short</strong>{% endif %}</td>
  </tr>
  {% else %}
  <tr><td colspan="3">No upcoming shifts yet.</td></tr>
  {% endfor %}
</table>
```

**Trying it**

```
pip install flask
flask --app app init-db
sqlite3 foodbank.db "INSERT INTO shifts (starts_at, ends_at, task, needed)
  VALUES ('2026-12-05 09:00', '2026-12-05 12:00', 'Sorting', 4);"
flask --app app run
```

Then open http://127.0.0.1:5000. Running `init-db` a second time gives an error instead of wiping your data.

On PythonAnywhere: upload the folder, add a web app with "Manual configuration", and in its WSGI file add your folder to `sys.path` and write `from app import app as application` (the file's comments show the pattern). Then run `flask --app app init-db` once from a Bash console in that folder.

**Before the next step (signing up and dropping out)**

- **How do volunteers say who they are?** That page can't be built until this is chosen. "Type your email" is easiest, but then anyone can drop anyone else out. Emailing each person their own private link is safer and still needs no passwords. Worth asking the coordinator how much that worries her. For now the list shows counts, not names, so it's fine to leave public.
- **What does "short-staffed" mean to her?** I assumed "fewer people than the shift's `needed` number." If she actually means "no driver" or "nobody who can lift," shifts need roles, and that's much easier to add now than later.
- **Stepping away.** Everything about who's coming lives in one file, `foodbank.db`. Keep the code in a GitHub repo with a short README on how to deploy it, and copy that file somewhere else on a regular schedule. It's also worth asking yourself once what this will do that a free sign-up service wouldn't, since those keep running with nobody looking after them. If the answer is clear, carry on; if it's "not much," better to know now.
