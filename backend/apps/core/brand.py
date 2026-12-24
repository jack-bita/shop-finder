"""The site's name, read from shared/brand.json: the one file the backend and the website share for it."""

import json

from django.conf import settings


def brand_name() -> str:
    """The name to show in emails and the admin. Never type it anywhere: it isn't final (CLAUDE.md)."""
    name: str = json.loads(settings.BRAND_FILE.read_text(encoding="utf-8"))["name"]
    return name
