# 03 — Architecture

How the site is built. The reasons are in the [decision records](adr/README.md).

## The big picture

```mermaid
flowchart LR
    phone["Phone or laptop"] -->|HTTPS| caddy[Caddy]
    caddy -->|"/api, /_allauth, /admin, /static"| django["Django on Gunicorn"]
    caddy -->|everything else| next["Next.js"]
    next -->|server side| django
    django --> pg[("PostgreSQL + PostGIS")]
    django --> redis[("Redis")]
    worker["Celery worker and beat"] --> redis
    worker --> pg
    worker -->|email| provider["Email provider"]
```

One address, one server, one Compose file on it. Each part is its own container, so the database, the jobs or the website can move to a bigger server later without a rewrite.

| Part | Version | Its job |
|---|---|---|
| Caddy | 2 | Receives visitors, HTTPS, sends each path to the right part |
| Next.js, React, TypeScript | 16, 19, strict | The pages people see |
| Django, DRF, Gunicorn | 6.1, 3.18 | Rules, data, API, admin |
| PostgreSQL with PostGIS | 18, 3.7 (`postgis/postgis:18-3.7-alpine`, amd64 only) | Data, search, distance |
| Redis | 8 | Short-term cache and the job queue. Nothing that must survive |
| Celery with beat | 5.7 | Emails and nightly work |

Python 3.14, Node 24, uv and pnpm. Exact versions are pinned in the lock files when each card adds them.

## Folders

```
backend/     config/ (settings per environment), apps/ (one per area), tests/
frontend/    src/app/ (pages), src/components/, src/lib/, src/api/ (generated types), messages/, e2e/
deploy/      Caddyfiles, compose files for the server
compose.dev.yml   the containers around Django and Next.js on a laptop
shared/      brand.json (the name), openapi.json (generated), error-codes.json
data/demo/   the invented shops, products and prices, as CSV
docs/        this folder
scripts/     small checks, standard Python only
```

## Backend apps

An app imports only from lower layers (ADR-0002).

| Layer | App | Tables |
|---|---|---|
| 0 | `core` | none: base models, clock, errors |
| 1 | `accounts` | account |
| 2 | `shops` | area, shop, shop_hours, shop_member |
| 2 | `catalogue` | category, product, brand, catalogue_item |
| 3 | `listings` | listing, listing_change, catalogue_request |
| 4 | `search` | search_name |
| 4 | `stats` | daily_count |
| 4 | `alerts` | price_alert, alert_email |
| 5 | `trials` | none: makes and removes trial copies |
| 6 | `demo` | none: the seed and its nightly renewal |

## The main read: nearby offers

The heart of the site. One selector, `search.selectors.nearby_offers(item, price_type, place, km, sort, viewer_trial)`:

1. Start from `visible_shops(viewer_trial)`.
2. Keep shops within `km` of the place (`ST_DWithin` on the geography column, with its GiST index).
3. Join their in-stock listings for that item and price type, `removed_at` empty.
4. Give each a price state: fresh, old or hidden. Compute the lowest from fresh prices only.
5. Sort by distance or price. Old prices sit below when sorting by price.

The answer also holds the other brands and sizes nearby (R22), and, when nothing is found, the nearest shop that has it and the next distance worth trying (R20). So a screen never has to ask twice.

## API

| Route | For |
|---|---|
| `GET /api/v1/health/` | Whether the database and Redis answer. 503 and the part's name when one doesn't |
| `GET /api/v1/areas/`, `/categories/` | The pickers |
| `GET /api/v1/search/?q=` | Products and shops, as two groups; the corrected word, if any |
| `POST /api/v1/offers/` | Nearby offers. A POST because the body may hold a position (ADR-0013); it changes nothing |
| `GET /api/v1/products/{slug}/` | A product, its sizes and brands |
| `GET /api/v1/shops/{slug}/` | A shop, its hours and listings |
| `POST /api/v1/shops/{slug}/events/` | A view or a WhatsApp tap (R25) |
| `/api/v1/owner/…` | The owner's shops, listings and requests |
| `POST /api/v1/trials/` | Try as owner |
| `/api/v1/alerts/…` | Follow, confirm, unsubscribe |
| `/_allauth/browser/v1/…` | Signup, login, password reset |

Errors look like `{"code", "message", "fields", "params"}`. The screen turns the code into a sentence in the visitor's language.

## Frontend pages

| Address | Page | Rendering |
|---|---|---|
| `/` | Search box, area, categories | Server |
| `/search?q=` | Which one do you need? | Server |
| `/product/[slug]?item=&area=&km=&view=` | List, map, compare | Server for the heading, client for results |
| `/shop/[slug]` | The shop | Server |
| `/shop/[slug]/message` | The WhatsApp message | Client |
| `/owner/…` | Dashboard, login, signup, try | Client |

English has the same pages under `/en/`.

## Caching

- Offers for an area (no position, no trial) stay in Redis for 60 seconds *(guess)*. A price change clears that item's entries.
- Offers for a position are not cached: each place is different, and the position is not kept.
- Trial visitors skip the shared cache.

## Security and privacy

| Risk | Answer |
|---|---|
| Someone edits another person's shop | The shop comes from the membership; another shop's id is "not found" (R6) |
| A trial copy or a draft leaks to the public | One selector for every public read, and a test that calls every public route |
| Signing up someone else for emails | Nothing is sent before they click the confirmation (R26) |
| A visitor's movements | Positions are never stored or logged (ADR-0013) |
| Password guessing | allauth's limits, Argon2, session cookies that scripts can't read |
| A script put into a shop's name | React escapes text; strict headers and a content security policy from Caddy |
| Secrets in a public repo | `.env` ignored, GitHub secret scanning and push protection on |
| Losing the server | Encrypted nightly backup in a second place, with a tested restore |

Only three kinds of personal data exist: an owner's email, a shop member's link to a shop, and an alert's email.

## Testing

| Level | What | Tool |
|---|---|---|
| Calculations | Price age, open now, sizes, per-unit price, the Swahili clock | pytest, Vitest |
| Services and selectors | Every rule R1–R31, each with its example from 02 | pytest, real PostgreSQL + PostGIS |
| Search | `misspellings.csv`: at least 118 of 134 right, and unrelated words find nothing | pytest |
| Leaks | Every public route, with a draft, a waiting shop and another visitor's trial | pytest |
| Customer's journey | Search to WhatsApp, at 360 px, in Swahili, online and offline | Playwright |

## Speed budgets

Public pages: 200 KB of compressed script at most; largest content under 2.5 s on Lighthouse's slow mobile setting. Search and offers answer in under 200 ms on the server with 10,000 shops *(guess: FIN-1 measures it)*.

## When it grows

A new region, shop, size or language name is a new row. The table *Growing to more areas and shops* in [02](02-rules-and-tables.md) says what changes first for each part.
