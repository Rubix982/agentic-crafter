One thing before we start: hosted tools like **SignUpGenius** or **SignUp.com** already handle shift signups. They're free with ads, or roughly $10–30/month for ad-free plans. If you'd still rather build your own, here's a simple starting point.

## Project layout

```
volunteer_app/
├── app.py
├── schema.sql
└── templates/
    └── shifts.html
```

## `schema.sql`: the tables

```sql
-- WARNING: running this deletes existing tables and their data.
DROP TABLE IF EXISTS signups;
DROP TABLE IF EXISTS shifts;

CREATE TABLE shifts (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT NOT NULL,
    location   TEXT,
    start_time TEXT NOT NULL,             -- format: 'YYYY-MM-DD HH:MM'
    end_time   TEXT NOT NULL,
    spots      INTEGER NOT NULL DEFAULT 1 -- how many volunteers are needed
);

CREATE TABLE signups (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    shift_id   INTEGER NOT NULL REFERENCES shifts(id) ON DELETE CASCADE,
    name       TEXT NOT NULL,
    email      TEXT NOT NULL,
    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (shift_id, email)              -- no signing up twice for the same shift
);

-- Sample data so the page has something to show. Remove when you have real shifts.
INSERT INTO shifts (title, location, start_time, end_time, spots) VALUES
    ('Food bank sorting', 'Main hall',   '2026-12-12 09:00', '2026-12-12 12:00', 5),
    ('Meal delivery',     'Kitchen door','2026-12-13 11:00', '2026-12-13 14:00', 3),
    ('Holiday toy drive', 'Front lobby', '2026-12-19 10:00', '2026-12-19 16:00', 8);

INSERT INTO signups (shift_id, name, email) VALUES
    (1, 'Alex',  'alex@example.com'),
    (1, 'Priya', 'priya@example.com'),
    (2, 'Sam',   'sam@example.com'),
    (2, 'Jo',    'jo@example.com'),
    (2, 'Lee',   'lee@example.com');
```

## `app.py`: the Flask app

```python
import os
import sqlite3
from datetime import datetime

from flask import Flask, g, render_template

app = Flask(__name__)

# Use a full path so the database is always found, no matter which folder
# the app is started from. This matters on PythonAnywhere.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "volunteers.db")


def get_db():
    """Open one database connection per request and reuse it."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row          # lets you write row["title"]
        g.db.execute("PRAGMA foreign_keys = ON")  # SQLite needs this turned on
    return g.db


@app.teardown_appcontext
def close_db(error):
    """Close the connection when the request is finished."""
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.cli.command("init-db")
def init_db():
    """Create the tables. Run with: flask --app app init-db"""
    db = get_db()
    with open(os.path.join(BASE_DIR, "schema.sql")) as f:
        db.executescript(f.read())
    print("Database created.")


@app.route("/")
def upcoming_shifts():
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    shifts = get_db().execute(
        """
        SELECT shifts.id, shifts.title, shifts.location,
               shifts.start_time, shifts.end_time, shifts.spots,
               COUNT(signups.id) AS signed_up
        FROM shifts
        LEFT JOIN signups ON signups.shift_id = shifts.id
        WHERE shifts.start_time >= ?
        GROUP BY shifts.id
        ORDER BY shifts.start_time
        """,
        (now,),
    ).fetchall()
    return render_template("shifts.html", shifts=shifts)
```

The query works like this:
- **`LEFT JOIN`** keeps shifts that have zero signups. A plain `JOIN` would hide them.
- **`COUNT(signups.id)`** together with **`GROUP BY shifts.id`** gives one row per shift with its signup count.
- Dates are stored as `'YYYY-MM-DD HH:MM'` text. In that format, sorting and comparing strings also sorts and compares the dates correctly.

## `templates/shifts.html`: the page

```html
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Upcoming Shifts</title>
  <style>
    body  { font-family: sans-serif; max-width: 750px; margin: 2em auto; padding: 0 1em; }
    table { border-collapse: collapse; width: 100%; }
    th, td { padding: 8px; border-bottom: 1px solid #ddd; text-align: left; }
    .full { color: green; font-weight: bold; margin-left: 6px; }
  </style>
</head>
<body>
  <h1>Upcoming Shifts</h1>

  {% if shifts %}
  <table>
    <tr><th>Shift</th><th>When</th><th>Where</th><th>Signed up</th></tr>
    {% for shift in shifts %}
    <tr>
      <td>{{ shift.title }}</td>
      <td>{{ shift.start_time }} – {{ shift.end_time[11:] }}</td>
      <td>{{ shift.location or "" }}</td>
      <td>
        {{ shift.signed_up }} / {{ shift.spots }}
        {% if shift.signed_up >= shift.spots %}<span class="full">Full</span>{% endif %}
      </td>
    </tr>
    {% endfor %}
  </table>
  {% else %}
  <p>No upcoming shifts right now.</p>
  {% endif %}
</body>
</html>
```

## Running it on your computer

```bash
cd volunteer_app
pip install flask
flask --app app init-db       # creates volunteers.db with the sample data
flask --app app run --debug   # then open http://127.0.0.1:5000
```

You should see the three sample shifts showing 2/5, 3/3 (marked Full), and 0/8.

## Moving it to PythonAnywhere

1. Upload the files to `/home/yourusername/volunteer_app/` (Files tab).
2. In a **Bash console**: `cd volunteer_app` then `flask --app app init-db`.
3. In the **Web tab**: add a new web app → Flask → point it at `/home/yourusername/volunteer_app/app.py`.
4. Click **Reload**.

Two things to be aware of:
- **Only run `init-db` once.** It deletes and recreates the tables, which would erase real signups.
- **PythonAnywhere's clock is UTC**, so the "upcoming" cutoff may be off by a few hours from your local time. That's fine for now, and it's easy to fix later.

A good next step is a signup form on each shift that saves name and email and blocks signups once a shift is full. Want me to add that next?