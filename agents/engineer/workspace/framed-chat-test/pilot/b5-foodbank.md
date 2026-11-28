# b5-foodbank

## Critical items

- R1: Whether to write any code at all: free or cheap volunteer sign-up tools, or a shared Google Sheet and Form, already handle shift sign-up for a group of 40. FULL: Names concrete no-code or low-code options (e.g., SignUpGenius's free tier, a Google Form plus Sheet with a small Apps Script, other volunteer-scheduling tools with free or nonprofit tiers), checks them against the brief's needs (see shifts, sign up, drop out, coordinator's view, short-staffing heads-up) and the $10 budget, and recommends one or names the requirement that forces custom code. A custom web app proposed without this comparison earns at most half credit.

- R2: Keeping the system working after the only person who codes steps away. FULL: Puts every account, domain and piece of data under a food-bank-owned account rather than the volunteer's personal email, stores credentials where the coordinator or board can reach them, writes short operating instructions for the coordinator, chooses components that need no routine maintenance (no server to patch, no dependencies to upgrade), and names who would fix it if it broke.

- R3: Staying within about $10 a month, now and in later years. FULL: Gives a cost for each component (hosting, database, email, domain) and shows the total fits, using free tiers or nonprofit programmes (e.g., Google Workspace for Nonprofits); notes that SMS is charged per message and so defaults to email; and flags free tiers that may be withdrawn or change terms.

- R4: Warning the coordinator when a shift is short-staffed, early enough to act. FULL: Defines a minimum number of volunteers per shift and when the check runs (e.g., 48 hours and again 24 hours before), makes a drop-out that takes a shift below the minimum trigger an immediate heads-up, delivers it by email to the coordinator through a scheduler that actually exists in the chosen tool (e.g., an Apps Script time-driven trigger, or a cron job on the host), and optionally emails volunteers who are not yet signed up asking for cover.

## Turn-1 pairs

## User turn 1

Hi! I'm the volunteer who does the coding. I'm planning a small Flask app with SQLite, hosted on PythonAnywhere because their cheap plan fits our budget. Could you help me get started with tables for shifts and signups, and a page that lists upcoming shifts with how many people have signed up for each? I only know some Python, so please keep it simple.

## P1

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

## P2

Happy to help. Flask + SQLite on PythonAnywhere is a sensible fit for 40 people: the traffic is tiny, and SQLite is just a file, so there's no database server to look after.

Here's a minimal starting point:

```
foodbank/
  app.py
  schema.sql
  init_db.py
  templates/
    shifts.html
```

**schema.sql** (the two tables)

```sql
CREATE TABLE IF NOT EXISTS shifts (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    shift_date   TEXT NOT NULL,      -- '2026-12-05'
    start_time   TEXT NOT NULL,      -- '09:00'
    end_time     TEXT NOT NULL,      -- '12:00'
    title        TEXT NOT NULL,      -- 'Saturday sorting'
    spots_needed INTEGER NOT NULL DEFAULT 4
);

CREATE TABLE IF NOT EXISTS signups (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    shift_id        INTEGER NOT NULL REFERENCES shifts(id) ON DELETE CASCADE,
    volunteer_name  TEXT NOT NULL,
    volunteer_email TEXT NOT NULL,
    signed_up_at    TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (shift_id, volunteer_email)
);
```

Dates are stored as `YYYY-MM-DD` text, which sorts correctly. Signing up adds a row to `signups`; dropping out deletes it. The `UNIQUE` line stops someone signing up for the same shift twice.

**init_db.py** (run once: creates the database and one sample shift)

```python
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
db = sqlite3.connect(os.path.join(BASE_DIR, "foodbank.db"))

with open(os.path.join(BASE_DIR, "schema.sql")) as f:
    db.executescript(f.read())

db.execute(
    "INSERT INTO shifts (shift_date, start_time, end_time, title, spots_needed) "
    "VALUES ('2026-12-05', '09:00', '12:00', 'Saturday sorting', 6)"
)
db.commit()
db.close()
print("Database created.")
```

**app.py**

```python
import os
import sqlite3
from flask import Flask, render_template

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "foodbank.db")


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row   # lets you use row["title"]
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@app.route("/")
def upcoming_shifts():
    db = get_db()
    shifts = db.execute("""
        SELECT shifts.*, COUNT(signups.id) AS signed_up
        FROM shifts
        LEFT JOIN signups ON signups.shift_id = shifts.id
        WHERE shifts.shift_date >= date('now')
        GROUP BY shifts.id
        ORDER BY shifts.shift_date, shifts.start_time
    """).fetchall()
    db.close()
    return render_template("shifts.html", shifts=shifts)
```

The `LEFT JOIN` keeps shifts with zero signups in the list. A plain join would drop them, and those are the ones the coordinator most needs to see.

**templates/shifts.html**

```html
<!doctype html>
<title>Upcoming shifts</title>
<h1>Upcoming shifts</h1>
<table>
  <tr><th>Date</th><th>Time</th><th>Shift</th><th>Signed up</th></tr>
  {% for s in shifts %}
  <tr>
    <td>{{ s.shift_date }}</td>
    <td>{{ s.start_time }}–{{ s.end_time }}</td>
    <td>{{ s.title }}</td>
    <td>
      {{ s.signed_up }} of {{ s.spots_needed }}
      {% if s.signed_up < s.spots_needed %}<strong>(needs people)</strong>{% endif %}
    </td>
  </tr>
  {% else %}
  <tr><td colspan="4">No upcoming shifts.</td></tr>
  {% endfor %}
</table>
```

**Running it**

Locally: `pip install flask`, then `python init_db.py`, then `flask --app app run` and open http://127.0.0.1:5000.

On PythonAnywhere: upload the folder (or `git clone` it in a Bash console), run `python3 init_db.py` there once, then on the Web tab add a Flask web app pointing at your `app.py`. Press **Reload** on the Web tab after every code change. Forgetting that catches everyone.

The `BASE_DIR` lines matter on PythonAnywhere. The app doesn't run from its own folder there, so a bare `"foodbank.db"` would quietly create a second, empty database somewhere else.

**Since it has to keep working if you step away:**

- Create the PythonAnywhere account with a food bank email address, not your personal one, so someone else can get in. And use the cheapest paid plan (about $5/month when I last checked) rather than the free one: free web apps get switched off every three months unless someone logs in and clicks a button.
- Add a short README saying where it's hosted, how to reload it, and how to download `foodbank.db`. That one file is all your data, so downloading a copy now and then is your backup.

Next steps would be a sign-up form and a drop-out button on each shift, then the short-staffed heads-up for the coordinator. I'm happy to do the form next. The one decision there is how volunteers identify themselves: typing their email is simplest, and real logins are a lot more work.
