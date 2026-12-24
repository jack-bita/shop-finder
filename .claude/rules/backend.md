---
paths:
  - "backend/**"
---

# Backend rules — Django + DRF

## Apps and layers (ADR-0002)

An app imports only from lower layers; import-linter checks it in CI. A model may name a higher-layer model by string.

| Layer | Apps |
|---|---|
| 0 | `core` — base models, error codes, the API's error handler, the clock |
| 1 | `accounts` — the account and its login |
| 2 | `shops` (area, shop, hours, members) · `catalogue` (category, product, brand, item) |
| 3 | `listings` — prices, stock, price history, catalogue requests |
| 4 | `search` (names, nearby offers, comparison) · `stats` (views and taps) · `alerts` |
| 5 | `trials` — "Try as owner" copies |
| 6 | `demo` — the demo seed and its nightly renewal; no tables, and no app imports it |

## Inside an app

`models.py` tables, and every rule the database can enforce · `services.py` every write, one function per action, each in a transaction · `selectors.py` every read the API uses · `calculations.py` pure functions, no database · `tasks.py` thin Celery tasks · `api/` thin serializers, views and urls · `admin.py` · `tests/`

- Services take explicit arguments (who, which shop) and return results. They raise domain errors with codes (`listing.price_zero`); one handler turns them into `{"code", "message", "fields", "params"}`.
- A lower app never calls a higher one. When something above must react (search names after a shop is approved, the cache after a new price), the service sends a named event from `core/events.py` after the commit, and a receiver in the higher app calls one service.
- Django admin saves through services too (`save_model` calls the service), or history and checks are skipped.

## Shops and prices

- Public reads start from `shops.selectors.visible_shops(viewer_trial=None)`: public shops in an area opened to their kind, plus the viewer's own trial copy in place of the shop it was copied from (R5, R7). Never filter `Shop.objects` in a view.
- Owner routes find the shop through the account's membership. Another shop's id answers "not found", never "forbidden", so it reveals nothing (R6).
- `price_state(confirmed_at, now)` in `listings/calculations.py` is the only place that knows 14 and 45. An answer carries the state and the two dates it changes on, so a saved page stays right offline (R14, R30).
- A hidden price is left out of the answer: `price_tzs` is null, not sent with a flag.
- The numbers marked *(guess)* in `docs/02-rules-and-tables.md` are named constants in one settings block, not typed into queries.

## Data conventions

- Ids are UUIDv7 (`uuid.uuid7()`). Public pages use slugs.
- Prices are `PositiveIntegerField`, whole shillings. Sizes are `numeric(12,3)` plus a base size in g, ml or pieces. No floats, except coordinates and distances.
- Times are `timestamptz` in UTC; "today", "open now" and "per day" use Africa/Dar_es_Salaam through `core`'s clock, which tests can set.
- `shop.location` is `geography(Point, 4326)`: longitude first, then latitude. Usa River is about (36.86, -3.37).
- Foreign keys use `PROTECT`; a trial copy is the one thing that is really deleted.

## API

- Public: `/api/v1/…`, no login. Owner: `/api/v1/owner/…`, session login. Passwords: allauth at `/_allauth/browser/v1/`.
- snake_case; prices as whole numbers, sizes as strings; ISO 8601 UTC times; cursor pages; throttles on search, login, trials and alerts.
- A visitor's position comes in the body of a POST, never in an address, and no log line holds it (ADR-0013).
- After changing a serializer or view: `cd frontend && pnpm gen:api`, and commit both files it writes.

## Tests

- pytest + pytest-django on real PostgreSQL with PostGIS, never SQLite; factory_boy. Names state the rule: `test_r13_out_of_stock_leaves_search`.
- Every bug fix adds a test. Query counts are pinned on the search and shop routes (`django_assert_num_queries`).
- Run the tests you touched while building; the whole suite once, at the end of the task.

## Privacy

- Logs hold request id, route, status and time: no names, emails, phones, positions or typed search text.
- An email address leaves the server only in an email to that address.
