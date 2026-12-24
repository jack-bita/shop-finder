"""test_check_docs.py — breaks a small copy of the docs in each way, and proves check_docs.py sees it.

Run:  python3 -m unittest discover -s scripts     (standard library only)
"""

from __future__ import annotations

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import check_docs  # noqa: E402  (the import needs the path line above)

CARDS = """### CAT-1 · Shops
`M` · Jack-led · after nothing · branch `feat/cat-1`
**Build:** x
**Done when:**
- [ ] y

### CAT-2 · Prices
`M` · Jack-led · after CAT-1 · branch `feat/cat-2`
**Build:** x
**Done when:**
- [ ] y
"""


class CheckDocsTest(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.root = Path(self._tmp.name)
        subprocess.run(["git", "init", "-q", str(self.root)], check=True)
        self.write("CLAUDE.md", "See [plan](docs/04-build-plan.md).\n")
        self.write(".claude/rules/backend.md", "# Backend\n")
        self.write("docs/cards/1.md", CARDS)
        self.write("docs/04-build-plan.md", "- [x] CAT-1 · Shops\n- [ ] CAT-2 · Prices — 3 h\n")
        self.write("docs/adr/README.md", "[1](0001-a.md)\n")
        self.write("docs/adr/0001-a.md", "# A\n")
        self.write("shared/brand.json", '{"name": "Zubimax", "is_working_name": true}')

    def write(self, name: str, text: str) -> None:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")

    def assert_problem(self, words: str) -> None:
        self.assertIn(words, "\n".join(check_docs.problems(self.root)))

    def test_good_docs_pass(self) -> None:
        self.assertEqual(check_docs.problems(self.root), [])

    def test_a_card_after_a_missing_or_later_card(self) -> None:
        self.write("docs/cards/1.md", CARDS.replace("after nothing", "after CAT-2"))
        self.assert_problem("not an earlier card")

    def test_a_card_and_the_plan_disagree(self) -> None:
        self.write("docs/04-build-plan.md", "- [ ] CAT-1 · Shops\n- [ ] CAT-3 · Prices\n")
        self.assert_problem("CAT-2: ")
        self.assert_problem("CAT-3: ")

    def test_a_card_that_is_not_ready_or_too_long(self) -> None:
        self.write("docs/cards/1.md", CARDS.replace("**Done when:**", "") + "more\n" * 50)
        self.assert_problem("not Ready")
        self.assert_problem("longer than")

    def test_a_rule_file_that_grew(self) -> None:
        self.write(".claude/rules/backend.md", "- rule\n" * 81)
        self.assert_problem("81 lines")

    def test_a_broken_link(self) -> None:
        self.write("README.md", "[x](docs/none.md) [y](https://example.com)\n")
        self.assertEqual(len(check_docs.problems(self.root)), 1)

    def test_an_unlisted_decision(self) -> None:
        self.write("docs/adr/0002-b.md", "# B\n")
        self.assert_problem("0002-b.md is missing")

    def test_the_working_name_typed_somewhere(self) -> None:
        self.write("frontend/page.tsx", "<h1>zubimax</h1>")
        self.assert_problem("frontend/page.tsx holds the working name")
        self.write("shared/brand.json", '{"name": "Zubimax", "is_working_name": false}')
        self.assertEqual(check_docs.problems(self.root), [])


if __name__ == "__main__":
    unittest.main()
