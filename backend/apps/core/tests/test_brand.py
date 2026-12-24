"""The site's name: it isn't final, so it lives in one shared file and the code only reads it."""

import json
from pathlib import Path

from pytest_django import Settings

from apps.core.brand import brand_name

# backend/apps/core/tests/test_brand.py -> the top of the repo
SHARED_FILE = Path(__file__).resolve().parents[4] / "shared" / "brand.json"


def test_brand_name_comes_from_the_shared_file() -> None:
    assert brand_name() == json.loads(SHARED_FILE.read_text(encoding="utf-8"))["name"]


def test_brand_name_follows_a_change_in_the_file(settings: Settings, tmp_path: Path) -> None:
    # The test above would still pass with the name typed into the code. This one would not.
    settings.BRAND_FILE = tmp_path / "brand.json"
    settings.BRAND_FILE.write_text('{"name": "Another name"}', encoding="utf-8")
    assert brand_name() == "Another name"
