---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: low
---

# ADR-0013 · A visitor's position is used and forgotten

## Context

The site needs a position for one search. Keeping it would record where people are. Addresses are written to logs and shared in chats.

## Decision

The phone rounds the position to three decimals (about 100 m), keeps it for the visit only, and sends it in the body of a POST. It never enters an address, a log, the shared cache or the database. A price alert uses an area's centre instead.

## Consequences

- **Good:** Nothing to leak and little to explain.
- **Cost:** Search by position can't be cached by its address, and a shared link opens on an area.

## Alternatives considered

- **Position in the address:** simple and cacheable, but in every log and every shared link.
