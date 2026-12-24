"""How Django reaches the two places it keeps things: PostgreSQL for good, Redis for a short time (ADR-0010).

Each environment says where they are. What must be the same everywhere is written once, here.
"""

import os
from typing import Any

from redis.backoff import NoBackoff
from redis.retry import Retry

# A page must fail quickly, not hang, when one of the two can't be reached.
SECONDS_TO_CONNECT = 2


def postgres(*, host: str, port: str, name: str, user: str, password: str) -> dict[str, dict[str, Any]]:
    """The value of Django's DATABASES."""
    return {
        "default": {
            # Django's PostgreSQL with map points and distances (ADR-0005). It needs the GDAL library installed.
            "ENGINE": "django.contrib.gis.db.backends.postgis",
            "HOST": host,
            "PORT": port,
            "NAME": name,
            "USER": user,
            "PASSWORD": password,
            "OPTIONS": {"connect_timeout": SECONDS_TO_CONNECT},
        }
    }


def redis_cache(url: str) -> dict[str, dict[str, Any]]:
    """The value of Django's CACHES."""
    return {
        "default": {
            "BACKEND": "django.core.cache.backends.redis.RedisCache",
            "LOCATION": url,
            "OPTIONS": {
                "socket_connect_timeout": SECONDS_TO_CONNECT,
                "socket_timeout": SECONDS_TO_CONNECT,
                # One more try at once heals a connection that Redis closed. The library's own habit is to
                # wait and try again for four seconds, and a visitor would wait with it.
                "retry": Retry(NoBackoff(), 1),
            },
        }
    }


# On a laptop: the containers of compose.dev.yml. The names, the password and the ports match that file.


def laptop_postgres() -> dict[str, dict[str, Any]]:
    port = os.environ.get("DB_PORT") or "5434"
    # Not a secret: the container answers only this laptop.
    return postgres(host="127.0.0.1", port=port, name="shops", user="shops", password="only-for-a-laptop")  # noqa: S106


def laptop_redis_cache(*, database: int) -> dict[str, dict[str, Any]]:
    """Redis numbers its databases; each use takes its own, so emptying one leaves the others alone."""
    port = os.environ.get("REDIS_PORT") or "6380"
    return redis_cache(f"redis://127.0.0.1:{port}/{database}")
