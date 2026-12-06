I'd build a small public web page for your volunteer group. It lists the shifts that haven't started yet and shows how many people have signed up for each, for example "3 of 5". This first version only shows shifts. You add them yourself with a script for now, and the sign-up form comes next.

**Before you build:** free sign-up sheet services already do "list shifts and count sign-ups". SignUp.com, SignUpGenius's free plan (it shows ads) and a shared Google Sheet all cost nothing, and nobody has to maintain code. Building your own makes sense if you want it on your own site, without ads, or shaped to how your group works. If money gets tight, PythonAnywhere's free account can also run this app, but you have to log in and extend it every three months.

## Three choices that shape the tables

- **Store shift times as the local clock time.** A shift at "9:00" means 9:00 where you are, so store `2026-12-12 09:00` as text and set your time zone once in the code. Don't convert to UTC: if summer-time rules change, a stored UTC time can end up an hour off. There's a second trap: **PythonAnywhere's servers run on UTC**. If the code asks the database for "now", it gets UTC time, and the upcoming list will be off by your UTC offset. So the code works out "now" in your time zone in Python.
- **One sign-up per email per shift.** People double-click or press Submit twice. A `UNIQUE (shift_id, email)` rule makes the database refuse the duplicate for you.
- **A `spots` column** for how many people each shift needs, so the page can say "2 more needed".

## The files

Put these in one folder, for example `mysite/`.

**`app.py`**
```python
import os
import sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo

from flask import Flask, g, render_template

app = Flask(__name__)

# Full path, so the app finds the same file however it is started.
DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "volunteers.db")

# All shift times are entered and shown in this zone. Change to yours.
TIMEZONE = ZoneInfo("Europe/London")


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row      # lets you write row["title"]
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.route("/")
def upcoming_shifts():
    now = datetime.now(TIMEZONE).strftime("%Y-%m-%d %H:%M")
    shifts = get_db().execute(
        """
        SELECT shifts.id, shifts.title, shifts.location,
               shifts.starts_at, shifts.ends_at, shifts.spots,
               COUNT(signups.id) AS signed_up   -- not COUNT(*): that gives 1 for empty shifts
        FROM shifts
        LEFT JOIN signups ON signups.shift_id = shifts.id
        WHERE shifts.starts_at >= ?
        GROUP BY shifts.id
        ORDER BY shifts.starts_at
        """,
        (now,),
    ).fetchall()
    return render_template("shifts.html", shifts=shifts)
```

This uses one query with a `LEFT JOIN`, so shifts with nobody signed up still appear. It also avoids running a separate count for every shift.

**`init_db.py`** creates the tables and adds some test shifts:
```python
import sqlite3
from app import DATABASE

SCHEMA = """
CREATE TABLE IF NOT EXISTS shifts (
    id         INTEGER PRIMARY KEY,
    title      TEXT NOT NULL,
    location   TEXT,
    starts_at  TEXT NOT NULL,   -- local time, exactly 'YYYY-MM-DD HH:MM' (09:00, not 9:00)
    ends_at    TEXT NOT NULL,
    spots      INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS signups (
    id         INTEGER PRIMARY KEY,
    shift_id   INTEGER NOT NULL REFERENCES shifts(id),
    name       TEXT NOT NULL,
    email      TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT (datetime('now')),  -- UTC is fine: it's when they clicked
    UNIQUE (shift_id, email)
);
"""

conn = sqlite3.connect(DATABASE)
conn.executescript(SCHEMA)
if conn.execute("SELECT COUNT(*) FROM shifts").fetchone()[0] == 0:
    conn.executemany(
        "INSERT INTO shifts (title, location, starts_at, ends_at, spots) VALUES (?, ?, ?, ?, ?)",
        [
            ("Old shift (should NOT show)", "Hall", "2026-11-01 09:00", "2026-11-01 12:00", 3),
            ("Food bank sorting", "Church hall", "2026-12-12 09:00", "2026-12-12 12:00", 4),
            ("Delivery drivers", "Depot", "2026-12-13 14:00", "2026-12-13 17:00", 2),
        ],
    )
    conn.execute("INSERT INTO signups (shift_id, name, email) VALUES (2, 'Test Person', 'test@example.com')")
conn.commit()
conn.close()
print("Database ready at", DATABASE)
```

