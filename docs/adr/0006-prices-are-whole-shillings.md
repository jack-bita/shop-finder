---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: high
---

# ADR-0006 · Prices are whole shillings; sizes are exact decimals

## Context

Shops price in whole shillings. Floats make small errors that show up in comparisons.

## Decision

`price_tzs` is a whole number in the database, Python, JSON and TypeScript. Sizes are decimals, stored also in one base unit (g, ml, piece). A per-unit price is worked out for showing only, rounded to whole shillings, and never stored or compared.

## Consequences

- **Good:** Two equal prices are equal.
- **Cost:** A second currency later needs a currency on the area and a smallest unit.

## Alternatives considered

- **Decimal everywhere, as in MPC:** right for payroll and change; here it adds conversion for nothing.
