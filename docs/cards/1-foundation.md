# Stage 1 · Foundation

**Goal:** An almost empty site online early, so the deploy is never a last-minute surprise.
**You'll learn:** settings per environment, containers, a reverse proxy, CI, PostGIS.

### FND-1 · Repository and GitHub setup
`S` · Jack-led · after nothing · needs A3 · branch `chore/fnd-1-setup`
**Learn:** why `main` is protected even when you work alone; what a git hook is.
**Build:** The repo with these files on `main`. On GitHub: squash merges only, with the pull request's title and description as the commit; delete merged branches; secret scanning and push protection; the ruleset. This card's branch fills in A1 and A3 in the build plan, removes the start guide, and is the first pull request.
**Watch out:** apply the ruleset after the first push, or that push is refused too: `gh api repos/{owner}/{repo}/rulesets --input .github/rulesets/main.json`.
**Done when:**
- [x] `make check` passes on the laptop and in the pull request.
- [x] A commit with no `Why:` line is refused.
- [x] A direct push to `main` is refused by GitHub.

### FND-2 · Backend skeleton
`M` · Claude-led · after FND-1 · branch `chore/fnd-2-backend`
**Learn:** a uv project; settings split by environment; a layered design turned into a test.
**Build:** `backend/` with Python 3.14, Django 6.1, DRF; `config/settings/{base,dev,test,prod}.py`; the ten empty apps of 03 with a header each; import-linter contracts for the layers; `GET /api/v1/health/`; ruff, mypy, pytest; `core.brand` reading `shared/brand.json`. Add `check-backend`, `test` and `fmt` to the Makefile.
**Watch out:** no `migrate` before FND-6; the guard refuses it.
**Done when:**
- [x] `make check` runs lint, types, layers and tests.
- [x] An import that climbs a layer turns it red (try it, then undo it).
- [x] `make check` proves the name is read from `shared/brand.json`.
**Tests:** `test_health_returns_ok` · `test_brand_name_comes_from_the_shared_file`

### FND-3 · Frontend skeleton
`M` · Claude-led · after FND-1 · branch `chore/fnd-3-frontend`
**Learn:** server and client components; design tokens; why words live outside the code.
**Build:** `frontend/` with pnpm, Next.js 16 (standalone output), React 19, TypeScript strict, Tailwind; the tokens of 05 for light and dark; Lexend served from our own address; next-intl with Swahili at `/` and English at `/en/`; a *Karibu* page with the language button and the demo strip; ESLint, Prettier, Vitest. Add `check-frontend` to the Makefile.
**Watch out:** this card settles ADR-0003 and ADR-0015, both defaults. Talk them through with Jack before the first line of code.
**Done when:**
- [x] `/` is in Swahili, `/en/` in English, and the choice is remembered.
- [x] A key missing from one book fails a test.
- [x] The page works at 360 px and in dark mode.
**Tests:** `both word books hold the same keys` · `the language button keeps the page`

### FND-4 · Local stack like production
`M` · Claude-led · after FND-2, FND-3 · branch `chore/fnd-4-local-stack`
**Learn:** Docker Compose; a reverse proxy; why one address matters for cookies.
**Build:** `compose.dev.yml` with PostGIS (`postgis/postgis:18-3.7-alpine`), Redis, Mailpit (catches emails on the laptop) and Caddy at `localhost:8090`; Django and Next.js run on the laptop; `.env.example`; `make dev`, `make down`; "Run it locally" in the README.
**Watch out:** MPC's stack may run on the same laptop: choose other ports and another Compose project name. Caddy reaches the laptop through `host.docker.internal`.
**Done when:**
- [x] From a fresh clone, following only the README, the site and `/api/v1/health/` answer at `localhost:8090`.
- [x] Django reaches PostgreSQL and Redis; the health answer says so.
**Tests:** `test_health_names_a_part_that_is_down`

