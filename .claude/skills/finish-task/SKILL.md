---
name: finish-task
description: Finish the current task — run every check, review the branch against its card and CLAUDE.md, help Jack write "What I learned", tick the card and draft the pull request. Only when Jack types /finish-task.
disable-model-invocation: true
---

# Finish the task on this branch

Branch: !`git branch --show-current`
Commits on this branch: !`git log --oneline main..HEAD`
Files changed: !`git diff --stat main...HEAD`

1. **Run `make check`.** If something fails, fix it first, each fix in its own commit with Jack's yes. While you fix, re-run only what failed; run the whole check once more at the end.
2. **Done list.** Go through *Done means* in `CLAUDE.md` and the card's *Done when*. Mark each item ✓ or ✗ with its evidence: a test name, or a command and its output. Never tick what you did not check.
3. **Fresh eyes.** Ask the `reviewer` subagent to review this branch. Fix every *Must fix*. For the rest, tell Jack plainly what is worth fixing now, and what can wait given the date.
4. **What I learned.** Ask Jack three short questions: *What was new to you? What surprised you? How would you explain the main idea in a job interview?* Turn the answers into 3–5 lines in Jack's own words. Don't add learning Jack didn't mention.
5. **Tick the card** in `docs/04-build-plan.md`, with the hours (ask Jack), and commit it on this branch: `docs: tick <ID>`. Keep what was built out of the card; it goes in the PR.
6. **Draft the PR.** The title has a commit subject's shape. The body follows `.github/pull_request_template.md`.
7. **Hand over.** Give Jack the commands to push, open the PR and merge. Don't do them unless Jack asks.
   `git push -u origin <branch>` · `gh pr create --web` · after green checks: `gh pr merge --squash --delete-branch`
8. **After the merge.** Check that `main` on the laptop and on GitHub show the same commit. Name the next card and anything it needs from Jack. Jack then types `/clear` and `/start-task <ID>`.
