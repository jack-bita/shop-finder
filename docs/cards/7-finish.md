# Stage 7 · Finish

**Goal:** Speed, words, screenshots, README and a short video. No new features after 24 January.
**You'll learn:** measuring before changing; telling the story of a project.

### FIN-1 · Fast on a slow phone
`M` · Claude-led · after SHOP-4 · branch `perf/fin-1-speed`
**Learn:** reading a Lighthouse report and a query plan; fixing the biggest thing first.
**Build:** the budgets of 03 as a CI check; Lighthouse on home, product and shop; a load test with 10,000 invented shops on the laptop; the query plans of search and offers; the two or three fixes that matter.
**Done when:**
- [ ] Home, product and shop meet the budgets, with the numbers before and after in the PR.
- [ ] Offers answer in under 200 ms with 10,000 shops, or the guess in 03 is corrected.
**Tests:** `a page over its script budget fails`

### FIN-2 · Words and access
`M` · Jack-led · after SHOP-4 · needs A7 · branch `fix/fin-2-words`
**Learn:** writing for a farmer; using a site without a mouse or without seeing it.
**Build:** Jack reads every Swahili sentence on a phone and corrects it, with the 15 product names marked in `products.csv`; two farmers or shopkeepers try it, if possible; a pass with keyboard, screen reader, large text and voice control ("tap EN"); the language choice kept on iPhones, where Safari forgets a cookie set by a script after 7 days.
**Done when:**
- [ ] No key and no product name is left unchecked.
- [ ] An automatic access check finds nothing serious on any public page.
**Tests:** `axe on every public page`

### FIN-3 · Backups and a warning when it stops
`S` · Claude-led · after FND-8 · branch `ops/fin-3-backups`
**Learn:** a backup you haven't restored is a hope.
**Build:** an encrypted nightly backup in a second place, kept 14 days; a restore on the laptop, written down in `docs/runbooks/restore.md`; an outside check of the address; a warning when a nightly job or a disk fails.
**Watch out:** do this before real owners are invited to sign up.
**Done when:**
- [ ] A restored copy opens with the right number of shops.
- [ ] Stopping the site sends a warning within 10 minutes.

### FIN-4 · Show it to the world
`M` · Jack-led · after FIN-1, FIN-2 · needs A8 · branch `docs/fin-4-readme`
**Learn:** explaining a project in two minutes.
**Build:** the final name in `shared/brand.json`, icons and the address; a README with the problem, a picture, the live link, three decisions worth reading and how to run it; screenshots in both languages; a 60 to 90 second video; a short write-up on the misspelled search, with its numbers.
**Done when:**
- [ ] Someone who has never heard of it understands it in two minutes.
- [ ] Every link works in a private window on a phone.
