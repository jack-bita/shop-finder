"""Settings that are the same everywhere. dev, test and prod start from these and change a few lines.

There is no SECRET_KEY, database or cache here: each environment names its own, so one that forgets can't
quietly use another's.
"""

from pathlib import Path
from typing import Any

# backend/
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# The site's name. It sits outside backend/ because the website reads the same file.
BRAND_FILE = BASE_DIR.parent / "shared" / "brand.json"

# Off unless an environment turns it on: a debug page shows our settings and code to a stranger.
DEBUG = False

# ADR-0012: Django's own login app stays out until FND-6 brings our account model, so nobody can create
# Django's user table by accident.
INSTALLED_APPS = [
    "rest_framework",
    # Ours, from the lowest layer to the highest (ADR-0002).
    "apps.core",
    "apps.accounts",
    "apps.shops",
    "apps.catalogue",
    "apps.listings",
    "apps.search",
    "apps.stats",
    "apps.alerts",
    "apps.trials",
    "apps.demo",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

# Times are kept in UTC. "Today" and "open now" use Tanzania's time, through the clock in core (FND-6).
USE_TZ = True
TIME_ZONE = "UTC"

# No way to send an email unless an environment names one. Sending then fails loudly, where Django's older
# settings would quietly try whatever mail server the machine has.
MAILERS: dict[str, dict[str, Any]] = {}

REST_FRAMEWORK = {
    # Closed by default: a route is public only when it says so, so a forgotten line hides data
    # instead of leaking it (R5, R6).
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    # Nobody can log in before our account model exists (FND-6), so DRF must not look for Django's own.
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "UNAUTHENTICATED_USER": None,
    # JSON in, JSON out. DRF's web pages for trying the API need the login app and templates.
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "DEFAULT_PARSER_CLASSES": ["rest_framework.parsers.JSONParser"],
}
