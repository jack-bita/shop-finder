"""Settings that are the same everywhere. dev, test and prod start from these and change a few lines.

There is no SECRET_KEY here, so an environment that forgets its own can't start.
"""

from pathlib import Path

# backend/
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# Off unless an environment turns it on: a debug page shows our settings and code to a stranger.
DEBUG = False

# ADR-0012: Django's own login app stays out until FND-6 brings our account model. With no DATABASES
# either (FND-4 adds it), nobody can create Django's user table by accident.
INSTALLED_APPS: list[str] = []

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
