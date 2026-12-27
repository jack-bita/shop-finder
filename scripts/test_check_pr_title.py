"""test_check_pr_title.py — proves a pull request title follows the same subject rule as a commit.

Run:  python3 -m unittest discover -s scripts     (standard library only)
"""

from __future__ import annotations

import io
import sys
import unittest
from contextlib import redirect_stderr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_pr_title as cpt  # noqa: E402  (the import needs the path line above)


class TitleTest(unittest.TestCase):
    def test_conventional_titles_pass(self) -> None:
        for title in (
            "feat(search): a misspelled word finds its product",
            # Dependabot's shapes (.github/dependabot.yml): one package, a group, a tool only we use, an action.
            "build(deps): bump django from 6.1.4 to 6.1.5",
            "build(deps): bump the backend group in /backend with 3 updates",
            "build(deps-dev): bump vitest from 5.1.2 to 6.0.0 in /frontend",
            "ci(deps): bump the actions group with 2 updates",
        ):
            self.assertEqual(cpt.problems(title), [], title)

    def test_other_titles_are_refused(self) -> None:
        for title in ("update stuff", "Feat/cat 3 listings", ""):
            self.assertTrue(cpt.problems(title), title)

    def test_exit_codes(self) -> None:
        with redirect_stderr(io.StringIO()):
            self.assertEqual(cpt.main(["feat: x"]), 0)
            self.assertEqual(cpt.main(["update stuff"]), 1)


if __name__ == "__main__":
    unittest.main()
