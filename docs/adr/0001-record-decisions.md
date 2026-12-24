---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: low
---

# ADR-0001 · Big decisions are recorded, one short file each

## Context

Reasons get lost when documents are edited. Claude Code, a teammate and an employer all need one place that says what was chosen, why, and what it costs.

## Decision

One file per decision in this folder, from `template.md`. *Standing* says who decided: `confirmed` = Jack said so; `decided` = part of the approved plan; `default` = a best guess that is safe to change. An accepted record is never rewritten: a changed decision is a new record that replaces it.

## Consequences

- **Good:** Reasons survive.
- **Cost:** A few minutes per decision.

## Alternatives considered

- **One long decisions file:** hard to link to, and edits blur what was true when.
