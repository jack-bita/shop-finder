# Stage 3 · Search and map

**Goal:** The heart of the project, and the part that gets the most care.
**You'll learn:** trigrams, edit distance, spatial indexes, reading a query plan.

### FIND-1 · Search that forgives mistakes
`M` · Jack-led · after CAT-4 · branch `feat/find-1-name-search`
**Learn:** trigrams and edit distance; measuring a search instead of guessing.
**Build:** `search_name` (one product or one shop); the cleaning function; the steps in 02, *Misspelled search*; a measuring test over `misspellings.csv`; sounding words (*uria*, *kani*, *spreya*, *enpikei*) added to `data/demo/search_names.csv`.
**Watch out:** once a misspelling is saved as a name it no longer tests anything: take it out of the measured file, and lower the target by the same count.
**Done when:**
- [ ] "mbolea urea" finds urea, not NPK.
- [ ] At least 118 of the 134 misspellings find the right product, before any sounding word is added.
- [ ] *saruji*, *sukari* and *trekta* find nothing.
- [ ] "Juma"-style shop names and products come back as two groups.
**Tests:** `test_r18_exact_words_win` · `test_r18_misspellings_score` · `test_words_we_do_not_sell_find_nothing` · `test_r17_both_languages_same_product` · `test_apostrophe_in_ngombe`

### FIND-2 · Shops near me
`M` · Jack-led · after CAT-4 · branch `feat/find-2-nearby`
**Learn:** a circle on a round earth; what an index saves, seen in a query plan.
**Build:** `nearby_offers()` (03), sorted by distance or price; lowest price from fresh prices only; other brands and sizes; per-unit price; the nearest shop when nothing is inside, and the next distance to offer; similar products by group.
**Done when:**
- [ ] Layers mash 50 kg, Yai Kumi, 10 km around Usa River: SH-01 at 81,000 first; lowest SH-05 at 78,500.
- [ ] Subsidised DAP is never compared with normal DAP.
- [ ] Sunflower seed: none within 10 km, nearest about 28 km.
- [ ] Three queries at most, whatever the number of shops.
**Tests:** `test_r19_nearest_first_even_if_dearer` · `test_r21_old_price_is_not_the_lowest` · `test_r12_subsidised_apart` · `test_r13_out_of_stock_leaves_search` · `test_r20_nearest_is_named` · `test_r20_no_similar_medicine` · `test_r22_no_price_per_litre_for_a_sprayer`

### FIND-3 · Search and offers in the API
`M` · Claude-led · after FIND-1, FIND-2, CAT-6 · branch `feat/find-3-search-api`
**Learn:** why a read can be a POST; caching, and when to throw the cache away.
**Build:** `GET search/` and `POST offers/` (03); a 60-second cache for areas, cleared by a price change through an event (backend rules), as `listings` may not import `search`; positions rounded, never cached or logged.
**Done when:**
- [ ] A price change shows at once.
- [ ] A test reads the logs after a search by position and finds no position.
**Tests:** `test_offers_by_position_leave_no_trace` · `test_a_price_change_clears_the_cache` · `test_offers_joins_the_leak_test`

### FIND-4 · Home: the search box and the area
`M` · Claude-led · after FIND-3 · branch `feat/find-4-home`
**Learn:** an accessible suggestion list; asking for a permission at the right moment.
**Build:** the home page of 05: search box, suggestions, area sheet with *use my location*, categories, the drawing; *Which one do you need?*; *Not found* with categories; a *page not found* screen for a wrong address, in both languages, with a way home.
**Done when:**
- [ ] Neema gets from an empty home page to results with one hand at 360 px.
- [ ] Refusing the location still works, through the list.
- [ ] The suggestions work with arrow keys and a screen reader.
**Tests:** `the area is asked for once` · `a refused location opens the list` · `the address never holds a position`

### FIND-5 · Results as a list
`M` · Claude-led · after FIND-4 · branch `feat/find-5-results`
**Learn:** state in the address, so back and share work.
**Build:** the results of 05: sizes, normal or subsidised, sort, open now, cards, other brands, wider search, the empty screen that always offers a next step.
**Watch out:** the WhatsApp button opens the shop page until SHOP-2.
**Done when:**
- [ ] The price is the biggest thing on the card, and its age is always there.
- [ ] Every empty case offers a next step.
- [ ] Back returns to the same place in the list.
**Tests:** `an old price wears its label` · `a hidden price says Uliza bei` · `nothing nearby offers the next distance` · `a vet product offers no similar one`

### FIND-6 · Compare prices
`M` · Claude-led · after FIND-5 · branch `feat/find-6-compare`
**Learn:** turning numbers into one sentence that helps someone decide.
**Build:** the compare tab of 05: the deciding sentence, up to three shops side by side, choosing others, old prices and other brands below.
**Done when:**
- [ ] "Nafuu kwa TZS 2,500, lakini km 4.5 mbali zaidi" is right for the demo data around Usa River.
- [ ] One shop, equal prices and only old prices each have their own sentence.
**Tests:** `r21 old prices are not compared` · `one shop has nothing to compare with` · `equal prices name the nearest`

### FIND-7 · The map of rings
`M` · Claude-led · after FIND-5 · branch `feat/find-7-rings`
**Learn:** drawing with SVG; keeping labels apart.
**Build:** the map tab of 05: rings for each distance, price pins that don't cover each other, the chosen shop below, distance chips, a text list for screen readers.
**Done when:**
- [ ] It draws with no request to a map server, offline too.
- [ ] All pins can be tapped at 360 px with 8 shops.
- [ ] North is up, and a shop to the east is on the right.
**Tests:** `pins do not overlap` · `a shop to the north is above the visitor`

### FIND-8 · Street map on tap
`S` · Claude-led · after FIND-7 · needs A4 · branch `feat/find-8-street-map`
**Learn:** map tiles, and what a free plan allows.
**Build:** a button that loads a map library and tiles only then; the provider's name shown as it asks; a link to directions in the phone's own map app.
**Done when:**
- [ ] No map code or picture loads before the tap.
- [ ] Offline, the button says it needs internet.
**Tests:** `no map script before the tap`
