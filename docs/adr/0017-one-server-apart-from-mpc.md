---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: medium
---

# ADR-0017 · One small server with Docker Compose, apart from MPC

## Context

The budget is small, and MPC runs a real shop.

## Decision

Everything runs on one x86 server with Docker Compose, on a subdomain of Jack's portfolio site. GitHub Actions builds the images, the server pulls them. It is never MPC's server.

## Consequences

- **Good:** One bill and one place to look; each part can move out later.
- **Cost:** If the server stops, all of it stops; a tested backup brings it back.

## Alternatives considered

- **A hosting platform with free parts:** little to run, but free databases expire and the workers cost extra.
- **MPC's server:** no extra bill, but a busy demo could slow a real shop.
