---
paths:
  - "frontend/**"
---

# Frontend rules — Next.js, phone first

## Rendering (ADR-0003)

- Public pages (home, product, shop) are server components: a shared WhatsApp link shows a preview, search engines can read the page, and a slow phone sees words before scripts.
- `"use client"` goes on the smallest part that needs it: the search box, the area picker, the results, the rings. Owner pages may be client pages.
- Read `params` and `searchParams` with `await`. Check the installed Next.js version's own docs (`node_modules/next/dist/docs`) before using an API you are unsure of.
- No server actions and no route handlers that hold business rules: Django owns the rules.

## Data

- The server side calls Django at `API_INTERNAL_URL`; the browser calls the same address as the page. Both use the typed client in `src/api/client.ts`.
- `src/api/schema.d.ts` is generated: never edit it.
- The address of a page holds what a person may share: search text, item, area, distance, sort. Never a position (ADR-0013).

## Words

- Every visible string is a key in `messages/sw.json` and `en.json`, Swahili first, `aria-label` and `placeholder` included. A test fails when one book misses a key.
- The site's name comes from `shared/brand.json`.
- The API's `errors.<code>` map to sentences in both books.
- Swahili lives at `/`, English at `/en/` (ADR-0015). `<html lang>` follows.
- Only the language button changes the remembered language, and only `/` uses it, on arrival (R29). Any other link keeps its own language.

## Showing numbers and times (one helper each, in `src/lib/format.ts`)

- Price: `TZS 81,000`, no decimals. Per unit: `1,620 kwa kilo`. No per-unit price for an item whose size is a capacity (a 16 L sprayer).
- Distance: `km 1.2` in Swahili, `1.2 km` in English, always "about": it is a straight line.
- Time: both clocks in Swahili, `saa 2:00 asubuhi (08:00)`; `08:00` in English (R29).
- Price age: from the dates the API sends, never by counting days on the phone with its own rule.

## The look (docs/05-screens.md)

- Colours, corners and sizes come from the tokens in `globals.css`, light and dark. No colour value inside a component.
- **Green is only for WhatsApp.** The price is the biggest thing on a card, distance beside it.
- Touch targets are at least 44 px. Text is at least 16 px, small print 13 px.
- State is never shown by colour alone: "Wazi" and "Imefungwa" are words.
- Every screen has its empty, loading, error and offline state. No dead ends (R20).

## Offline (ADR-0016)

- The app shell comes from the service worker. The last results are saved in IndexedDB by our own code, with the time they were saved.
- A saved page never says "open now", "cheapest" or "nearest" (R30). An owner's change is never queued: it saves now, or says "Haijahifadhiwa" with a retry (R31).

## Speed budgets

- Public pages: at most 200 KB of compressed script; largest content under 2.5 s on Lighthouse's slow mobile setting.
- Images have a width and height, are WebP or AVIF, and load late when below the screen. One font family, `latin` subset.
- A map library is loaded only on the tap that opens the street map.

## Tests

- Vitest + Testing Library next to the code; Playwright in `frontend/e2e/` for the customer's journey, at 360 px wide.
- Find things as a person does: by role and by name, in Swahili.
- Scripts: `pnpm dev`, `build`, `test`, `lint`, `format`, `typecheck`, `gen:api`, `e2e`.
