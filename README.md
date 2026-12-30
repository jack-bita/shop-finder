# Farm shop finder

A website where a farmer in Tanzania searches for a product or a shop, sees who nearby has it and at what price, and contacts the shop on WhatsApp. Swahili first, made for a phone on slow internet.

**Status:** in progress. The first page and the API run; search, prices and the map come next. Every shop and price here is invented.

| Read | For |
|---|---|
| [Product](docs/01-product.md) | What it does, and for whom |
| [Rules and tables](docs/02-rules-and-tables.md) | The 31 rules, with examples, and the data |
| [Architecture](docs/03-architecture.md) | How it is built |
| [Build plan](docs/04-build-plan.md) | Every task, in order |
| [Screens](docs/05-screens.md) | The look, and a [clickable prototype](docs/prototype/index.html) |
| [Decisions](docs/adr/README.md) | One short record for each big choice |
| [CLAUDE.md](CLAUDE.md) | How the code is written |

**Stack:** Django and DRF, PostgreSQL with PostGIS, Redis and Celery, Next.js and TypeScript, Docker Compose and Caddy.

## Run it locally

On Ubuntu, or Ubuntu inside Windows (WSL), you need [Docker](https://docs.docker.com/get-started/get-docker/), [uv](https://docs.astral.sh/uv/getting-started/installation/), [Node.js 24](https://nodejs.org/en/download), [pnpm](https://pnpm.io/installation) and two packages. GDAL is the map library Django uses for distances.

```sh
sudo apt install make gdal-bin
```

Then:

```sh
git clone https://github.com/jack-bita/shop-finder.git
cd shop-finder
make migrate
make dev
```

The first start downloads everything and takes a few minutes. When Next.js says `Ready`, open one of these. The first page is slow, because Next.js builds it at that moment.

| Address | What it shows |
|---|---|
| http://localhost:8090 | The site, in Swahili. English is at `/en` |
| http://localhost:8090/api/v1/health/ | Whether the API, the database and Redis work |
| http://localhost:8090/admin/ | The admin. Make yourself an account first, as below |
| http://localhost:8025 | Every email the site sends: on a laptop, none leaves it |

For the admin, an invented email is fine:

```sh
cd backend && uv run python manage.py createsuperuser
```

Ctrl+C stops Django and Next.js. `make down` stops the containers and keeps the data. `make check` runs every check, and `make` alone lists the commands. If a port is already taken, [.env.example](.env.example) says how to move it.

All rights reserved ([why](docs/adr/0019-all-rights-reserved-for-now.md)).
