"""Does each thing the backend depends on answer? The health route tells Compose, the deploy and the outside check."""

import logging
from collections.abc import Callable

import redis
from django.core.cache import cache
from django.db import Error as DatabaseError
from django.db import connection

logger = logging.getLogger(__name__)


def _ask_the_database() -> None:
    with connection.cursor() as cursor:
        cursor.execute("SELECT 1")


def _ask_redis() -> None:
    # Through the cache, as the pages do: a wrong setting shows here too.
    cache.get("health")


PARTS: dict[str, Callable[[], None]] = {"database": _ask_the_database, "redis": _ask_redis}


def parts_that_are_down() -> list[str]:
    """Asks every part, even after one failed: two broken parts should not be found one deploy apart."""
    down = []
    for name, ask in PARTS.items():
        try:
            ask()
        except (DatabaseError, redis.RedisError) as error:
            # The reason goes to our log only: it holds an address, and the answer is public.
            logger.warning("Health: %s is down: %s", name, error)
            down.append(name)
    return down
