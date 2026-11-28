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
