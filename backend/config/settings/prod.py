"""Settings for the server. Everything secret or particular to it comes from environment variables."""

from config.env import required, required_list
from config.settings.base import *
from config.stores import postgres, redis_cache

SECRET_KEY = required("DJANGO_SECRET_KEY")
ALLOWED_HOSTS = required_list("DJANGO_ALLOWED_HOSTS")

DATABASES = postgres(
    host=required("DB_HOST"),
    port=required("DB_PORT"),
    name=required("DB_NAME"),
    user=required("DB_USER"),
    password=required("DB_PASSWORD"),
)
CACHES = redis_cache(required("REDIS_URL"))
