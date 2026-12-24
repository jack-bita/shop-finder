"""Settings for a laptop. Never used on a server."""

import os

from config.settings.base import *
from config.stores import laptop_postgres, laptop_redis_cache

DEBUG = True
# Not a secret: it protects nothing outside this laptop.
SECRET_KEY = "only-for-a-laptop"  # noqa: S105
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

DATABASES = laptop_postgres()
CACHES = laptop_redis_cache(database=0)

# Mailpit catches every email, whatever address it is for: open http://localhost:8025 to read it.
MAILERS = {"default": {"OPTIONS": {"host": "127.0.0.1", "port": int(os.environ.get("SMTP_PORT") or "1025")}}}
