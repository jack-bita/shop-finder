"""The database and Redis: the tests use the real ones, the same kind as the server."""

import pytest
import redis
from django.conf import settings
from django.core.cache import cache
from django.db import connection

from config.stores import laptop_postgres, laptop_redis_cache


@pytest.mark.django_db
def test_the_database_is_postgresql_with_postgis() -> None:
    with connection.cursor() as cursor:
        cursor.execute("SELECT current_setting('server_version_num')::int / 10000, postgis_lib_version()")
        postgresql, postgis = cursor.fetchone()
    assert postgresql == 18
    assert postgis.startswith("3.7")


def test_the_cache_keeps_its_values_in_redis() -> None:
    cache.set("a-key-for-this-test", "a value", timeout=60)
    try:
        # Ask Redis itself: Django's in-memory cache would also give the value back.
        with redis.Redis.from_url(settings.CACHES["default"]["LOCATION"]) as server:
            assert server.exists(cache.make_key("a-key-for-this-test")) == 1
        assert cache.get("a-key-for-this-test") == "a value"
    finally:
        cache.delete("a-key-for-this-test")


def test_a_port_can_be_moved_on_a_laptop(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DB_PORT", "15434")
    monkeypatch.setenv("REDIS_PORT", "16380")
    assert laptop_postgres()["default"]["PORT"] == "15434"
    assert laptop_redis_cache(database=0)["default"]["LOCATION"] == "redis://127.0.0.1:16380/0"
