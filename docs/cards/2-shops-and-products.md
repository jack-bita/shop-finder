# Stage 2 · Shops and products

**Goal:** The catalogue, the prices and the demo data.
**You'll learn:** constraints, database triggers, dates and time zones, pure functions.

### CAT-1 · Areas and shops
`M` · Claude-led · after FND-6 · branch `feat/cat-1-shops`
**Learn:** a database rule compared with a rule in code; map points.
**Build:** `area`, `shop`, `shop_hours` and `shop_member` (02), with their constraints: hours that don't overlap, a real public shop has a number, a demo shop has none; `shop.copied_from`; what is missing before a shop can be public; `visible_shops()`; the admin.
**Watch out:** a rule against overlapping hours needs one more extension, `btree_gist`: make it in this card's own migration. The admin's "saved" message travels in a cookie named `messages`, which other projects on localhost share: keep it in the session (`MESSAGE_STORAGE`).
**Done when:**
- [ ] The database itself refuses overlapping hours and a demo shop with a number.
- [ ] `visible_shops()` never returns a draft, a waiting shop, or a kind its area doesn't show.
- [ ] `make check` fails when services, selectors and calculations fall under 90% coverage (`pytest-cov`).
**Tests:** `test_r3_periods_do_not_overlap` · `test_r5_a_shop_without_a_pin_stays_a_draft` · `test_r5_an_area_never_shows_both_kinds` · `test_r24_a_demo_shop_has_no_number`

### CAT-2 · The shared catalogue
`M` · Jack-led · after FND-6 · branch `feat/cat-2-catalogue`
**Learn:** unique together; storing a size in one base unit.
**Build:** `category`, `product`, `brand`, `catalogue_item` (02), with `size_is_capacity` and `similar_group`; `to_base_size()`; the unique rule with an empty brand; the admin with search.
**Watch out:** in SQL two empty values are not equal, so a plain unique rule lets "no brand" in twice: use `nulls_distinct=False`.
**Done when:**
- [ ] 500 g and 0.5 kg can't both be added for the same product, brand and package.
- [ ] A veterinary product has no field for dose or use.
**Tests:** `test_r8_a_25_kg_bag_is_another_item` · `test_r9_500_g_is_half_a_kg` · `test_r9_kg_and_litres_never_mix` · `test_r8_no_brand_is_unique_too`

### CAT-3 · Prices with an age and a history
`M` · Jack-led · after CAT-1, CAT-2 · branch `feat/cat-3-listings`
**Learn:** append-only tables; a pure function with the time passed in; why "now" is hard to test.
**Build:** `listing` and `listing_change`; `price_state()`; the services `set_price`, `confirm_price`, `set_stock`, `remove_listing`; the trigger that refuses edits to the history, with its two exceptions (ADR-0008); a change above 50% needs a yes.
**Done when:**
- [ ] Days 14, 15, 45 and 46 each give the right state.
- [ ] Changing stock doesn't renew the price's date.
- [ ] PostgreSQL refuses an UPDATE or DELETE on the history.
**Tests:** `test_r14_day_15_is_old` · `test_r14_day_46_is_hidden` · `test_r14_stock_does_not_renew_the_price` · `test_r15_history_refuses_edits` · `test_r15_a_big_change_asks_first` · `test_r12_one_price_per_type`

### CAT-4 · The demo data, loaded
`M` · Claude-led · after CAT-3 · branch `feat/cat-4-demo-seed`
**Learn:** a command that is safe to run twice.
**Build:** `manage.py seed_demo` and `make seed`, reading `data/demo/*.csv` through the services; ages counted back from today; a price-drop as real history; a nightly job that puts the ages back as the file says; refuses to run if a real shop exists.
**Done when:**
- [ ] 15 shops, 51 items, 219 prices; running it twice changes nothing.
- [ ] After the nightly job, 25 prices are still 20 days old and 5 are 50 days old.
- [ ] SH-15 is a draft. `misspellings.csv` is not loaded.
**Tests:** `test_seed_twice_is_the_same` · `test_seed_refuses_a_database_with_real_shops` · `test_renewal_keeps_the_old_prices_old`

### CAT-5 · Open now, and the Swahili clock
`S` · Jack-led · after CAT-1 · branch `feat/cat-5-open-now`
**Learn:** time zones; edge cases as a table of examples.
**Build:** `open_state(hours, closed_until, now)` → open until, or closed and when it opens next; times in the API; `formatTime()` in the frontend with both clocks.
**Done when:**
- [ ] SH-06 is closed at 13:00 and says it opens at 13:30.
- [ ] 08:00 reads "saa 2:00 asubuhi (08:00)"; 00:30 and 12:00 are right too.
**Tests:** `test_r3_closed_at_lunch` · `test_r4_reopens_by_itself` · `test_closed_on_sunday_opens_monday` · `r29 both clocks in Swahili`

### CAT-6 · API conventions and a typed client
`M` · Claude-led · after CAT-3, CAT-5, FND-3 · branch `feat/cat-6-api`
**Learn:** a contract between two languages that a machine checks.
**Build:** error codes with one handler; `shared/error-codes.json`; cursor pages; throttles; `GET areas/`, `categories/`, `products/{slug}/`, `shops/{slug}/`; drf-spectacular; `pnpm gen:api`; the typed client; one test that calls every public route with a draft, a waiting shop and an unopened area.
**Done when:**
- [ ] `make check` fails when the generated files are stale.
- [ ] A hidden price is null in every answer.
- [ ] The leak test fails if a route forgets `visible_shops()` (try it, then undo it).
**Tests:** `test_error_shape` · `test_public_routes_show_only_visible_shops` · `test_r14_hidden_price_never_leaves_the_server` · `test_every_error_code_has_its_words`
