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

INSTALLED_APPS = [
    # Django's login and its admin. Django's own user table is never made (AUTH_USER_MODEL below).
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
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

# ADR-0012: named before the first migration, because Django can't change it afterwards.
AUTH_USER_MODEL = "accounts.Account"

# Slow and hungry for memory on purpose, so stolen passwords are hard to guess. The only one in the list:
# no password was ever kept another way.
PASSWORD_HASHERS = ["django.contrib.auth.hashers.Argon2PasswordHasher"]
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": f"django.contrib.auth.password_validation.{name}"}
    for name in (
        "UserAttributeSimilarityValidator",  # too close to the person's own email
        "MinimumLengthValidator",  # 8 characters
        "CommonPasswordValidator",
        "NumericPasswordValidator",
    )
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

# Cookies ignore the port, so two projects on localhost share them. With Django's usual names, logging in to
# one would log the other out.
SESSION_COOKIE_NAME = "shop_finder_session"
CSRF_COOKIE_NAME = "shop_finder_csrf"

# Only the admin has pages here. The site's own pages are in frontend/.
TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]
# The admin's styles and scripts. Caddy sends this address to Django (deploy/Caddyfile.dev).
STATIC_URL = "/static/"

ROOT_URLCONF = "config.urls"
WSGI_APPLICATION = "config.wsgi.application"

# Times are kept in UTC. "Today" and "open now" use Tanzania's time, through apps/core/clock.py.
USE_TZ = True
TIME_ZONE = "UTC"

# No way to send an email unless an environment names one. Sending then fails loudly, where Django's older
# settings would quietly try whatever mail server the machine has.
MAILERS: dict[str, dict[str, Any]] = {}

REST_FRAMEWORK = {
    # Closed by default: a route is public only when it says so, so a forgotten line hides data
    # instead of leaking it (R5, R6).
    "DEFAULT_PERMISSION_CLASSES": ["rest_framework.permissions.IsAuthenticated"],
    # The API has no login yet: it comes with the owner's routes (OWN-1). Until then DRF looks for nobody.
    "DEFAULT_AUTHENTICATION_CLASSES": [],
    "UNAUTHENTICATED_USER": None,
    # JSON in, JSON out. DRF's web pages for trying the API would be one more thing open to strangers.
    "DEFAULT_RENDERER_CLASSES": ["rest_framework.renderers.JSONRenderer"],
    "DEFAULT_PARSER_CLASSES": ["rest_framework.parsers.JSONParser"],
}
