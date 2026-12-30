# CLAUDE.md

A public website where a farmer in Tanzania searches for a product or a shop, sees who nearby has it and at what price, and contacts the shop on WhatsApp. Agricultural shops only. Swahili opens first, English is one tap away. Phone first, on slow internet. The repo is also a portfolio: **invented shops and prices only**.

**The name isn't final.** It lives in `shared/brand.json` and nowhere else: code, texts and docs read it from there or say "the site". `make check` fails if the name is typed anywhere else.

**Dates:** online by **31 January 2027**. No new features after **24 January**. If time runs short, cut the price-drop alerts first, then the owner's visit numbers. Search, map, prices and WhatsApp are never cut.

**Stack:** Django 6.1 + DRF, PostgreSQL 18 with PostGIS, Redis, Celery, django-allauth (`backend/`) · Next.js 16, React 19, TypeScript strict, Tailwind, next-intl (`frontend/`) · Docker Compose + Caddy (`deploy/`).

## Where things are explained

Open these when a task needs them; don't read them all up front.
- `docs/04-build-plan.md` — the order, the dates and the answers still needed. The cards are in `docs/cards/`, one file per stage. **The card is the spec for a task.**
- `docs/02-rules-and-tables.md` — the 31 rules (R1–R31) and the tables. A rule with an example becomes a test.
- `docs/03-architecture.md` — how it is built. `docs/01-product.md` — what and why.
- `docs/05-screens.md` — the look and each screen; the clickable prototype is `docs/prototype/index.html`.
- `docs/adr/README.md` — one short record per big decision. Read the ADR before changing what it covers.
- `data/demo/README.md` — the demo shops, products and prices.
- `.claude/rules/` — rules for backend, frontend, migrations, jobs, ops and docs. They load when you touch those files; before creating the first file in an area, read its rule file.

## Working with Jack

- Jack builds this to learn and to show employers. Teach as you go: plain English, short sentences, and define each new term the first time you use it.
- **Discuss.** Ask questions when the goal is unclear, and when you see a better way than what was asked, say it with your reason. If a card or a doc looks wrong, say so and propose a fix; don't silently follow it and don't silently change it.
- Design for growth: a new area, shop, size or language name is a new row, not new code.
- Smallest learnable steps: one step = one idea = one commit. Say *why* before *how*.
- The card names the mode:
  - **Claude-led:** you write the code and the tests; Jack reviews, and explains the change back in their own words before the PR.
  - **Jack-led:** start with a 15-minute drill on the card's **Learn** line (a short explanation, one tiny example, two or three questions) and wait for the answers. Then you write the tests, Jack writes the main code, and you review with hints, not answers.
- In both modes you make the commits, and **every commit waits for Jack's yes** (Git, below).

## How every task runs

1. Jack clears the conversation (`/clear`), stays on `main` in plan mode, and types `/start-task <ID>`.
2. Read the card, check it is Ready, discuss it with Jack, then plan small steps that each end in a commit. No code until Jack approves the plan.
3. After the yes, create the card's branch from the newest `main`. Build one step at a time, tests first where the card says. Run that step's tests. When they are green, explain the step and commit only after Jack's yes.
4. Past twice the card's size? Stop. Say what blocks it and propose a split.
5. `/finish-task` — `make check`, the Done list, a review by the `reviewer` subagent, *What I learned*, the PR draft. The card is ticked inside the same PR.
6. After the merge: `/clear`, then the next card. One task, one conversation.

## Commands

