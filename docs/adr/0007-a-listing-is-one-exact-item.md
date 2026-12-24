---
status: accepted
date: 2026-12-24
standing: confirmed
cost-to-change: high
---

# ADR-0007 · One listing is one shop's price for one exact item

## Context

Comparison is only fair between the same thing: product, brand, size, package and kind of price.

## Decision

The shared catalogue holds `catalogue_item` = product + brand + size + package. A `listing` joins a shop, an item and a price type (normal or subsidised), and is unique for the three. Comparison matches ids, never words. Owners ask for a missing item; an admin adds it.

## Consequences

- **Good:** Any two shops can be compared, in any language, with no guessing.
- **Cost:** Someone must look after the catalogue.

## Alternatives considered

- **Owners type product names freely:** fast to start, and nothing can be compared afterwards.
