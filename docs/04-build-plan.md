# 04 — Build plan

The order, the dates and what is still to answer. Each task has a card in `docs/cards/`; the card is the spec. Type `/start-task <ID>` to begin one.

## The dates

MPC goes live on Monday 28 December 2026. This site is online, finished, by **31 January 2027**. **Features stop on 24 January.**

| Stage | Dates | Cards | Hours | Ends when |
|---|---|---|---|---|
| [1 · Foundation](cards/1-foundation.md) | 29 Dec – 4 Jan | 8 | 14–28 | The address opens on a phone |
| [2 · Shops and products](cards/2-shops-and-products.md) | 5 – 8 Jan | 6 | 11–22 | The API shows 14 demo shops with prices |
| [3 · Search and map](cards/3-search-and-map.md) | 9 – 15 Jan | 8 | 15–30 | A misspelled search shows shops, a map and a comparison |
| [4 · Shop page and WhatsApp](cards/4-shop-page-and-whatsapp.md) | 16 – 18 Jan | 4 | 8–16 | A stranger reaches WhatsApp |
| [5 · Owner dashboard and Try as owner](cards/5-owner.md) | 19 – 22 Jan | 6 | 11–22 | One tap opens a private dashboard |
| [6 · Price-drop alerts](cards/6-price-alerts.md) | 23 – 24 Jan | 2 | 4–8 | An email arrives when a price falls |
| [7 · Finish](cards/7-finish.md) | 25 – 31 Jan | 4 | 7–14 | The link is ready to send to employers |

**38 cards, 70 to 140 hours** by their sizes. That is an estimate: after the first eight cards, compare it with the real hours and move the dates. The feature stages take 27 days, so the plan needs one or two cards on most days, with MPC's first weeks at the same time.

**If a stage ends more than two days late, cut in this order:**
1. Stage 6, price-drop alerts (ALRT-1, ALRT-2).
2. OWN-6, visit numbers.
3. FIND-8, the street map. The rings stay.
4. Then talk about it. Search, map, prices and WhatsApp are never cut.

## Answers needed

Only Jack can answer these. Claude fills in the answer here when Jack gives it; a card that needs one can't start without it.

| # | Question | Needed before | Recommended | Answer |
|---|---|---|---|---|
| A1 | Which server, and who pays? | FND-8 | A small x86 (amd64) server with 4 GB of memory, not MPC's. Seven containers don't fit well in 2 GB | A low-cost one in Europe, x86 with 4 GB, such as Hetzner's CX23. Jack pays. Check the price and that it can be ordered when the card starts |
| A2 | Which address? | FND-8 | A subdomain of the portfolio site, such as `shops.` | **Open.** Jack chooses the address before FND-8. Anything but a portfolio subdomain needs a new ADR in place of ADR-0017 |
| A3 | The repo's name, and public or private? | FND-1 | A neutral name such as `shop-finder`, public. GitHub redirects the old name after a rename | `shop-finder`, public |
| A4 | Who gives the street map's pictures? | FIND-8 | Compare two free plans when the card starts; their limits change | |
| A5 | Who sends the emails? | OWN-1 online, ALRT-1 | A provider with a free plan and our own sending address. Check the price when the card starts | |
| A6 | How long is personal data kept, and must the site register with Tanzania's data protection commission? | ALRT-1, and before real owners join | Unconfirmed alerts 2 days, ended alerts 30 days *(guess)*. Ask the commission: emails would sit on a server outside Tanzania (A1) | |
| A7 | Are the 15 marked Swahili names right? | FIN-2 | `data/demo/products.csv`, last column. They can be corrected any day | |
| A8 | The final name | FIN-4 | Say it to a farmer by phone: can they spell it? Check that the web address is free | |

## How a card is written

```markdown
### CAT-3 · Prices with an age and a history
`M` · Jack-led · after CAT-1, CAT-2 · needs A1 · branch `feat/cat-3-listings`
**Learn:** what you will understand afterwards.
**Build:** what to make, in a few lines.
**Watch out:** the mistake that is easy to make.
**Done when:** checks anyone can see.
**Tests:** names to write first.
```

- `S` is 1–2 hours, `M` is 2–4. Anything bigger is split first.
- **Jack-led** marks the ideas an interviewer asks about: the account, sizes, price history, open hours, search, distance, emails sent once.
- One card = one branch = one pull request = one conversation.
- The ticks below are the only status board. A card is ticked in its own pull request, with its hours: `- [x] CAT-1 · Areas and shops — 3 h`.

## The cards

### Stage 1 · Foundation

- [x] FND-1 · Repository and GitHub setup — 1 h
- [x] FND-2 · Backend skeleton — 0.5 h
- [x] FND-3 · Frontend skeleton — 1 h
- [x] FND-4 · Local stack like production — 1.5 h
- [x] FND-5 · CI runs every check — 1 h
- [ ] FND-6 · Our own account, and the first migration
- [ ] FND-7 · Production images
- [ ] FND-8 · The site is online

### Stage 2 · Shops and products

- [ ] CAT-1 · Areas and shops
- [ ] CAT-2 · The shared catalogue
- [ ] CAT-3 · Prices with an age and a history
- [ ] CAT-4 · The demo data, loaded
- [ ] CAT-5 · Open now, and the Swahili clock
- [ ] CAT-6 · API conventions and a typed client

### Stage 3 · Search and map

- [ ] FIND-1 · Search that forgives mistakes
- [ ] FIND-2 · Shops near me
- [ ] FIND-3 · Search and offers in the API
- [ ] FIND-4 · Home: the search box and the area
- [ ] FIND-5 · Results as a list
- [ ] FIND-6 · Compare prices
- [ ] FIND-7 · The map of rings
- [ ] FIND-8 · Street map on tap

### Stage 4 · Shop page and WhatsApp

- [ ] SHOP-1 · The shop page
- [ ] SHOP-2 · The WhatsApp message
- [ ] SHOP-3 · Install it, and saved results offline
- [ ] SHOP-4 · The journey, tested in a real browser

### Stage 5 · Owner dashboard and Try as owner

- [ ] OWN-1 · Sign up and log in
- [ ] OWN-2 · Add my shop
- [ ] OWN-3 · My prices and stock
- [ ] OWN-4 · Try as owner
- [ ] OWN-5 · The admin's work
- [ ] OWN-6 · Views and WhatsApp taps

### Stage 6 · Price-drop alerts

- [ ] ALRT-1 · Follow a price
- [ ] ALRT-2 · The price-drop email

### Stage 7 · Finish

- [ ] FIN-1 · Fast on a slow phone
- [ ] FIN-2 · Words and access
- [ ] FIN-3 · Backups and a warning when it stops
- [ ] FIN-4 · Show it to the world