Working now: `make check` (everything CI runs; it must pass before any PR) · `make dev` (everything at `localhost:8090`) · `make services` (only the database and Redis) · `make migrate` (the database's tables, up to date) · `make admin` (an account for `/admin/`) · `make down` · `make test` · `make fmt` · `make hooks` (once per clone: the check on each commit message).
`make seed` arrives with its card (CAT-4). `make` alone lists what exists today.

## Git

- Never commit on `main`. One branch per task, named on its card: `feat/find-1-name-search`.
- **You make every commit, and only after Jack says yes.** Before each one, say in plain words what was done (which files, what works now), why it is needed, and the exact message. Then run `git commit`; Claude Code asks Jack to approve it. If the answer is no, ask what to change; never commit around a no.
- **Every commit has a strong reason.** One small, tested step per commit:
  ```
  feat(listings): a price older than 45 days is hidden

  Why: a wrong price costs the farmer a journey (R14).
  ```
  No strong reason? Fold the change into the step it belongs to.
- Subject: `type(scope): what it does, in the present tense`. Types: feat, fix, test, refactor, docs, chore, ci, build, perf. Scope: the app or area (listings, search, frontend, deploy…).
- Stage only what belongs together. Never skip the git hooks (`--no-verify`).
- No force-push and no rebasing of pushed work. Bring `main` in with `git merge origin/main`. Jack pushes, opens the PR and merges.
- The PR title has the same shape: it becomes the one squash commit on `main`.

## Rules that are never broken

If a task seems to need breaking one, stop and ask Jack.
1. **One listing = one shop's price for one exact catalogue item and price type.** Comparison matches ids, never words. Different brands, sizes, or normal and subsidised prices are never compared as if they were the same. (R8, R12, R21, ADR-0007)
2. **A price always carries the date it was confirmed.** Labelled old after 14 days, hidden after 45. The server decides; no screen, message or email shows a hidden price. (R14)
3. **Only visible shops reach the public.** Every public read starts from `visible_shops()`; drafts, waiting shops and other visitors' trial copies never leak. Demo and real shops never share an area. (R5, R7, ADR-0009)
4. **A person changes only the shops they are a member of.** The shop comes from their membership, never from an id the request sends. (R6)
5. **Price history is append-only.** Prices and stock change only through the services in `listings`, which write a `listing_change` row; the database refuses to edit or delete one. (R15, ADR-0008)
6. **Money is whole Tanzanian shillings, an integer. Sizes are `Decimal`.** Never floats. (ADR-0006)
7. **A visitor's position is used and forgotten.** Never stored, never logged. (ADR-0013)
8. **No medicine advice.** Veterinary items hold a name, brand and size only: no dose, use or treatment, and never "a similar product". (R11, R20)
9. **Logic lives in services, selectors and calculations.** Views, serializers, `save()`, signals and Celery tasks stay thin. (ADR-0002)
10. **No real data and no secrets in the repo:** no real shops, phones or emails in code, tests, seeds, docs or commits. Demo shops have no phone number at all. Never read or print `.env`.
11. **Screen text lives in `frontend/messages/sw.json` and `en.json`;** the API sends error codes, not sentences.
12. **Generated files are never edited by hand:** `shared/openapi.json`, `frontend/src/api/schema.d.ts`, `uv.lock`, `pnpm-lock.yaml`. A migration on `main` is never edited; write a new one.
13. **A new dependency** needs Jack's yes first, with the reason.

## Comments

- Every file starts with a short header: what it is for and what it owns.
- Comments explain *why*: each rule, lock, edge case and trade-off. Name the rule or ADR a comment protects (`# R13: out of stock leaves search`). A comment that repeats the code is noise.
- Basics of a language or library are explained to Jack in the chat, not in the code. Change a comment in the same commit as its code.

## Done means

- [ ] Every *Done when* box on the card is ticked, each with a test or a command that shows it.
- [ ] `make check` passes. Services, selectors and calculations keep ≥ 90% coverage.
- [ ] Migrations read line by line; the API types are regenerated.
- [ ] New screen text is in both word books, and Jack has checked the Swahili.
- [ ] Screens work at 360 px wide, by keyboard, and in dark mode.
- [ ] A changed decision ships as a new ADR plus the doc change.
- [ ] The PR has *What I learned* in Jack's words and the hours; the card is ticked.

## Keep these files small

This file stays under 200 lines, each rule file under 80, each card under 45. They are read in every conversation, so extra lines make Claude slower and less careful. What was built goes in the PR, not on the card. `make check` enforces it.
