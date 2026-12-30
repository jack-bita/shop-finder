# Stage 5 · Owner dashboard and Try as owner

**Goal:** Juma keeps the prices right, and a recruiter can try it with one tap.
**You'll learn:** sessions, permissions, safe forms, temporary data.

### OWN-1 · Sign up and log in
`M` · Claude-led · after CAT-6 · needs A5 · branch `feat/own-1-login`
**Learn:** session cookies and CSRF; why "wrong email" is never said.
**Build:** allauth signup, email confirmation, login, logout, reset; the owner's area of the site; the owner API base that finds the shop through the membership.
**Watch out:** the laptop needs no email provider; the live site does. If A5 is still open, finish the card and keep signup switched off online. The Django admin has a login page of its own with no limit on guesses: put it behind allauth's, then let Caddy open `/admin` online. Two sign-ups with one email in the same second end in a database error whose text holds that email: catch it, so it never reaches the log.
**Done when:**
- [ ] All of it works on the laptop with Mailpit.
- [ ] Another shop's id answers "not found".
**Tests:** `test_r6_another_shop_is_not_found` · `test_reset_does_not_reveal_accounts` · `test_owner_routes_need_a_login`

### OWN-2 · Add my shop
`M` · Claude-led · after OWN-1, SHOP-1 · branch `feat/own-2-my-shop`
**Learn:** a form that saves as a draft and says what is missing.
**Build:** a sketch first (05). Name, area, the pin confirmed by standing in the shop or moving it, hours with a lunch break, WhatsApp number turned into `+255…`, close until a date; a list of what is missing; *send for approval*.
**Done when:**
- [ ] Juma adds a shop on a phone in under five minutes.
- [ ] The shop waits for approval and is seen by nobody else.
**Tests:** `test_r5_missing_parts_are_listed` · `test_number_becomes_plus255` · `test_r4_closed_until`

### OWN-3 · My prices and stock
`M` · Claude-led · after OWN-2, FIND-1 · branch `feat/own-3-prices`
**Learn:** saving at once without lying when the network fails.
**Build:** a sketch first. Add from the catalogue with the same search; price, subsidised price; the stock switch; "prices are still correct" for one or all; "are you sure?" above 50%; ask for a missing product; *Haijahifadhiwa* with a retry.
**Done when:**
- [ ] A new price shows in the public search at once.
- [ ] With the network off, nothing pretends to be saved.
**Tests:** `r31 a failed save says so` · `r15 6,200 instead of 62,000 asks first` · `test_r10_a_request_reaches_the_admin` · `test_confirm_all_renews_the_dates`

### OWN-4 · Try as owner
`M` · Claude-led · after OWN-3 · branch `feat/own-4-try`
**Learn:** temporary data, and cleaning up after visitors.
**Build:** the button on the home page; the copy of SH-01, its account and login; the copy in place of the original for that visitor; locked name and number; a strip with the time left; the deleting job; limits per address and in total (ADR-0011).
**Watch out:** add the trial copy to the leak test, and keep it out of the shared cache.
**Done when:**
- [ ] A stranger is in the dashboard two seconds after one tap.
- [ ] A second visitor never sees the first one's price.
- [ ] After two hours no row of the copy is left.
**Tests:** `test_r7_only_the_visitor_sees_the_change` · `test_r7_the_original_is_replaced_not_doubled` · `test_r7_deleted_after_two_hours` · `test_r10_a_trial_request_is_not_sent`

### OWN-5 · The admin's work
`M` · Claude-led · after OWN-3 · branch `feat/own-5-admin`
**Learn:** a tool for one careful person.
**Build:** in the Django admin, through services: approve, refuse with a reason or hide a shop; answer a product request (add, link, decline); merge two items; open an area to real shops, only when it has no demo shop showing.
**Done when:**
- [ ] A request for "leyas mash 50kg" is linked to the existing item in three clicks.
- [ ] Merging moves the listings, and two prices in one shop are not lost silently.
**Tests:** `test_r10_a_closed_request_has_an_item_or_a_reason` · `test_merge_keeps_every_shop` · `test_opening_an_area_needs_no_demo_shops`

### OWN-6 · Views and WhatsApp taps
`S` · Claude-led · after OWN-3, SHOP-2 · branch `feat/own-6-visits`
**Learn:** counting people without following them.
**Build:** `daily_count`; one count per phone, shop, day and kind, through a short-lived mark in Redis that holds no identity; robots and the shop's own members left out; two numbers and 30 days in the dashboard.
**Watch out:** second in the cut order.
**Done when:**
- [ ] Five visits by one phone count as one.
- [ ] Nothing stored can be traced to a person.
**Tests:** `test_r25_five_visits_are_one_view` · `test_r25_owner_visits_do_not_count`
