#!/usr/bin/env python3
"""check_docs.py — keeps the plan, the rules and the site's name honest. `make check` runs it.

What it checks, and why
-----------------------
1. Cards: every card in docs/cards/ is listed in docs/04-build-plan.md with the same title, and the
   other way round; what it comes "after" exists and comes earlier. A plan that points at nothing
   stops /start-task halfway.
2. Sizes: CLAUDE.md, the rule files and the cards stay short. Claude reads them in every
   conversation, so each extra line costs time and attention in all of them.
3. Links: a relative link in a Markdown file leads to a real file.
4. Decisions: every ADR is in the list in docs/adr/README.md.
5. The name: while shared/brand.json says it is a working name, it is typed nowhere else, so
   changing it stays a one-line change.

Standard library only, Python 3.10+. Tests: scripts/test_check_docs.py.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

MAX_CLAUDE_MD = 200
MAX_RULE_FILE = 80
MAX_CARD = 45

CARD = re.compile(r"^### ([A-Z]+-\d+) · (.+)$", re.M)
PLAN_LINE = re.compile(r"^- \[[ x]\] ([A-Z]+-\d+) · (.+?)(?: — .*)?$", re.M)
TASK_ID = re.compile(r"[A-Z]+-\d+")
LINK = re.compile(r"\]\(([^)\s]+)\)")

# The name's own file, and the prototype: a finished drawing nobody edits.
NAME_ALLOWED = ("shared/brand.json", "docs/prototype/")


def files(root: Path) -> list[str]:
    """Every file git tracks or would track, so node_modules and build output are left out."""
    out = subprocess.run(
        ["git", "-C", str(root), "ls-files", "-co", "--exclude-standard"],
        capture_output=True, text=True, check=True,
    ).stdout
    return sorted({line for line in out.splitlines() if (root / line).is_file()})


def check_cards(root: Path) -> list[str]:
    found: list[str] = []
    cards: dict[str, str] = {}  # id -> title, in build order
    for path in sorted((root / "docs/cards").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        starts = list(CARD.finditer(text))
        for i, match in enumerate(starts):
            task, title = match.groups()
            end = starts[i + 1].start() if i + 1 < len(starts) else len(text)
            body = text[match.start():end].strip()
            where = f"docs/cards/{path.name}: {task}"
            if task in cards:
                found.append(f"{where} appears twice.")
            if body.count("\n") + 1 > MAX_CARD:
                found.append(f"{where} is longer than {MAX_CARD} lines. Split it, or move what was built to the PR.")
            for part in ("branch `", "**Build:**", "**Done when:**"):
                if part not in body:
                    found.append(f"{where} has no {part.strip('`* ')!r} part, so it is not Ready.")
            after = re.search(r"· after ([^·\n]+)", body)
            for needed in TASK_ID.findall(after.group(1)) if after else []:
                if needed not in cards:
                    found.append(f"{where} comes after {needed}, which is not an earlier card.")
            cards[task] = title
    plan = dict(PLAN_LINE.findall((root / "docs/04-build-plan.md").read_text(encoding="utf-8")))
    for task in cards.keys() | plan.keys():
        if cards.get(task) != plan.get(task):
            found.append(f"{task}: docs/04-build-plan.md says {plan.get(task)!r}, its card says {cards.get(task)!r}.")
    return found


def check_sizes(root: Path) -> list[str]:
    limits = [(root / "CLAUDE.md", MAX_CLAUDE_MD)]
    limits += [(path, MAX_RULE_FILE) for path in sorted((root / ".claude/rules").glob("*.md"))]
    found = []
    for path, limit in limits:
        lines = len(path.read_text(encoding="utf-8").splitlines())
        if lines > limit:
            found.append(f"{path.relative_to(root)} has {lines} lines; the limit is {limit}. Keep rules, not history.")
    return found


def check_links(root: Path, names: list[str]) -> list[str]:
    found = []
    for name in names:
        if not name.endswith(".md"):
            continue
        for target in LINK.findall((root / name).read_text(encoding="utf-8")):
            if re.match(r"[a-z]+:|#", target) or "NNNN" in target:  # a web address, a heading, the template
                continue
            if not ((root / name).parent / target.split("#")[0]).exists():
                found.append(f"{name} links to {target}, which does not exist.")
    return found


def check_decisions(root: Path) -> list[str]:
    index = (root / "docs/adr/README.md").read_text(encoding="utf-8")
    return [
        f"docs/adr/{path.name} is missing from docs/adr/README.md."
        for path in sorted((root / "docs/adr").glob("[0-9]*.md"))
        if path.name not in index
    ]


def check_name(root: Path, names: list[str]) -> list[str]:
    brand = json.loads((root / "shared/brand.json").read_text(encoding="utf-8"))
    if not brand["is_working_name"]:  # the final name may be an everyday word, so stop looking for it
        return []
    word = brand["name"].lower()
    found = []
    for name in names:
        if name.startswith(NAME_ALLOWED):
            continue
        try:
            text = (root / name).read_text(encoding="utf-8")
        except UnicodeDecodeError:  # an image or another binary file
            continue
        if word in text.lower() or word in name.lower():
            found.append(f"{name} holds the working name. Read it from shared/brand.json, or write 'the site'.")
    return found


def problems(root: Path) -> list[str]:
    names = files(root)
    return (
        check_cards(root) + check_sizes(root) + check_links(root, names)
        + check_decisions(root) + check_name(root, names)
    )


def main() -> int:
    found = problems(Path(__file__).resolve().parent.parent)
    for problem in found:
        print(f"  - {problem}", file=sys.stderr)
    print("check_docs: " + (f"{len(found)} problem(s)." if found else "the plan, rules, links and name are fine."))
    return 1 if found else 0


if __name__ == "__main__":
    sys.exit(main())