### FND-5 · CI runs every check
`S` · Claude-led · after FND-4 · branch `ci/fnd-5-ci`
**Learn:** CI jobs, containers in CI, and caches.
**Build:** `backend` (`make` starts PostGIS and Redis from `compose.dev.yml`, so CI tests on the laptop's versions) and `frontend` jobs that call the Makefile; both added to the ruleset; Dependabot weekly, grouped, with a 7-day wait.
**Watch out:** the backend job installs `gdal-bin`, or Django can't start. Change the ruleset file and apply it in the same task, or a merge waits for a check that never comes.
**Done when:**
- [x] A pull request shows four green checks; a lint error turns one red.
- [x] GitHub refuses a merge while a check is red.

### FND-6 · Our own account, and the first migration
`M` · Claude-led · after FND-4 · branch `feat/fnd-6-account`
**Learn:** why the user model must be ours before the first migration; what a database extension is.
**Build:** `accounts.Account` (02): UUIDv7 id, email unique whatever the letter case, language, `is_admin` as the door to the Django admin, no username, a manager; the admin; the extensions `postgis`, `pg_trgm`, `fuzzystrmatch`; `make migrate`; base models and the clock in `core`.
**Watch out:** cookies ignore the port, so MPC on the same laptop shares them. Give the login and CSRF cookies names of their own, or one site logs the other out.
**Done when:**
- [x] On an empty database `make migrate` works, and `createsuperuser` asks for an email.
- [x] `Neema@x.com` and `neema@x.com` are the same person.
**Tests:** `test_email_is_unique_whatever_the_case` · `test_ids_are_uuid7` · `test_today_is_the_day_in_tanzania`

### FND-7 · Production images
`M` · Claude-led · after FND-5, FND-6 · branch `build/fnd-7-images`
**Learn:** multi-stage images; why containers don't run as root; what a job queue does.
**Build:** Images for backend and frontend; `deploy/compose.yml` with all seven containers, memory limits and health checks; Celery worker and beat with one nightly test job; a script that starts it all on a laptop and calls the site; an `image` job in CI; the Dockerfiles and `deploy/compose.yml` added to `.github/dependabot.yml`.
**Watch out:** both images need `shared/brand.json`, which sits outside `backend/` and `frontend/`: build them from the top of the repo. The backend image needs `gdal-bin`. It also sets `DJANGO_SETTINGS_MODULE=config.settings.prod`, because `manage.py` falls back to the laptop's settings. `DJANGO_ALLOWED_HOSTS` must include the host the health check calls. Start Next.js with `HOSTNAME=0.0.0.0`: with `127.0.0.1` the Swahili pages redirect to themselves forever. Copy `.next/static` into the standalone folder, or pages answer without styles and scripts; the smoke test fetches one CSS file. The admin needs its own styles too: collect Django's static files and serve them at `/static`. Tell Django that Caddy receives the HTTPS (`SECURE_PROXY_SSL_HEADER`), or the admin refuses every login. One login takes 100 MB of memory for a moment (Argon2): leave room for it in the backend's limit. Old sessions stay in the database for ever: let the nightly job run `clearsessions`.
**Done when:**
- [ ] One command starts the production setup on the laptop, and the smoke test passes.
- [ ] No container runs as root, and only Caddy has open ports.
- [ ] A queued job runs, and is logged.
- [ ] An error in a view shows in the container's log, with no personal data in it.
**Tests:** `test_a_job_sent_twice_works_once`

### FND-8 · The site is online
`M` · Claude-led · after FND-7 · needs A1, A2 · branch `ci/fnd-8-first-deploy`
**Learn:** DNS, HTTPS certificates, and deploys you can take back.
**Build:** the server set up by a short script; a deploy workflow: merge to `main` → images → server pulls → migrate → start → smoke test → go back if it fails; `docs/runbooks/deploy.md`; security headers from Caddy; access logs without query strings, headers or full IPs.
**Watch out:** the server costs money: Jack rents it. Claude never types a server password or key into the chat or a file in the repo. The admin's login has no limit on guesses before OWN-1: until then Caddy refuses `/admin`, and nobody makes an admin on the server.
**Done when:**
- [ ] The address opens over HTTPS on a phone, in Swahili.
- [ ] A merge updates it with no manual step; a broken build leaves the old one running.
- [ ] A search of the logs finds no query string.
