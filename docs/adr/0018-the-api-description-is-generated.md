---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: low
---

# ADR-0018 · The API's types are generated from the code

## Context

Backend and frontend are two languages; they drift apart silently.

## Decision

drf-spectacular writes `shared/openapi.json`, openapi-typescript writes the types, openapi-fetch is the client. CI fails when either file is stale. Nobody edits them by hand.

## Consequences

- **Good:** A changed field is a type error before it is a broken page.
- **Cost:** One command after each API change.

## Alternatives considered

- **Hand-written types:** they drift.
