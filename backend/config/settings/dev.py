"""Settings for a laptop. Never used on a server."""

from config.settings.base import *
from config.stores import laptop_postgres, laptop_redis_cache

DEBUG = True
# Not a secret: it protects nothing outside this laptop.
SECRET_KEY = "only-for-a-laptop"  # noqa: S105
ALLOWED_HOSTS = ["localhost", "127.0.0.1"]

DATABASES = laptop_postgres()
CACHES = laptop_redis_cache(database=0)
