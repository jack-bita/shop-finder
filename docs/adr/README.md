# Decision records

An ADR (Architecture Decision Record) is a short note about one big decision: why it was needed, what was chosen, what it costs, and what was not chosen. **Read the record before changing what it covers.**

- **Standing:** `confirmed` = Jack said so · `decided` = part of the approved plan · `default` = a best guess, safe to change while building. Jack should look at the defaults first.
- **Cost:** how hard it is to undo later.
- A new record starts from [template.md](template.md) and takes the next number. An accepted one is never rewritten (ADR-0001).

| ADR | Decision | Standing | Cost |
|---|---|---|---|
| [0001](0001-record-decisions.md) | Big decisions are recorded, one short file each | decided | low |
| [0002](0002-modular-monolith.md) | One Django project, cut into apps with layers; logic lives in services | decided | high |
| [0003](0003-next-js-renders-public-pages.md) | Next.js renders the public pages on the server | confirmed | medium |
| [0004](0004-search-in-postgresql-word-by-word.md) | PostgreSQL does the search, word by word | default | low |
| [0005](0005-distance-with-postgis.md) | Distance comes from PostGIS, in a straight line | decided | medium |
| [0006](0006-prices-are-whole-shillings.md) | Prices are whole shillings; sizes are exact decimals | decided | high |
| [0007](0007-a-listing-is-one-exact-item.md) | One listing is one shop's price for one exact item | confirmed | high |
| [0008](0008-price-history-is-append-only.md) | Price history is only ever added to | decided | medium |
| [0009](0009-only-visible-shops-and-demo-first.md) | Every public read goes through one door; only demo shops at launch | confirmed | medium |
| [0010](0010-redis-and-celery.md) | Redis and Celery do the background work | decided | low |
| [0011](0011-try-as-owner-is-a-private-copy.md) | Try as owner gives each visitor a private copy for two hours | confirmed | medium |
| [0012](0012-own-account-model-and-session-login.md) | Our own account model from the first migration; sessions through allauth | decided | high |
| [0013](0013-a-position-is-used-and-forgotten.md) | A visitor's position is used and forgotten | decided | low |
| [0014](0014-rings-first-street-map-on-tap.md) | Distance rings first; a street map only on tap | confirmed | low |
| [0015](0015-swahili-first-two-addresses.md) | Swahili at the main address, English under /en | confirmed | medium |
| [0016](0016-offline-shows-saved-results-only.md) | Offline shows saved results; changes need internet | decided | low |
| [0017](0017-one-server-apart-from-mpc.md) | One small server with Docker Compose, apart from MPC | decided | medium |
| [0018](0018-the-api-description-is-generated.md) | The API's types are generated from the code | decided | low |
| [0019](0019-all-rights-reserved-for-now.md) | The repo is public with all rights reserved, for now | default | low |
