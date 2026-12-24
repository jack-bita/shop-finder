---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: medium
---

# ADR-0005 · Distance comes from PostGIS, in a straight line

## Context

"Near me" must be right, and stay fast with thousands of shops.

## Decision

Each shop's pin is a `geography(Point, 4326)` with a GiST index. `ST_DWithin` keeps the shops inside the circle, and results are sorted by distance. The site says "about", because the road may be longer.

## Consequences

- **Good:** Metres without tricks, and an index that works for any region.
- **Cost:** The database image must include PostGIS, which has no official ARM build, so the server is x86.

## Alternatives considered

- **Latitude and longitude columns with our own formula:** works for 15 shops, but reads every shop each time.
- **Road distance from a routing service:** closer to the truth, but costs money per search.
