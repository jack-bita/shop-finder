---
status: accepted
date: 2026-12-24
standing: decided
cost-to-change: high
---

# ADR-0012 · Our own account model from the first migration; sessions through allauth

## Context

Django can't change its user model after the first migration. Browsers need a login that scripts can't steal.

## Decision

`accounts.Account` with an email (unique, whatever the letter case) and no username is made in the first migration (FND-6); no database is migrated before. django-allauth handles signup, login, email confirmation and reset. The session is an HttpOnly cookie on the site's one address.

## Consequences

- **Good:** No token in the browser's storage, and tested password code.
- **Cost:** A CSRF token on each change.

## Alternatives considered

- **JWT in the browser:** a bad script could copy it, and it is hard to take back.
- **Django's own user model:** a username nobody here has.
