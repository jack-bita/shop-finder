---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: low
---

# ADR-0010 · Redis and Celery do the background work

## Context

Emails must not make an owner wait, and demo prices are renewed every night. MPC uses PostgreSQL alone; here a separate queue is part of what the project shows.

## Decision

Celery runs the jobs, beat starts the nightly ones, Redis is the queue and a short cache. The database, not Redis, remembers what is still to do, and every job is safe to run twice.

## Consequences

- **Good:** Standard tools that employers ask for; losing Redis loses no work.
- **Cost:** Three more containers on a small server.

## Alternatives considered

- **A PostgreSQL queue, as in MPC:** fewer parts, and a fair choice; it shows less and shares the database's load.
- **Cron:** no retries, and nothing to see when it fails.
