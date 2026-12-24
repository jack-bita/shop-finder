---
paths:
  - "deploy/**"
  - ".github/**"
  - "**/Dockerfile"
  - "compose*.yml"
  - "Makefile"
---

# Deploys, CI and the server (ADR-0017)

- The site never shares a server with MPC, the shop system: the demo must not slow down or break a real shop's work.
- The server is x86 (amd64): the official PostGIS image has no ARM build.
- One Compose file runs everything: Caddy, frontend, backend, worker, beat, PostgreSQL, Redis. Only Caddy's ports are open to the internet.
- Pin image versions and pin GitHub Actions to a commit. Containers never run as root. Every container has a memory limit and a health check.
- Secrets live in the root-only `.env` on the server and in GitHub secrets: never in files, logs, images or workflow output.
- A deploy runs the migrations, starts the new containers, then smoke-tests the live address. A failed smoke test goes back to the previous image.
- Caddy's access log leaves out query strings, request headers and full IP addresses (ADR-0013).
- `make check` runs exactly what CI runs. A check is added to the Makefile first, then CI calls it.
- A backup only counts once a restore has been tested.
- Any step that costs money, or changes the live server by hand, waits for Jack's yes.
