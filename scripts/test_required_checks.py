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
# per level.
JOB = re.compile(r"^  ([\w-]+):", re.M)
ON_PULL_REQUEST = re.compile(r"^  pull_request:", re.M)
# On a job, `name`, `strategy` and `uses` give the check another name than the job's id. `if` can skip
# the job, and GitHub counts a skipped check as passed.
JOB_TRAP = re.compile(r"^    (name|strategy|uses|if):", re.M)
# With `paths`, a pull request that touches other files starts no job, and its checks never arrive.
TRIGGER_TRAP = re.compile(r"^    (paths|paths-ignore):", re.M)


def split(workflow: Path) -> tuple[str, str]:
    """One workflow file in two parts: when it runs, and its jobs."""
    before, _, after = workflow.read_text(encoding="utf-8").partition("\njobs:\n")
    return before, after


def jobs(workflow: Path) -> set[str]:
    """The ids of the jobs in one workflow file."""
    return set(JOB.findall(split(workflow)[1]))


def on_pull_request() -> list[Path]:
    """The workflows that run on a pull request."""
    return [path for path in sorted((GITHUB / "workflows").glob("*.yml")) if ON_PULL_REQUEST.search(split(path)[0])]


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
        produced = {job for workflow in on_pull_request() for job in jobs(workflow)}
        self.assertTrue(required_checks(), "main.json requires no check at all")
        self.assertEqual(required_checks() - produced, set(), "required, but no job on a pull request has this name")

    def test_every_ci_job_is_required(self) -> None:
        # Only ci.yml: a workflow that deploys is not a check.
        ci = jobs(GITHUB / "workflows/ci.yml")
        self.assertTrue(ci, "no job found in ci.yml")
        self.assertEqual(ci - required_checks(), set(), "a job in ci.yml that main.json doesn't require")

    def test_every_check_arrives_under_its_jobs_name(self) -> None:
        for workflow in on_pull_request():
            when, its_jobs = split(workflow)
            with self.subTest(workflow=workflow.name):
                self.assertEqual(TRIGGER_TRAP.findall(when), [], "the workflow must run on every pull request")
                self.assertEqual(JOB_TRAP.findall(its_jobs), [], "a job must not rename or skip its check")


if __name__ == "__main__":
    unittest.main()
