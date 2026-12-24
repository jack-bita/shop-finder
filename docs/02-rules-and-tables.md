# 02 — Rules and tables

One row means one shop's price for one exact product and size. Search, comparison, stock and alerts all depend on that rule.

Jack approved these rules on 24 December 2026. **(guess)** marks a number nobody has confirmed: keep each one as a named setting, so changing it is one line. Prices in the examples are invented. `{name}` stands for the site's name (`shared/brand.json`).

A rule is called by its number, **R1** to **R31**, in cards, tests, comments and commits.

## Every version 1 feature has a table and a rule

| Feature | Tables | Rules |
|---|---|---|
| Product and shop search | search_name, product, shop | 16, 17, 18 |
| Near me | shop, area | 2, 19, 20 |
| Price comparison | catalogue_item, listing | 8, 9, 12, 14, 21, 22 |
| WhatsApp button | shop, listing | 23, 24 |
| Shop page | shop, shop_hours, listing | 1, 3, 4, 5, 13 |
| Owner dashboard | shop_member, listing, catalogue_request, daily_count | 6, 10, 12, 13, 15, 25 |
| Price-drop alert | price_alert, listing_change, alert_email | 26, 27, 28 |
| Two languages | product, category, search_name | 17, 29 |
| Try as owner | account, shop | 7, 24 |
| Installable site (PWA) | listing | 30, 31 |

## How the tables connect

Owners type only the middle part. The catalogue side is shared, which is what makes comparison possible.

```mermaid
flowchart LR
    category --> product --> catalogue_item --> listing
    brand --> catalogue_item
    area --> shop --> listing --> listing_change --> alert_email
    account --> shop_member --> shop
    shop --> shop_hours
    shop --> daily_count
    shop --> catalogue_request
    product --> search_name
    shop --> search_name
    catalogue_item --> price_alert --> alert_email
```
## The rules

### Shops and opening hours

| No. | Rule | Example |
|---|---|---|
| R1 | One shop row is one physical place. | Juma has a shop in Usa River and another in Arusha. That is two shops under one login. |
| R2 | A shop has an exact map pin, which the owner confirms, and an area picked from a list. | The pin gives the distance. The area “Usa River” serves customers who do not share their location. |
| R3 | Hours are saved per weekday, and a day can have two periods. “Open now” is worked out in Tanzania time. | Monday 08:00 to 13:00 and 14:00 to 18:00. At 13:30 the shop shows as closed. |
| R4 | An owner can close temporarily with one tap and a return date. | Closed until 2 January. The shop reopens by itself, and its normal hours are untouched. |
| R5 | A shop is public only when it has a name, pin, hours, WhatsApp number and one product, and an admin has approved it. Real shops also wait until their area is opened to them. Only demo shops, which have no WhatsApp number, appear at launch. | A shop without a pin stays a draft, because it could never appear in “near me”. |

### Owners and the demo owner

| No. | Rule | Example |
|---|---|---|
| R6 | A person can change only the shops they are a member of. One shop can have several people. | Juma’s assistant updates stock in Usa River but cannot see the Arusha shop. |
| R7 | “Try as owner” gives each visitor a private copy of a demo shop for 2 hours, then deletes it. Only that visitor sees the changes, and they never trigger price-drop emails. Its name and WhatsApp number are locked. | A recruiter sets layers mash to TSh 1. They see it in their own search, and nobody else does. |

### Product catalogue

| No. | Rule | Example |
|---|---|---|
| R8 | A catalogue item is one product, brand, size and package. Brand can be “no brand”. | Layers mash, Brand A, 50 kg bag is one item. The 25 kg bag is another. |
| R9 | A size is a number plus a unit, never free text. Weight, volume and count do not mix. | 500 g and 0.5 kg are the same size. 1 kg and 1 litre are never compared. |
| R10 | Owners cannot add to the catalogue directly. They send a request, and an admin adds it, links it to an existing item or declines it. Requests made in a “Try as owner” copy are not sent to the admin. | Juma asks for “leyas mash 50kg”. The admin links it to the existing item, so no duplicate appears. |
| R11 | Veterinary items hold a name, brand and size only. There is no field for dose, use or treatment. | A dewormer page shows price and shops, and tells the customer to ask a vet. |

### Price and stock

