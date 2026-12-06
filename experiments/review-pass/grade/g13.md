# Review: `send_renewal_reminders`

This job emails customers, and a few of the bugs below would send emails nobody wanted. I'd want them fixed before merging, and the tests should come with this PR rather than a later one.

## Must fix

1. **The first run will email old subscriptions.** `renews_at <= cutoff` has no lower bound. Every past subscription with `reminded = false` matches, so the first deploy emails all of them. It also has no status filter, so cancelled or expired subscriptions get reminders too. Add `renews_at > now()` and `status = 'active'` (or whatever the equivalent column is).

2. **The `reminded` flag never resets.** After the first reminder, the next renewal cycle gets no reminder unless something else clears the flag. Store `reminded_for = renews_at` and compare against it instead of using a boolean.

3. **The `requests` call has no timeout.** If the mailer hangs, the job hangs with it. Add `timeout=(5, 30)` or similar.

4. **One failure stops the whole batch.** `raise_for_status()` aborts the loop. If one bad address (a 4xx) sorts early, it blocks everyone after it on every run. Catch errors per row, log them, and move on. Consider tracking failures so a row isn't retried forever.

5. **Overlapping runs send duplicates.** If two runs overlap (a slow run plus cron, or a retry), both read the same rows and both send. Claim rows atomically, e.g. `SELECT ... FOR UPDATE SKIP LOCKED`, or `UPDATE ... SET claimed_at = now() ... RETURNING`.

6. **Timezones.** `datetime.now()` is naive local time. If `renews_at` is `timestamptz` or stored in UTC, the cutoff is off by the server's UTC offset. Use `datetime.now(timezone.utc)`, or just `now() + interval '7 days'` in SQL.

## Should fix

- **Commit behaviour is unclear.** Does `db.execute` autocommit? If not, a crash partway through loses every `reminded = true` update and the next run re-sends everything. Also, sending and then updating is at-least-once by nature. Pass an idempotency key (e.g. `f"{sub['id']}:{sub['renews_at']}"`) if the mailer supports one.
- **Updating while iterating.** Running updates on the same connection while iterating `db.query` can break, depending on how `Database` is built (server-side cursors, for example). Fetch the IDs first, or process in batches.
- **Resources are never closed.** Neither `db` nor `session` is closed. Use context managers.
- **Hardcoded values.** Move the mailer URL into config. Select only the columns you use instead of `SELECT *`.
- **No logging.** Log how many emails were sent and how many failed so the job can be monitored.

## Tests and testability

The function is hard to test as written because it reads env vars and builds its own clients inside. Accept `db`, `session` and `now` as parameters, with a thin entrypoint that wires up the real ones. That's a small change now and makes the follow-up tests easy.

Given points 1 and 2, I'd ask for at least these tests in this PR: past renewal dates are excluded, cancelled subscriptions are excluded, and a mailer failure doesn't stop the rest of the batch. A `--dry-run` flag would also make the first production run much safer.