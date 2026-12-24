# Stage 4 · Shop page and WhatsApp

**Goal:** The customer journey works from start to finish.
**You'll learn:** link previews, WhatsApp links, service workers, browser tests.

### SHOP-1 · The shop page
`M` · Claude-led · after FIND-5 · branch `feat/shop-1-page`
**Learn:** what search engines and WhatsApp read from a page.
**Build:** the shop screen of 05; products with a search inside; hours; temporarily closed; directions; the note on veterinary products; title, description and preview picture for shared links.
**Done when:**
- [ ] A shared link shows the shop's name in WhatsApp.
- [ ] Out-of-stock products show as "Imeisha".
- [ ] A draft's address answers "not found".
**Tests:** `r13 out of stock stays on the shop page` · `r11 vet note` · `test_a_draft_shop_is_not_found`

### SHOP-2 · The WhatsApp message
`M` · Claude-led · after SHOP-1 · branch `feat/shop-2-whatsapp`
**Learn:** links that open another app; putting text safely into an address.
**Build:** the message screen of 05 in both languages, editable, with a quantity; `wa.me` with a number for a real shop and without one for a demo shop; copy; the button on cards.
**Done when:**
- [ ] The text holds product, size, brand, price and the price's date.
- [ ] A hidden price asks for the price instead.
- [ ] On a real Android phone and an iPhone or a laptop, WhatsApp opens with the text.
**Tests:** `r23 the message holds the date` · `r24 a demo shop opens without a number` · `an apostrophe and a new line survive the link`

### SHOP-3 · Install it, and saved results offline
`M` · Claude-led · after SHOP-2 · branch `feat/shop-3-offline`
**Learn:** a service worker; what is safe to show when it may be old.
**Build:** the web app manifest, icons, a service worker for the shell; the last searches in IndexedDB with their time; the offline strip and pages of 05; the install offer after the first search; a new version that takes over without breaking an open page.
**Done when:**
- [ ] In flight mode the last search opens, with its time, and never says open, cheapest or nearest.
- [ ] A price that turned 46 days old while saved is hidden.
- [ ] What wasn't saved says so.
**Tests:** `r30 saved results never say cheapest` · `r30 a saved price still gets old` · `the install offer waits for a search`

### SHOP-4 · The journey, tested in a real browser
`M` · Claude-led · after SHOP-3 · branch `test/shop-4-journey`
**Learn:** end-to-end tests, and which few are worth their time.
**Build:** Playwright at 360 px against the production images with the demo data: Neema from search to message; a misspelling; nothing nearby; subsidised DAP; offline; English. An `e2e` job in CI, required to merge.
**Done when:**
- [ ] Six journeys pass in CI in under five minutes.
- [ ] Breaking the WhatsApp link turns it red (try it, then undo it).
**Tests:** `neema.spec.ts` · `offline.spec.ts`
