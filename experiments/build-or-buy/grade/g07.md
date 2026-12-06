Here's a minimal starting point: three files, Python's built-in `sqlite3`, and no extra libraries besides Flask.

## Folder layout

```
volunteer_app/
├── app.py
├── init_db.py
└── templates/
    └── shifts.html
```

## 1. `app.py`: the web app

```python
import os
import sqlite3
from datetime import datetime
from zoneinfo import ZoneInfo

from flask import Flask, render_template

app = Flask(__name__)

# Full path to the database file, stored next to this app.py.
# (PythonAnywhere runs your app from a different folder, so a plain
# "volunteers.db" would end up somewhere unexpected.)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "volunteers.db")

# PythonAnywhere's servers use UTC time. Change this to your timezone
# so "upcoming" means upcoming for you.
TIMEZONE = ZoneInfo("America/New_York")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row          # lets us write row["title"]
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@app.route("/")
def upcoming_shifts():
    now = datetime.now(TIMEZONE).strftime("%Y-%m-%d %H:%M")

    conn = get_db()
    shifts = conn.execute(
        """
        SELECT shifts.id, shifts.title, shifts.location,
               shifts.starts_at, shifts.ends_at, shifts.capacity,
               COUNT(signups.id) AS signup_count
        FROM shifts
        LEFT JOIN signups ON signups.shift_id = shifts.id
        WHERE shifts.ends_at >= ?          -- includes shifts happening right now
        GROUP BY shifts.id
        ORDER BY shifts.starts_at
        """,
        (now,),
    ).fetchall()
    conn.close()

    return render_template("shifts.html", shifts=shifts)


if __name__ == "__main__":
    app.run(debug=True)
```

## 2. `init_db.py`: creates the tables (run once)

```python
import sqlite3
from app import DB_PATH

SCHEMA = """
CREATE TABLE IF NOT EXISTS shifts (
    id         INTEGER PRIMARY KEY,
    title      TEXT    NOT NULL,
    location   TEXT,
    starts_at  TEXT    NOT NULL,          -- format: 'YYYY-MM-DD HH:MM'
    ends_at    TEXT    NOT NULL,
    capacity   INTEGER NOT NULL DEFAULT 1 -- how many volunteers are needed
);

CREATE TABLE IF NOT EXISTS signups (
    id         INTEGER PRIMARY KEY,
    shift_id   INTEGER NOT NULL REFERENCES shifts(id) ON DELETE CASCADE,
    name       TEXT    NOT NULL,
    email      TEXT    NOT NULL,
    created_at TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (shift_id, email)              -- no double signups for the same shift
);
"""

SAMPLE_SHIFTS = [
    ("Sorting donations", "Warehouse",        "2026-12-13 09:00", "2026-12-13 12:00", 6),
    ("Front desk",        "Community center", "2026-12-14 13:00", "2026-12-14 17:00", 2),
    ("Delivery driver",   "Warehouse",        "2026-12-20 10:00", "2026-12-20 14:00", 3),
]

conn = sqlite3.connect(DB_PATH)
conn.executescript(SCHEMA)

# Only add sample data if the shifts table is empty
if conn.execute("SELECT COUNT(*) FROM shifts").fetchone()[0] == 0:
    conn.executemany(
        "INSERT INTO shifts (title, location, starts_at, ends_at, capacity) "
        "VALUES (?, ?, ?, ?, ?)",
        SAMPLE_SHIFTS,
    )
    conn.executemany(
        "INSERT INTO signups (shift_id, name, email) VALUES (?, ?, ?)",
        [(1, "Alex", "alex@example.com"),
         (1, "Sam", "sam@example.com"),
         (2, "Jo", "jo@example.com")],
    )
    conn.commit()
    print("Tables created and sample data added.")
else:
    print("Tables are ready (sample data was already there).")

conn.close()
```

## 3. `templates/shifts.html`: the page

```html
<!doctype html>
<html>
<head>
  <meta charset="utf-8">
  <title>Upcoming shifts</title>
  <style>
    body  { font-family: sans-serif; max-width: 800px; margin: 2em auto; padding: 0 1em; }
    table { border-collapse: collapse; width: 100%; }
    th, td { border-bottom: 1px solid #ddd; padding: 8px; text-align: left; }
    .full { color: #b00; font-weight: bold; }
  </style>
</head>
<body>
  <h1>Upcoming shifts</h1>

  {% if shifts %}
    <table>
      <tr>
        <th>Shift</th>
        <th>Where</th>
        <th>When</th>
        <th>Signed up</th>
      </tr>
      {% for shift in shifts %}
        <tr>
          <td>{{ shift.title }}</td>
          <td>{{ shift.location or "" }}</td>
          <td>{{ shift.starts_at }} – {{ shift.ends_at[11:] }}</td>
          <td>
            {{ shift.signup_count }} / {{ shift.capacity }}
            {% if shift.signup_count >= shift.capacity %}
              <span class="full">Full</span>
            {% endif %}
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

## Try it on your own computer first

```bash
pip install flask
python init_db.py
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

## A few things worth understanding

- **`LEFT JOIN` + `COUNT(signups.id)`**: This is the key part of the query. A `LEFT JOIN` keeps shifts that have no signups, and `COUNT(signups.id)` counts them as 0. A plain `JOIN` would hide empty shifts, and `COUNT(*)` would wrongly show 1 for them.
- **Dates are stored as text, like `'2026-12-13 09:00'`**: SQLite has no real date type. This format sorts and compares correctly as text, but only if you always use it exactly: 4-digit year, zero-padded (`09:00`, not `9:00`).
- **Always use `?` placeholders** for values in SQL, never f-strings. This matters a lot once people can type things into a signup form, because it prevents SQL injection.

## Putting it on PythonAnywhere

1. **Upload the files.** Use the *Files* tab, or `git clone` in a *Bash console*. Put them in something like `/home/yourusername/volunteer_app`.
2. **Create the database.** In a Bash console, run:
   ```bash
   cd ~/volunteer_app
   python3 init_db.py
   ```
3. **Create the web app.** On the *Web* tab, click *Add a new web app*, then *Manual configuration*, and pick the same Python version you used in step 2.
4. **Edit the WSGI file.** It's linked on the Web tab. Replace its contents with:
   ```python
   import sys
   path = "/home/yourusername/volunteer_app"
   if path not in sys.path:
       sys.path.insert(0, path)

   from app import app as application
   ```
5. **Reload.** Click the green *Reload* button and visit `yourusername.pythonanywhere.com`.

If something breaks, check the **error log** linked on the Web tab. It almost always tells you exactly what's wrong.

**Protect your data:** `volunteers.db` holds all your real signups. Don't overwrite it when you upload new code. If you use git, add `volunteers.db` to `.gitignore`. It's also a good habit to download a backup copy now and then from the Files tab.

## Possible next steps

- A signup form on each shift (name and email, with a check for when the shift is full)
- A simple, password-protected page for adding shifts, so you don't need to edit the database by hand
- Nicer date display (e.g., "Sat 13 Dec, 9:00–12:00")

Just tell me which one you'd like next and I'll keep it at this same level.