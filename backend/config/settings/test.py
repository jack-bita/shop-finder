"""Settings for pytest: close to production. The database and Redis are the laptop's: `make services`."""

from config.settings.base import *
from config.stores import laptop_postgres, laptop_redis_cache

# Not a secret: it signs nothing that leaves a test.
SECRET_KEY = "only-for-tests"  # noqa: S105
# The host name Django's test client uses.
ALLOWED_HOSTS = ["testserver"]

# pytest makes a database of its own beside the laptop's, test_shops, and removes it afterwards.
DATABASES = laptop_postgres()
# 15, the last one: a test may empty its cache, and must never empty the laptop's.
CACHES = laptop_redis_cache(database=15)
# Emails stay in memory, where a test reads them from django.core.mail.outbox.
MAILERS = {"default": {"BACKEND": "django.core.mail.backends.locmem.EmailBackend"}}