| No. | Rule | Example |
|---|---|---|
| R12 | A shop has one price per catalogue item, in whole Tanzanian shillings. Subsidised fertiliser can have a second, labelled price, compared only with other subsidised prices. | Juma sells the 50 kg bag at TSh 62,000. Changing it updates that row. |
| R13 | Stock is yes or no. Out-of-stock items stay on the shop page but leave search results and comparison. | Juma taps “Imeisha” (sold out). Neema no longer sees his shop for that item. |
| R14 | Every price shows when it was last confirmed. Up to 14 days is normal. From 15 to 45 days it is labelled old. After 45 days the price is hidden and the site says “Uliza bei” (ask the price). A nightly job renews the demo prices, except a few kept old on purpose to show this rule. | A price confirmed 20 days ago reads “Bei ya siku 20 zilizopita”. One tap on “prices are still correct” renews it. Changing stock does not. |
| R15 | Every price or stock change is recorded. A price change above 50% (guess) asks the owner to confirm first. | Juma types 6,200 instead of 62,000. The site asks “Are you sure?” before anyone sees it. |

### Search, distance and comparison

| No. | Rule | Example |
|---|---|---|
| R16 | One box searches products and shops, and shows them as separate groups. | “Juma” finds Juma’s shop. “Mash” finds feeds. |
| R17 | Each product has many search names in both languages, all leading to the same product. | “Layers mash” and “chakula cha kuku wa mayai” open the same results. |
| R18 | Correct spellings come first. If there are none, the closest spelling is used and the site says so. | “Leyas mash” shows layers mash, with “Showing results for layers mash”. |
| R19 | Results sort by straight-line distance from the customer, or from the centre of the area they picked. They can switch to lowest price. | A shop 1.2 km away comes before one 3.4 km away, even if it costs more. |
| R20 | Search starts at 10 km. If nothing is found, a button offers 25, then 50, then 100 km (guess). If still empty, it offers another product in the same category, except for veterinary products. | No layers mash within 10 km, so the site says “Nearest is 18 km away” with a button to search within 25 km. |
| R21 | Comparison uses the same catalogue item, in stock, with a price no older than 14 days. Older prices sit below, labelled. | Three shops sell Brand A 50 kg at 60,000, 62,000 and 64,500. The 25 kg bag is not mixed in. |
| R22 | Other brands and sizes appear separately, with a price per kg, litre or piece. | 50 kg at 62,000 is TSh 1,240 per kg. 25 kg at 32,000 is TSh 1,280 per kg. |

Rule 20 leaves out veterinary products because offering a “similar” medicine would be treatment advice.

### WhatsApp and visit numbers

| No. | Rule | Example |
|---|---|---|
| R23 | The message holds the product, size, price and the date that price was confirmed, in the customer’s language. | “Habari, nimeona layers mash 50 kg kwa TSh 62,000 (bei ya 20 Januari) kwenye {name}. Bado ipo?” |
| R24 | A demo shop has no phone number. Its button opens WhatsApp with the message and lets the visitor choose a contact. | A recruiter tests the button, and no stranger in Tanzania receives a message. |
| R25 | A view counts once per phone, per shop, per day. WhatsApp taps count the same way. Owner visits and known robots do not count. | Neema opens Juma’s page five times today. He sees one view. The label says “tapped WhatsApp”, because the site cannot know if she sent it. |

### Price-drop alerts

| No. | Rule | Example |
|---|---|---|
| R26 | An alert is one email, one catalogue item, one area and one distance. It starts only after the person clicks a link in a confirmation email. | Neema follows Brand A 50 kg within 25 km of Usa River. Nobody else can sign her up. |
| R27 | An email goes out when the lowest in-stock price, no older than 14 days, falls by 3% or more (guess). If the lowest price rises, the comparison point rises too. | The lowest price goes from 62,000 to 59,000, a fall of 4.8%. Neema gets an email. |
| R28 | At most one email per alert in 7 days, every email has an unsubscribe link, and alerts end after 90 days unless renewed (guess). | A price that moves three times in a week sends one email, not three. |

### Language and offline use

| No. | Rule | Example |
|---|---|---|
| R29 | The first visit opens in Swahili. The site remembers a switch to English. Times in Swahili show both clocks. | 08:00 reads “saa 2:00 asubuhi (08:00)”, because Swahili time counts from sunrise. |
| R30 | Without internet, the phone shows the last results it saved, with the time they were saved. Each price keeps its own confirmed date, and the limits in rule 14 still apply. It never says “open now” or “cheapest” from saved results. | “Huna mtandao. Bei hizi zilihifadhiwa jana saa 10:00 jioni (16:00).” |
| R31 | Owners need internet to change a price or stock. The site says clearly when a change was not saved. | Juma loses signal and taps “sold out”. The site shows “Haijahifadhiwa” (not saved) and a retry button. |

