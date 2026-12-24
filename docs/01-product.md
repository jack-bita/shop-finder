# 01 — Product

**Who near me has this product, and at what price?** The site answers that one question, for the farmer and for the shop owner.

## The problem

- A farmer who needs a bag of layers mash finds out who has it by walking, calling around or asking a neighbour. The shop may be out of stock, or dearer than the one on the next street.
- The shop owner has the product on the shelf, but only people who already know the shop come to buy it.

## The people

**Neema, a customer**, keeps 200 chickens near Usa River. She needs no account.
1. Types "layers mash" in one search box that finds products and shops.
2. Allows her location, or picks her area from a list.
3. Sees nearby shops that have it, as a list and on a map, with price, distance and whether each is open.
4. Compares, and opens the shop she prefers.
5. Taps WhatsApp. The message is already written: product, size, price and the date of that price.

**Juma, a shop owner**, sells feeds and veterinary products.
1. Signs up and adds the shop: name, location, hours, WhatsApp number.
2. Picks products from a shared catalogue and types only the price.
3. Marks a product in or out of stock with one tap.
4. Sees how many people viewed the shop and how many tapped WhatsApp.

**A recruiter or a client** understands the site and tries it within a minute, on a phone, with no account. *Try as owner* opens a private demo shop with one tap.

## Version 1

| Feature | What the visitor gets | If time runs short |
|---|---|---|
| Search for products and shops | One box that still works when a word is misspelled | never cut |
| Near me | Shops by real distance, on a list and a map | never cut |
| Price comparison | The same product and size, side by side | never cut |
| WhatsApp button | A ready-written message | never cut |
| Shop page | Products, prices, hours, directions | never cut |
| Owner dashboard | Products, prices, stock | keep |
| Try as owner | One tap, no signup | keep |
| Swahili and English | Swahili first | keep |
| Installs like an app; last results open without internet | | keep |
| The owner's visit numbers | Views and WhatsApp taps | **cut second** |
| Price-drop alert | An email when a product gets cheaper | **cut first** |

**Left out on purpose:** online payment, delivery, chat, reviews, a mobile app. Each adds weeks and none is needed to prove the idea.

**Only demo shops at launch**, around Arusha and Usa River, clearly labelled. Real owners can sign up, but stay hidden until approved and their area is opened.

**No medicine advice.** Veterinary products are listed for finding a shop only.

## What each part proves to an employer

| They see | It proves |
|---|---|
| Search that forgives typing mistakes | Database work, measured, without a paid search service |
| Shops by distance | Location queries with PostGIS |
| Price-drop emails | Background jobs that are safe to run twice |
| Fast pages on a slow phone | Care for real users |
| Two languages | Building for more than one market |
| A live site with HTTPS | Docker, Caddy and real deployment |
| Small commits with reasons, tests, decision records | Someone a team can work with |

MPC, the shop system, is a private tool that runs one shop's day. This is a public product that connects many shops to customers. Together they cover the two kinds of work clients ask for most.

## Good enough to launch

- A stranger finds the cheapest nearby layers mash and reaches WhatsApp in under a minute, in Swahili.
- The home and product pages meet the speed budgets in [the architecture](03-architecture.md).
- The site is on its own address with HTTPS, and a tested backup exists.
- The README shows the site, the live link and how it works in two minutes of reading.
