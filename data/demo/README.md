# Demo data

Every shop, price, brand and stock status here is **invented**. The area names and their centres are real places around Arusha and Usa River; the shops' positions are not real shops. The seed (CAT-4) loads these files.

| File | Rows | Holds |
|---|---|---|
| `areas.csv` | 8 | Areas and their centre points. `point_is_a_guess` marks three estimates |
| `shops.csv` | 15 | Shops, area, position. No phone numbers: a demo shop has none (R24) |
| `shop_hours.csv` | 103 | One row per open period. A day with no row is closed; two rows are a lunch break |
| `products.csv` | 42 | Swahili and English names, category, similar group. `swahili_name_to_check` marks 15 names Jack still has to check |
| `catalogue_items.csv` | 51 | Product, brand (empty = no brand), size, unit, package. `size_means` is `capacity` for a sprayer or a bucket |
| `listings.csv` | 219 | Price, stock, days since the price was confirmed, and the price before, for a price-drop |
| `search_names.csv` | 162 | Main and other names in both languages |
| `misspellings.csv` | 134 | **Test data, not search names.** The search must find the right product without having seen these |

Built in on purpose: SH-06 closes for lunch. SH-15 has no products, so it stays a draft. 25 prices are 20 days old and 5 are 50 days old. DAP and Urea 50 kg have a normal and a subsidised price. Pig feed is listed but out of stock everywhere, no shop lists fish feed, and sunflower seed is sold only 28 km from Usa River. There are no antibiotics.

Prices are realistic for Arusha in late 2026, but 31 of the 51 price ranges behind them are estimates. SH-01 is the shop that *Try as owner* copies.
