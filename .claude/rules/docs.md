---
paths:
  - "docs/**"
  - "README.md"
  - "CLAUDE.md"
  - ".claude/rules/**"
---

# Docs and decisions

- Plain English, short sentences. Define a term the first time. Show the rule with an example.
- **A doc says what is true now, not how it got there.** History lives in git and in the pull requests. No version notes inside a sentence.
- A card says what to build. What was built, found and reviewed goes in the PR. If a card was wrong, correct the card.
- Limits, checked by `make check`: CLAUDE.md 200 lines, a rule file 80, a card 45. To add a rule to a full file, first drop or merge one.
- A rule earns its place if breaking it would cost something and the code alone doesn't show it.
- An accepted ADR is never rewritten. A changed decision is a new ADR from `docs/adr/template.md`; the old one gets `status: superseded` and a link, and the docs change in the same commit.
- A rule R1–R31 changes only with Jack's yes, and keeps its number.
- The site's name is not typed in docs: write "the site" (`shared/brand.json`).
- No real shops, phones, emails or secrets.
