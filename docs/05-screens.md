# 05 — Screens

The approved prototype is [docs/prototype/index.html](prototype/index.html): open it in a browser and try it before building a screen. It shows the look and the journey. Its shops and prices are its own; the real demo data is in [data/demo](../data/demo/README.md), and where the two differ, the data wins.

## The look

A clean, well-kept farm shop: calm, clear, quick. The price is the hero.

| Token | Light | Dark | For |
|---|---|---|---|
| `bg` | `#ffffff` | `#1d120c` | Page |
| `ink` | `#2a170e` | `#fbeedd` | Text |
| `soft` | `#6b5145` | `#cdb5a3` | Small print |
| `line` | `#e6d8cc` | `#4a3529` | Borders |
| `maize` | `#fbbf24` | `#4a3208` | Home, headings of a shop, the verdict |
| `on-maize` | `#2a170e` | `#ffe3a0` | Text on maize |
| `soil` | `#a8321a` | `#ff9b7d` | Tags, focus ring, the current tab |
| `tint` | `#fff3d1` | `#33220f` | Quiet background |
| `field` | `#ffffff` | `#1d120c` | Inputs |
| `strong` / `on-strong` | `#2a170e` / `#ffffff` | `#fbeedd` / `#2a170e` | Main buttons, pressed chips |
| `whatsapp` | `#0b7a3f` | `#0b7a3f` | **Only** WhatsApp buttons, with white text |

- Font: Lexend, 400 to 800. Body 16 px, a card's price 38 px, the home heading 32 to 42 px.
- Corners 12 to 18 px. Touch targets 44 px or more, main buttons 52 to 56 px.
- On a wide screen the phone layout sits in a 430 px column.
- A dark strip on top of every page says all shops and prices are invented.

## The customer's screens

| Screen | Holds | Rules |
|---|---|---|
| Home | "Unatafuta nini leo?", the search box, the area, five categories, a drawing of a farm shop | R16, R29 |
| Suggestions | Up to 4, products and shops mixed by closeness, from the second letter | R16–R18 |
| Area | "Uko wapi?": use my location, or pick from the list. Asked only when first needed | R2, R19 |
| Which one? | When several products fit: name, how many shops, nearest, lowest price | R16, R18 |
| Results | Sizes, normal or subsidised, tabs for list, map and compare. Cards: price, distance, shop, brand, per unit, open or closed, age of the price, WhatsApp | R12–R14, R19, R22 |
| Map | Rings around the visitor, a pin per price, the chosen shop below. "Fungua ramani ya barabara" opens the street map | R19 |
| Compare | One sentence that decides ("X ni nafuu kwa TZS 2,500, lakini liko km 4.5 mbali zaidi"), then up to 3 shops side by side. Old prices below, other brands below that | R21, R22 |
| Nothing nearby | The nearest shop that has it, a wider search, another size, similar products | R20 |
| Shop | Name, open or closed, distance, directions, products with a search inside, hours, the WhatsApp bar | R3, R4, R13, R14 |
| Message | The text, ready and editable, a quantity, open WhatsApp, copy | R23, R24 |
| Offline | A strip with the time of saving; saved searches; a clear page for what wasn't saved | R30 |
| Install | Offered after the first search, never before | — |

Results open on the brand that most nearby shops sell.

## The owner's screens

Not in the prototype. OWN-2 to OWN-5 draw each one first, in the same look, and Jack says yes before it is built: my shop and what is missing before it can be public, prices ("prices are still correct" in one tap), stock switch, add from the catalogue, ask for a missing product, visit numbers.

## The WhatsApp message

> Habari {shop},
>
> Nimeona bidhaa hii kwenye {name}:
> {product}, {size}, {brand}
> Bei: TZS {price} (iliwekwa {date})
>
> Nahitaji: {quantity}
> Je, ipo dukani leo kwa bei hiyo?

With a hidden price, the price line asks for the price instead. English has its own text. All Swahili here still needs Jack's check (FIN-2).
