---
status: accepted
date: 2026-12-24
standing: confirmed
cost-to-change: medium
---

# ADR-0003 · Next.js renders the public pages on the server

## Context

MPC is a static app behind a login. This site is public: strangers arrive from a WhatsApp link or a search engine, on slow phones.

## Decision

Next.js runs as a Node server (standalone build) in its own container. Home, product and shop pages are server components; only the interactive parts are client components. Business rules stay in Django.

## Consequences

- **Good:** A shared link shows the shop's name and a picture; search engines can read the pages; words appear before scripts load.
- **Cost:** One more process to run and about 200 MB of memory; Next.js caching has to be understood.

## Alternatives considered

- **A static export, as in MPC:** no link previews for shops added later, and an empty page until scripts run.
- **Django templates:** fastest pages, but the map, comparison and offline parts would need a second way of working.
