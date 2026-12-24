---
status: accepted
date: 2026-12-24
standing: default
cost-to-change: low
---

# ADR-0004 · PostgreSQL does the search, word by word

## Context

Visitors misspell, in two languages. A paid search service costs money and is one more thing to run. Comparing whole names sent "mbolea urea" to NPK (02, *Misspelled search*).

## Decision

Names live in `search_name`. All typed words found in a name wins; otherwise each typed word is compared with its closest word, average 0.6 or more. `pg_trgm` finds candidates, `levenshtein` measures. Words written as they sound (*uria*, *spreya*) are saved as names.

## Consequences

- **Good:** 118 of 134 test misspellings find the right product, against 106 before; no extra service.
- **Cost:** The cut-off comes from invented data: measure again with what people really type.

## Alternatives considered

- **Elasticsearch, Meilisearch or a hosted service:** better ranking, but another server or bill, and a second copy of the data.
- **Whole-name similarity:** simpler, but wrong for short searches such as "mbolea urea".
