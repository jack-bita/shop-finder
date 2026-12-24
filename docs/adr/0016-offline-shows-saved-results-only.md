---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: low
---

# ADR-0016 · Offline shows saved results; changes need internet

## Context

MPC sells offline, so it queues changes. Here an old price shown as new, or a change that seems saved, does harm.

## Decision

The site installs as an app. Our code saves the last searches in IndexedDB with their time. Offline, prices keep their own dates and the 14 and 45 day limits; nothing says open, cheapest or nearest. An owner's change is never queued: it saves now or says it didn't.

## Consequences

- **Good:** Simple and honest.
- **Cost:** An owner without signal has to try again.

## Alternatives considered

- **An outbox, as in MPC:** weeks of work, and two people could overwrite each other's price hours later.
