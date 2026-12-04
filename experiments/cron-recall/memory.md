# R-074 · Scheduled jobs, from memory

Written 2026-12-04 by Claude from memory, before fetching any source.

Kubernetes, CronJob
- CJ1 A CronJob creates a Job about once per scheduled time; in some circumstances two Jobs or none may be created, so Jobs should be idempotent.
- CJ2 concurrencyPolicy: Allow (the default), Forbid (skip the new run if the previous is still running), Replace.
- CJ3 startingDeadlineSeconds: a run missed by more than this is skipped; if more than 100 schedules are missed, the controller stops starting the job and logs an error.
- CJ4 A timeZone field sets the schedule's zone; without it the controller's local time zone is used.

GitHub Actions, schedule trigger
- GA1 Cron syntax in UTC; the shortest interval is every 5 minutes; runs use the latest commit on the default branch.
- GA2 Scheduled runs can be delayed during high load, especially at the start of every hour, and some may be dropped; schedule at another minute.
- GA3 In public repositories, scheduled workflows are disabled automatically after 60 days without repository activity.
