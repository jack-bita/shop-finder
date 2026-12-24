---
status: accepted
date: 2026-12-24
standing: confirmed
cost-to-change: low
---

# ADR-0014 · Distance rings first; a street map only on tap

## Context

Map pictures are heavy on slow internet, don't work offline, and OpenStreetMap's free server forbids heavy use.

## Decision

The map tab draws rings and price pins as SVG, with no map pictures. A street map loads only when someone taps for it. Its provider is still to choose (04, A4).

## Consequences

- **Good:** Works offline, loads at once, costs nothing.
- **Cost:** Rings show how far and in which direction, not which road.

## Alternatives considered

- **A street map first:** familiar, but slow and dependent on a provider on every visit.
