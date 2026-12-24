---
paths:
  - "backend/**/migrations/**"
---

# Migrations

- Read every generated migration line by line before committing it, and explain it to Jack in one sentence.
- A migration on `main` is never edited; write a new one. (The guard hook refuses the edit.)
- No `migrate` on any database before FND-6, the custom account, is merged (ADR-0012). (The guard hook refuses it.)
- The extensions `postgis`, `pg_trgm` and `fuzzystrmatch` are made in the first migration that needs them, before any table that uses them.
- Rules the database can enforce go into the migration, each with a name we choose: check constraints, partial unique indexes, exclusion constraints, `PROTECT` foreign keys.
- `listing_change` carries a trigger that refuses UPDATE and DELETE, with two named exceptions: filling an empty `alerts_checked_at`, and deleting the rows of a trial copy (ADR-0008).
- `shop.location` has a GiST index; `search_name`'s cleaned text has a trigram GIN index.
- A change the running site still relies on goes "add the new → move over → remove the old", across two deploys.
- Categories and areas are data: the demo seed writes them, not a migration.
- `makemigrations --check` must be clean before the PR.
