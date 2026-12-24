# Start here

For Jack. This takes about 20 minutes. Delete this file in the first task, FND-1.

## 1. Put the files in a new repository

Choose a neutral name for the folder and the repo, such as `shop-finder`, because the site's name will change. On GitHub, create an **empty** repo: no README, no licence. Unzip the files into a folder of your own (in WSL, if you work there as in MPC), then in that folder:

```bash
git init -b main
make hooks          # each commit message now needs a type and a "Why:" line
make check          # should end with: the plan, rules, links and name are fine
git add .
git commit -m "docs: the rules, the plan and the decisions" \
           -m "Why: Claude and Jack work from the same rules from the first task."
git remote add origin git@github.com:<you>/<repo>.git
git push -u origin main
```

It needs only git, make and Python 3.10 or newer.

## 2. Turn on plan mode in VS Code

The VS Code extension **ignores** the plan mode set in a project's `.claude/settings.json`, and may start in auto mode instead. Set it once for yourself: open Settings, search for `claudeCode.initialPermissionMode`, and choose `plan`. If your window is connected to WSL, set it on the **Remote** tab, not the User tab. This helps in MPC too.

The rest of the project's settings do work in the extension: the allowed and refused commands, the guard, and the two commands `/start-task` and `/finish-task`. Commits and pushes ask you first, in auto mode too.

## 3. Check that Claude sees the rules

Open the folder in VS Code, trust it, and open Claude. Type `/`: `start-task` should be in the list.

## 4. Send the first message

```text
Read CLAUDE.md, docs/01-product.md and docs/04-build-plan.md. Don't write any code yet.

Then:
1. Tell me in simple words what we are building, and the rules you must never break.
2. Look at the decisions marked "default" in docs/adr/README.md. Tell me which one you would discuss with me first, and why.
3. Ask me for answers A1, A2 and A3 from the build plan, one at a time, with your recommendation.

After my answers, tell me the commands for the FND-1 branch, and I will type /start-task FND-1.
```

## Every task after that

1. A new conversation. `git switch main && git pull --ff-only && git switch -c <the card's branch>`
2. `/start-task <ID>`, read the plan, ask why, approve.
3. Build in small steps. Say yes to each commit, or say what to change.
4. `/finish-task`, push, open the pull request, merge when the checks are green.
