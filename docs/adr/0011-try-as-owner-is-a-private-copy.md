---
status: accepted
date: 2026-12-24
standing: confirmed
cost-to-change: medium
---

# ADR-0011 · Try as owner gives each visitor a private copy for two hours

## Context

A visitor should feel the dashboard without signing up, and must not change what others see.

## Decision

One tap copies shop SH-01 with its hours and listings into a `trial_copy` shop with a temporary account, and logs the visitor in. In that visitor's search the copy takes the original's place. The name and number are locked, no emails or requests leave it, and a job deletes it after two hours. At most 200 live copies and a few per address each hour *(guess)*.

## Consequences

- **Good:** Free to break, always fresh.
- **Cost:** Copy and delete code, and a special case in `visible_shops()`.

## Alternatives considered

- **One shared demo login:** one visitor's joke price greets the next.
- **A fake dashboard in the browser:** cheaper, but proves nothing about the real one.
