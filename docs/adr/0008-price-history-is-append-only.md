---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: medium
---

# ADR-0008 · Price history is only ever added to

## Context

Price-drop emails, trust and later statistics all depend on what the price was.

## Decision

Every price or stock change writes a `listing_change` row through a service. A database trigger refuses to edit or delete one, with two exceptions: filling an empty `alerts_checked_at` once, and removing the rows of a trial copy (R7).

## Consequences

- **Good:** No bug or admin click can quietly rewrite history.
- **Cost:** Raw SQL in one migration, and a table that only grows.

## Alternatives considered

- **Trust the code:** one forgotten path is enough to lose history.
