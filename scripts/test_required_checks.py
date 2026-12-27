"""test_required_checks.py — proves the checks GitHub requires and the jobs that produce them have the same names.

GitHub matches the two by name only. A required check that no job produces never arrives, so every
merge waits forever; a job that isn't required can be red while its pull request merges.
This compares the files. The ruleset on GitHub changes only when someone applies main.json to it.

Run:  python3 -m unittest discover -s scripts     (standard library only)
"""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

GITHUB = Path(__file__).resolve().parent.parent / ".github"

# Python can't read YAML without a package, so these lean on the layout of our workflows: two spaces
# per level. A job's own `name:` would replace its id as the check's name; our jobs have none.
JOB = re.compile(r"^  ([a-z][a-z0-9-]*):\s*$", re.M)
ON_PULL_REQUEST = re.compile(r"^  pull_request:", re.M)


def jobs(workflow: Path) -> set[str]:
    """The ids of the jobs in one workflow file."""
    return set(JOB.findall(workflow.read_text(encoding="utf-8").partition("\njobs:\n")[2]))


def required_checks() -> set[str]:
    """The names main.json tells GitHub to wait for."""
    ruleset = json.loads((GITHUB / "rulesets/main.json").read_text(encoding="utf-8"))
    return {
        check["context"]
        for rule in ruleset["rules"]
        if rule["type"] == "required_status_checks"
        for check in rule["parameters"]["required_status_checks"]
    }


class RequiredChecksTest(unittest.TestCase):
    def test_every_required_check_is_a_job(self) -> None:
        produced: set[str] = set()
        for workflow in (GITHUB / "workflows").glob("*.yml"):
            if ON_PULL_REQUEST.search(workflow.read_text(encoding="utf-8")):
                produced |= jobs(workflow)
        self.assertTrue(required_checks(), "main.json requires no check at all")
        self.assertEqual(required_checks() - produced, set(), "required, but no job on a pull request has this name")

    def test_every_ci_job_is_required(self) -> None:
        # Only ci.yml: a workflow that deploys is not a check.
        ci = jobs(GITHUB / "workflows/ci.yml")
        self.assertTrue(ci, "no job found in ci.yml")
        self.assertEqual(ci - required_checks(), set(), "a job in ci.yml that main.json doesn't require")


if __name__ == "__main__":
    unittest.main()
