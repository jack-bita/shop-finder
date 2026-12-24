---
status: accepted
date: 2026-12-24
standing: confirmed
cost-to-change: medium
---

# ADR-0009 · Every public read goes through one door; only demo shops at launch

## Context

Invented and real shops must never be mixed up: a farmer could travel to a shop that doesn't exist.

## Decision

`visible_shops()` is the only way public code reaches shops. It returns public shops whose kind is the one their area shows, plus the viewer's own trial copy. Areas show demo shops at launch; opening an area to real shops is an admin's change to one row.

## Consequences

- **Good:** One place to get right, and one test that calls every public route.
- **Cost:** Each new public feature must remember the door; the reviewer checks it.

## Alternatives considered

- **A demo label only:** easy to miss on a small phone.