## How misspelled search, distance and comparison work

### Misspelled search compares word by word

R18 says what the visitor sees. This is how the site finds it. A first method compared whole names: candidates by shared three-letter pieces (`pg_trgm`), then the fewest letters to change (`levenshtein`). It passed a test of 9 misspellings. On the full demo catalogue it failed too often, so it is replaced. All numbers below were measured on PostgreSQL 16 with `data/demo/search_names.csv` (162 names) and `data/demo/misspellings.csv` (134 misspellings).

| Method | Right product first, of 134 |
|---|---|
| Whole names: shared pieces, then fewest letters to change | 106 |
| Whole names: shared pieces only | 114 |
| **Word by word, cut-off 0.6** | **118** |

The first method compared the length of whole names, so "mbolea urea" (urea fertiliser) led to NPK, because "Mbolea ya NPK" needs fewer letters changed than "Mbolea ya Urea (ya kukuzia)". A farmer would have seen the wrong fertiliser.

The steps:

1. Clean the text: small letters, no punctuation, and leave out little words such as *ya, za, cha, la, wa, kwa, na, vya*.
2. **All typed words are in one name?** That product comes first, and nothing is "corrected".
3. **Otherwise compare each typed word** with its closest word in each name: 1 minus (letters to change ÷ length of the longer word). Average over the typed words, and keep names at 0.6 or more. `pg_trgm` stays as the index that finds candidates quickly.
4. **Two products close together?** Show both under "Unahitaji ipi?" instead of guessing.
5. Say when the search was corrected.

A lower cut-off of 0.5 finds 124, but it also "finds" products for *saruji* (cement), *sukari* (sugar) and *trekta* (tractor), which nobody here sells. At 0.6, one of nine such words still does: *mchele* (rice) finds the machete.

Spelling can't find a word that is written as it sounds: *uria*, *kani*, *spreya*, *enpikei*. Save those as search names, as R17 does for other languages. PostgreSQL's word-ending dictionaries do not include Swahili, so *jembe* and *majembe* are both saved too.

### Distance

