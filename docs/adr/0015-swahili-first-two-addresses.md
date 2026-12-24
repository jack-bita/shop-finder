---
status: accepted
date: 2026-12-24
standing: confirmed
cost-to-change: medium
---

# ADR-0015 · Swahili at the main address, English under /en

## Context

Swahili opens first; the site remembers a switch. Search engines need one address per language.

## Decision

next-intl serves Swahili at `/` and English at `/en/`. A cookie remembers the choice. Both word books hold the same keys, and a test checks it. Products and areas keep both names in the database.

## Consequences

- **Good:** A link keeps its language; both languages can be found.
- **Cost:** Every page exists twice for caching and tests.

## Alternatives considered

- **One address, language from a cookie:** a shared link opens in the reader's language, but search engines see one language only.
