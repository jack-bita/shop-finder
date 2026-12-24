"""test_check_commit_message.py — proves the commit hook lets through exactly the messages CLAUDE.md allows.

Run:  python3 -m unittest discover -s scripts     (standard library only)
"""

from __future__ import annotations

import io
import sys
import tempfile
import unittest
from contextlib import redirect_stderr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_commit_message as ccm  # noqa: E402  (the import needs the path line above)

GOOD = "feat(listings): an old price is labelled\n\nWhy: a wrong price costs a journey (R14).\n"
SCISSORS = "# ------------------------ >8 ------------------------"


class GoodMessageTest(unittest.TestCase):
    def assert_passes(self, message: str, merging: bool = False) -> None:
        self.assertEqual(ccm.problems(message, merging), [], message)

    def test_every_type_passes(self) -> None:
        for type_ in ("feat", "fix", "test", "refactor", "docs", "chore", "ci", "build", "perf"):
            self.assert_passes(f"{type_}: do one thing\n\nWhy: it is needed now.\n")

    def test_scope_and_extra_body_lines_pass(self) -> None:
        self.assert_passes(GOOD)
        self.assert_passes("fix(search): keep the area\n\nIt was lost on back.\n\nWhy: R19.\n")

    def test_what_git_adds_to_the_message_is_ignored(self) -> None:
        self.assert_passes(GOOD + "# On branch x\n")
        self.assert_passes(GOOD + SCISSORS + "\n+not: a subject\n")
        self.assert_passes(GOOD.replace("\n", "\r\n"))

    def test_gits_own_merge_message_passes_only_during_a_merge(self) -> None:
        message = "Merge remote-tracking branch 'origin/main' into feat/cat-3-listings\n"
        self.assert_passes(message, merging=True)
        self.assertTrue(ccm.problems(message))


class RefusedMessageTest(unittest.TestCase):
    def assert_refused(self, message: str, expected_words: str) -> None:
        self.assertIn(expected_words, " ".join(ccm.problems(message)), message)

    def test_a_missing_or_empty_why_is_refused(self) -> None:
        self.assert_refused("chore: try\n", "Why:")
        self.assert_refused("chore: try\n\nWhy:   \n", "Why:")
        self.assert_refused("chore: try\n\n" + SCISSORS + "\nWhy: x\n", "Why:")

    def test_a_subject_of_another_shape_is_refused(self) -> None:
        for subject in ("update stuff", "feature: add login", "ci:checks", "feat(Search): x", "ci: "):
            self.assert_refused(f"{subject}\n\nWhy: it changed.\n", "type")

    def test_a_missing_blank_line_is_refused(self) -> None:
        self.assert_refused("ci: checks\nWhy: tested.\n", "blank line")

    def test_an_empty_message_is_refused(self) -> None:
        self.assert_refused("# only a comment\n\n", "empty")


class MainTest(unittest.TestCase):
    def test_exit_codes_and_explanation(self) -> None:
        for message, code in ((GOOD, 0), ("update stuff\n", 1)):
            with tempfile.TemporaryDirectory() as folder:
                path = Path(folder) / "COMMIT_EDITMSG"
                path.write_text(message, encoding="utf-8")
                err = io.StringIO()
                with redirect_stderr(err):
                    self.assertEqual(ccm.main([str(path)]), code)
                self.assertEqual("Why:" in err.getvalue(), code == 1)


if __name__ == "__main__":
    unittest.main()