Each shop pin is a PostGIS geography point, so distance comes back [in metres](https://postgis.net/docs/manual-2.5/ST_DWithin.html). ST_DWithin keeps the shops inside the circle, and the results are sorted by distance. The site shows “about 1.2 km”, because the road may be longer. The customer’s position is used for the search and never saved.

### Comparison

The comparison matches the catalogue_item number, never the words. Two shops that chose the same item are always comparable, whichever language they use.

## The tables

Every table also has an id and the dates it was created and changed.

### Shop side

| Table | Main columns | Must be true |
|---|---|---|
| account | email, password, language, is_admin | Email is unique, ignoring capital letters |
| shop_member | account, shop, role (owner or staff) | One row per person per shop |
| shop | name, slug, area, location, directions note, whatsapp_number, status (draft, waiting, public, hidden), kind (real, demo, trial copy), closed_until, expires_at | Real public shops have a number like +255712345678. Demo shops have none |
| area | name_sw, name_en, level (region, district, town), parent, centre point, shows (demo or real shops) | A town belongs to a district. An area never shows demo and real shops together |
| shop_hours | shop, weekday, opens, closes | Periods on one day do not overlap |
| daily_count | shop, date, kind (view or WhatsApp tap), total | One row per shop, date and kind |

### Catalogue side

| Table | Main columns | Must be true |
|---|---|---|
| category | name_sw, name_en, parent, is_veterinary | Five top groups: feeds, veterinary, seeds, fertilisers, tools |
| product | name_sw, name_en, category | Both names are filled in |
| brand | name | Unique. Empty on an item means “no brand” |
| catalogue_item | product, brand, size, unit, base_size, package, image, merged_into | Product, brand, base size and package are unique together |
| search_name | product or shop, text, cleaned text, language | Points to exactly one product or one shop |
| catalogue_request | shop, text typed, size, status, resulting item, reason | Every closed request has an item or a reason |

### Prices and alerts

| Table | Main columns | Must be true |
|---|---|---|
| listing | shop, catalogue_item, price_type (normal or subsidised), price_tzs, in_stock, price_confirmed_at, removed_at | One row per shop, item and price type. Price is above zero |
| listing_change | listing, old and new price, old and new stock, changed by, alerts_checked_at | Rows are added, never edited |
| price_alert | email, language, catalogue_item, price_type, centre point, distance, last_lowest_price, confirmed_at, expires_at | One active alert per email, item, price type and place |
| alert_email | price_alert, listing_change, price, sent_at | One email per alert and change |

Alert jobs look for changes with an empty alerts_checked_at. If Redis restarts, no price drop is lost.

## Growing to more areas and shops

A new area, language name, size or shop is a new row, not new code. The size limits below are estimates and need a load test.

| Part | Version 1 | When it grows |
|---|---|---|
| Shops and areas | Location index on shop | Works the same for a new region. Add the area rows and the shops |
| Hours and owners | One owner role and one staff role | A chain adds members to each shop. More roles are new values |
| Catalogue | One admin handles requests | Give trusted people a category each. Merge duplicates with merged_into |
| Prices | 10,000 shops with 200 items each is 2 million listing rows, which one PostgreSQL server should handle | Add a read-only copy of the database for searches |
| Search | Search the names, then join to nearby listings | Popular searches stay in Redis for 60 seconds (guess) |
| Price history | One table | Split listing_change by month when it reaches tens of millions of rows |
| Visit numbers | Add to the daily total directly | Collect in Redis and save every minute |
| Alerts | One Celery worker | Add workers. Rule 28 and alert_email prevent double emails |
| Other markets | Shillings and Tanzania time | Add currency and time zone to area before opening a second country |

## Added while preparing the build

Small gaps found when the rules met the demo data. They follow the rules above; Jack can still change them.

| What | Why |
|---|---|
| `shop.copied_from` | A visitor's trial copy takes the place of the shop it was copied from in their own search. Without it they would see the same shop twice (R7) |
| `catalogue_item.size_is_capacity` | A 16 L sprayer or a 65 L wheelbarrow is not sold by the litre, so it shows no price per litre (R22) |
| `product.similar_group`, optional | "Another product in the same category" would offer a hoe to someone who wants a chicken drinker. The same group comes first. Farm tools never go wider than their group; veterinary products are never offered (R20) |
| Two exceptions in the price history's lock | `alerts_checked_at` must be filled once, and a trial copy must really be deleted (R7, R15) |
| The shop with no products (SH-15) stays a draft | R5 needs one product before a shop is public. It tests that drafts don't leak |
| "1 bottle" of vaccine is 1 piece in a bottle | R9 knows weight, volume and count only |

## Choices already made

| Question | Answer |
|---|---|
| Can real shops join at launch? | Only demo shops show. Real owners can sign up and wait for approval. Never both kinds in one area |
| Who adds a missing product? | The owner requests it, Jack approves it (R10) |
| What happens to old prices? | Labelled after 14 days, hidden after 45 (R14) |
| Can visitors spoil the demo shop? | No: a private copy for 2 hours (R7) |
| Are different brands the same product? | No: same brand first, others in their own group (R21, R22) |
| How are subsidised prices shown? | Labelled, and never compared with normal prices (R12) |
| Which map? | Distance rings first. A street map opens only on tap |

What is still open is in [the build plan](04-build-plan.md), under *Answers needed*. A good later feature: warn an owner who types a fertiliser price above the government's guide price.

## Sources

- [PostgreSQL: pg_trgm](https://www.postgresql.org/docs/18/pgtrgm.html), for similarity scores, default cut-offs and indexes
- [PostgreSQL: text search dictionaries](https://www.postgresql.org/docs/18/textsearch-psql.html), for the list without Swahili
- [PostGIS: ST_DWithin](https://postgis.net/docs/manual-2.5/ST_DWithin.html) and [distance sorting](https://postgis.net/docs/manual-3.7/geometry_distance_knn.html)
- [WhatsApp: click to chat](https://faq.whatsapp.com/5913398998672934/?locale=en_US) and [Bird: link formats](https://bird.com/explained/whatsapp/what-is-a-whatsapp-click-to-chat-link), for links with and without a number
- [OpenStreetMap: tile policy](https://operations.osmfoundation.org/policies/tiles/)
- [Clyde & Co: data duties in Tanzania](https://www.clydeco.com/en/insights/2025/02/key-obligations-for-data-controllers-and-processor), February 2025
