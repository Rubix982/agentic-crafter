Before building: **SignUpGenius** already does shift lists with signup counts. Its free plan has ads, and paid plans run about **$10–30/month**. A **Google Form plus a Sheet** is a free option. If you'd rather build your own, here's a simple starting point.

## Folder layout

```
volunteer_app/
├── app.py
├── schema.sql
└── templates/
    └── shifts.html
```

## `schema.sql`: the two tables

```sql
CREATE TABLE IF NOT EXISTS shifts (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    title     TEXT    NOT NULL,
    starts_at TEXT    NOT NULL,   -- format: 'YYYY-MM-DD HH:MM'
    ends_at   TEXT    NOT NULL,
    slots     INTEGER NOT NULL DEFAULT 1   -- how many volunteers needed
);

CREATE TABLE IF NOT EXISTS signups (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    shift_id   INTEGER NOT NULL REFERENCES shifts(id) ON DELETE CASCADE,
    name       TEXT    NOT NULL,
    email      TEXT,
    created_at TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);
```

Dates are stored as text in `YYYY-MM-DD HH:MM` format. That format sorts and compares correctly as plain text, which keeps things simple in SQLite.

## `app.py`

```python
import sqlite3
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from flask import Flask, g, render_template

# Full path to this folder. PythonAnywhere needs full paths.
BASE_DIR = Path(__file__).resolve().parent
DATABASE = BASE_DIR / "volunteers.db"

# PythonAnywhere's servers run on UTC, so we say which time zone "now" means.
LOCAL_TZ = ZoneInfo("America/New_York")  # change to your time zone

app = Flask(__name__)


# ---------- Database helpers ----------

def get_db():
    """Open one database connection per request and reuse it."""
    if "db" not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row          # lets us use row["title"]
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)
    if db is not None:
        db.close()


@app.cli.command("init-db")
def init_db():
    """Create the tables. Run once: flask --app app init-db"""
    db = get_db()
    db.executescript((BASE_DIR / "schema.sql").read_text())
    db.commit()
    print("Database ready.")


@app.cli.command("add-sample-shifts")
def add_sample_shifts():
    """Add a few fake shifts so you can see the page working."""
    db = get_db()
    db.executemany(
        "INSERT INTO shifts (title, starts_at, ends_at, slots) VALUES (?, ?, ?, ?)",
        [
            ("Food bank sorting", "2026-12-12 09:00", "2026-12-12 12:00", 6),
            ("Front desk",        "2026-12-13 13:00", "2026-12-13 17:00", 2),
            ("Holiday meal prep", "2026-12-19 08:00", "2026-12-19 11:00", 10),
        ],
    )
    db.executemany(
        "INSERT INTO signups (shift_id, name) VALUES (?, ?)",
        [(1, "Sam"), (1, "Priya"), (2, "Jordan")],
    )
    db.commit()
    print("Sample shifts added.")


# ---------- Pages ----------

@app.route("/")
def upcoming_shifts():
    now = datetime.now(LOCAL_TZ).strftime("%Y-%m-%d %H:%M")
    shifts = get_db().execute(
        """
        SELECT shifts.id, shifts.title, shifts.starts_at, shifts.ends_at,
               shifts.slots, COUNT(signups.id) AS signup_count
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

The `LEFT JOIN` and `COUNT` do the counting. `LEFT JOIN` makes sure a shift with zero signups still appears, showing 0.

## `templates/shifts.html`

```html
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Upcoming Shifts</title>
  <style>
    body  { font-family: sans-serif; max-width: 700px; margin: 2em auto; padding: 0 1em; }
    table { width: 100%; border-collapse: collapse; }
    th, td { text-align: left; padding: 0.5em; border-bottom: 1px solid #ddd; }
  </style>
</head>
<body>
  <h1>Upcoming Shifts</h1>

  {% if shifts %}
  <table>
    <tr><th>Shift</th><th>Starts</th><th>Ends</th><th>Signed up</th></tr>
    {% for shift in shifts %}
    <tr>
      <td>{{ shift.title }}</td>
      <td>{{ shift.starts_at }}</td>
      <td>{{ shift.ends_at }}</td>
      <td>{{ shift.signup_count }} of {{ shift.slots }}</td>
    </tr>
    {% endfor %}
  </table>
  {% else %}
  <p>No upcoming shifts yet.</p>
  {% endif %}
</body>
</html>
```

## Try it on your computer

From inside `volunteer_app/`:

```bash
pip install flask tzdata
flask --app app init-db
flask --app app add-sample-shifts
flask --app app run --debug
```

Then open http://127.0.0.1:5000. You should see three shifts showing "2 of 6", "1 of 2", and "0 of 10". (`tzdata` is only needed on Windows, but it does no harm elsewhere.)

## On PythonAnywhere

1. In the **Web** tab, create a new web app and choose **Flask**. It creates a folder (e.g. `~/mysite`) and a WSGI file for you.
2. Upload `app.py`, `schema.sql`, and the `templates` folder into that folder, replacing the sample `flask_app.py`.
3. Edit the WSGI file (linked on the Web tab) so the import line reads:
   `from app import app as application`
4. Open a **Bash console**, `cd ~/mysite`, and run the `init-db` command (plus `add-sample-shifts` if you want test data).
5. Click **Reload** on the Web tab.

The `volunteers.db` file lives in that folder. Download it now and then as a backup.

A natural next step would be a signup form, so volunteers can click a shift and add their name. Want me to add that next?