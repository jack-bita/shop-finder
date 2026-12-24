---
name: start-task
description: Start one build-plan task from its card in docs/cards/ — check it is Ready, discuss it, plan it in small steps that each end in a commit, then create its branch. Only when Jack types /start-task <ID>.
argument-hint: <task ID, e.g. CAT-3>
disable-model-invocation: true
---

# Start task $ARGUMENTS

Current branch: !`git branch --show-current`
Uncommitted changes: !`git status --short`

Work through these steps in order. Explain each finding to Jack in one or two plain sentences.

1. **Find the card:** the heading `### $ARGUMENTS ·` in `docs/cards/`. Read that card, not the whole file. No card? Stop and offer to draft one.
2. **Check it is Ready:**
   - every card in **after** is ticked in `docs/04-build-plan.md` on `main`;
   - every answer in **needs** is filled in under *Answers needed* in that file, or Jack agrees a default now;
   - it fits one sitting (`S` 1–2 h, `M` 2–4 h).
   If one fails, say which and stop.
3. **Check the date.** Compare today with the stage's dates in `docs/04-build-plan.md`. If the stage is running late, say by how much and name what the cut order would drop. Jack decides.
4. **Check the starting point.** It is `main`, with no stray changes, and GitHub's newest commit (`git rev-parse main` and `git ls-remote origin refs/heads/main` show the same id). Already on the card's branch? The task was started before: say what is done and go on from there. Anything else, such as an old `main`: give Jack the exact commands and wait, because the card may have changed.
5. **Read what the card points to:** its rules (R…) in `docs/02-rules-and-tables.md`, its ADRs, its screens in `docs/05-screens.md`, and the `.claude/rules/` file for each area it touches.
6. **Discuss.** If you see a better way than the card's, or a question only Jack can answer, raise it now, with your recommendation.
7. **Jack-led cards:** give the 15-minute drill on the **Learn** line: a short explanation, one tiny example, two or three questions. Wait for the answers and correct them kindly before planning.
8. **Plan** in small steps. For each: what changes, which test proves it, and its commit (subject and `Why:` line). On Jack-led cards, mark the steps where Jack writes the code.
9. **End the plan** with the card's *Done when* list. Write no code until Jack approves the plan.
10. **Create the branch** once Jack approves, before the first change, with the name on the card. Tell Jack its name, then start the first step:
   `git switch main && git pull --ff-only && git switch -c <branch>`
