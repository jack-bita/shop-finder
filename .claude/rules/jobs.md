---
paths:
  - "backend/**/tasks.py"
  - "backend/apps/alerts/**"
  - "backend/config/celery.py"
---

# Background jobs — Celery and Redis (ADR-0010)

- A job is thin: it calls one service. It takes ids, never objects.
- **Every job is safe to run twice.** Celery may deliver the same job again after a crash.
- The database remembers the work, not Redis: a job looks for rows still to do (`alerts_checked_at IS NULL`), so an emptied Redis loses nothing.
- Queue a job only after the save is committed: `transaction.on_commit(...)`.
- Set a time limit and a retry count on every job. Retry only what can heal: a network error, not a wrong address.
- An email is recorded before it is sent, in a row the database keeps unique (R27, R28). If the send fails, the row says so and the next run retries it.
- Trial copies never start an email or a catalogue request (R7, R10).
- Nightly jobs run at a Tanzania time, and each logs its start, end and count.
- Redis holds only what may vanish: the cache and the queue. Cache keys that depend on a trial visitor include the trial's id.
- Tests call the service directly; one test per job proves it is wired to it.
