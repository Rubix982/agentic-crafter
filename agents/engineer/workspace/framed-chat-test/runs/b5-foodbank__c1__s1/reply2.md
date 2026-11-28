Sure, a name dropdown is reasonable for 40 people. The trade-off is that anyone with the link can see the names, and can sign anyone up or drop anyone out. For a group that knows each other that's usually fine. I'd list people as first name plus last initial, and if it ever gets misused, a shared passcode is a small change later.

The dropdown needs a list of volunteers, so there's now a third table, and `signups` points at it instead of storing names.

**schema.sql** (keep `shifts` as it is; replace `signups` and add `volunteers`)

```sql
CREATE TABLE IF NOT EXISTS volunteers (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name   TEXT NOT NULL UNIQUE,         -- 'Ana P.'
    active INTEGER NOT NULL DEFAULT 1    -- set to 0 when someone leaves
);

CREATE TABLE IF NOT EXISTS signups (
    id           INTEGER PRIMARY KEY AUTOINCREMENT,
    shift_id     INTEGER NOT NULL REFERENCES shifts(id) ON DELETE CASCADE,
    volunteer_id INTEGER NOT NULL REFERENCES volunteers(id),
    signed_up_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    UNIQUE (shift_id, volunteer_id)
);
```

`active` lets someone disappear from the dropdown without deleting their past signups.

**init_db.py**: add these two lines before `db.commit()`:

```python
names = ["Ana P.", "Ben K.", "Chris L."]   # your real list goes here
db.executemany("INSERT INTO volunteers (name) VALUES (?)", [(n,) for n in names])
```

Since the tables changed, delete the old `foodbank.db` and run `python init_db.py` again. It only held test data.

**app.py** (whole file)

```python
import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE = os.path.join(BASE_DIR, "foodbank.db")


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


@app.route("/")
def upcoming_shifts():
    db = get_db()
    shifts = db.execute("""
        SELECT shifts.*,
               COUNT(signups.id) AS signed_up,
               GROUP_CONCAT(volunteers.name, ', ') AS names
        FROM shifts
        LEFT JOIN signups ON signups.shift_id = shifts.id
        LEFT JOIN volunteers ON volunteers.id = signups.volunteer_id
        WHERE shifts.shift_date >= date('now')
        GROUP BY shifts.id
        ORDER BY shifts.shift_date, shifts.start_time
    """).fetchall()
    volunteers = db.execute(
        "SELECT id, name FROM volunteers WHERE active = 1 ORDER BY name"
    ).fetchall()
    db.close()
    return render_template("shifts.html", shifts=shifts, volunteers=volunteers)


@app.route("/shifts/<int:shift_id>", methods=["POST"])
def change_signup(shift_id):
    volunteer_id = request.form.get("volunteer_id")
    action = request.form.get("action")

    if volunteer_id:
        db = get_db()
        if action == "signup":
            db.execute(
                "INSERT OR IGNORE INTO signups (shift_id, volunteer_id) VALUES (?, ?)",
                (shift_id, volunteer_id),
            )
        elif action == "dropout":
            db.execute(
                "DELETE FROM signups WHERE shift_id = ? AND volunteer_id = ?",
                (shift_id, volunteer_id),
            )
        db.commit()
        db.close()

    return redirect(url_for("upcoming_shifts"))
```

A few notes on the new route:

- `INSERT OR IGNORE` means signing up twice does nothing instead of crashing.
- The `?` placeholders let SQLite fill in the values safely. Never paste form values into the SQL string yourself.
- It redirects back to the list after saving, so refreshing the page doesn't submit the form a second time.

**templates/shifts.html**

```html
<!doctype html>
<title>Upcoming shifts</title>
<h1>Upcoming shifts</h1>
<table>
  <tr><th>Date</th><th>Time</th><th>Shift</th><th>Signed up</th><th></th></tr>
  {% for s in shifts %}
  <tr>
    <td>{{ s.shift_date }}</td>
    <td>{{ s.start_time }}–{{ s.end_time }}</td>
    <td>{{ s.title }}</td>
    <td>
      {{ s.signed_up }} of {{ s.spots_needed }}
      {% if s.signed_up < s.spots_needed %}<strong>(needs people)</strong>{% endif %}
      <br><small>{{ s.names or "" }}</small>
    </td>
    <td>
      <form method="post" action="{{ url_for('change_signup', shift_id=s.id) }}">
        <select name="volunteer_id" required>
          <option value="">Pick your name</option>
          {% for v in volunteers %}
          <option value="{{ v.id }}">{{ v.name }}</option>
          {% endfor %}
        </select>
        <button name="action" value="signup">Sign up</button>
        <button name="action" value="dropout">Drop out</button>
      </form>
    </td>
  </tr>
  {% else %}
  <tr><td colspan="5">No upcoming shifts.</td></tr>
  {% endfor %}
</table>
```

Both buttons share `name="action"`, so the browser sends whichever one was clicked. `required` on the dropdown stops anyone submitting without picking a name.

I also added the names of who's signed up under each count. That's how a volunteer can tell their click worked, and it gives the coordinator her "who's coming" view.

If picking your name on every row gets tedious, the page can remember who you are later. The bigger gap right now is that adding a volunteer or a shift means editing code, which won't survive you stepping away. I'd suggest a simple coordinator page for that next, then the short-staffed heads-up.
