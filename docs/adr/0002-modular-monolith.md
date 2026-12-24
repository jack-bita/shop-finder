---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: high
---

# ADR-0002 · One Django project, cut into apps with layers; logic lives in services

## Context

One person builds this in five weeks, and it should still be clear at ten times the size.

## Decision

One Django project. Each app owns its tables and imports only from lower layers (03, *Backend apps*); import-linter checks it in CI. Writes live in `services.py`, reads in `selectors.py`, pure rules in `calculations.py`. Views, serializers, `save()`, signals and jobs stay thin.

## Consequences

- **Good:** One thing to deploy, and an app can be split off later along a line that already exists.
- **Cost:** Some ceremony for small features.

## Alternatives considered

- **Microservices:** many deploys and network failures for no gain at this size.
- **Logic in models and serializers:** quick at first, then the same rule lives in three places.