**`templates/shifts.html`**
```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Upcoming shifts</title>
</head>
<body>
  <h1>Upcoming shifts</h1>
  {% if shifts %}
  <table>
    <thead><tr><th>When</th><th>Shift</th><th>Where</th><th>Signed up</th></tr></thead>
    <tbody>
    {% for s in shifts %}
      <tr>
        <td>{{ s.starts_at }} – {{ s.ends_at[11:] }}</td>
        <td>{{ s.title }}</td>
        <td>{{ s.location or "" }}</td>
        <td>{{ s.signed_up }} of {{ s.spots }}
            {% if s.signed_up < s.spots %}({{ s.spots - s.signed_up }} more needed){% else %}(full){% endif %}</td>
      </tr>
    {% endfor %}
    </tbody>
  </table>
  {% else %}
  <p>No upcoming shifts yet.</p>
  {% endif %}
</body>
</html>
```

## Try it on your computer

```
pip install flask          (on Windows also: pip install tzdata)
python init_db.py
flask --app app run --debug
```

Open http://127.0.0.1:5000. You should see two shifts, with "1 of 4" on the food bank one, and not the old November shift.

## Put this version on PythonAnywhere now, before building more

Hosting setup is where the surprises are, so get them over with while the app is tiny:

1. Upload the files to `/home/yourusername/mysite/`, with `shifts.html` inside a `templates` folder.
2. On the Web tab, add a new web app and choose Flask with the newest Python. Open the WSGI file linked on that page and make its import line `from app import app as application`.
3. In a Bash console, run `cd ~/mysite && python3 init_db.py`.
4. Click **Reload**. Also switch on **Force HTTPS** on the Web tab.

If you see "no such table: shifts", the app is opening a different database file. That's why `DATABASE` uses the full path.

## Rules to keep as you add to it

- **Never put values into SQL with f-strings.** Always use `?` placeholders, as above. Volunteers will be typing their names into forms, and one missed spot is enough for an attack.
- Flask templates escape whatever volunteers type, so don't add `|safe`.
- **Use debug mode only on your own computer.** Debug mode on the live site shows anyone who triggers an error a page where they can run code on your server.
- **Before real people sign up, set up backups.** Your whole database is one file, so one wrong `DELETE` loses everything. Add a daily task on the Tasks tab that runs this script:
  ```python
  import os, sqlite3
  from datetime import date
  from app import DATABASE
  folder = os.path.join(os.path.dirname(DATABASE), "backups")
  os.makedirs(folder, exist_ok=True)
  src, dst = sqlite3.connect(DATABASE), sqlite3.connect(os.path.join(folder, f"volunteers-{date.today()}.db"))
  src.backup(dst); dst.close(); src.close()
  for old in sorted(os.listdir(folder))[:-30]:   # keep the last 30 days
      os.remove(os.path.join(folder, old))
  ```
  Now and then, download a copy to your own computer from the Files tab.

## Next step: the sign-up form

- Lowercase the email before saving it. If the same email signs up twice, catch `sqlite3.IntegrityError` and show "You're already signed up".
- Two people could take the last spot at the same moment. Is one extra volunteer a problem? That's your group's call. If it's fine, a simple "is it full?" check is enough. If a shift must never go over, do the check and the insert in one statement, then look at `cursor.rowcount` (0 means it was full):
  ```sql
  INSERT INTO signups (shift_id, name, email)
  SELECT ?, ?, ?
  WHERE (SELECT COUNT(*) FROM signups WHERE shift_id = ?) < (SELECT spots FROM shifts WHERE id = ?)
  ```
- Keep names and emails off the public page. The coordinator's "who's coming" page needs a login that the server checks on every request.
- Ask only for name and email, and delete sign-ups for old shifts after a few months.
- SQLite will refuse to delete a shift that people have signed up for. That's on purpose: contact them first.

## Questions for you

- Which time zone are you in? (Change `TIMEZONE` to it.)
- Is going one person over a shift's `spots` acceptable?
- Who adds shifts: you with a script, or coordinators through a page? A page means adding logins.
- Are your volunteers in the EU or UK? If so, PythonAnywhere has an EU-hosted service at eu.pythonanywhere.com. Decide before you set up the account.

Sources: Skeet, "Storing UTC is not a silver bullet" (2019), conclusion; Kleppmann, *Designing Data-Intensive Applications*, pp. 517 and 527; Freeman & Pryce, *Growing Object-Oriented Software*, p. 32; OWASP SQL Injection Prevention and Error Handling cheat sheets.