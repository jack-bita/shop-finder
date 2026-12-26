"""The health route: it says whether the backend, the database and Redis work, and names the one that doesn't."""

import pytest
from django.db.utils import ConnectionHandler
from django.test import Client
from pytest_django import Settings

from config.stores import postgres, redis_cache

pytestmark = pytest.mark.django_db

# Nothing listens on port 1, so these two fail the way a stopped server does.
STOPPED_DATABASE = postgres(host="127.0.0.1", port="1", name="none", user="none", password="none")
STOPPED_REDIS = redis_cache("redis://127.0.0.1:1/0")


def test_health_returns_ok(client: Client) -> None:
    response = client.get("/api/v1/health/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "database": "ok", "redis": "ok"}


@pytest.mark.parametrize(
    ("down", "answer"),
    [
        (["database"], {"status": "down", "database": "down", "redis": "ok"}),
        (["redis"], {"status": "down", "database": "ok", "redis": "down"}),
        (["database", "redis"], {"status": "down", "database": "down", "redis": "down"}),
    ],
)
def test_health_names_a_part_that_is_down(
    client: Client, monkeypatch: pytest.MonkeyPatch, settings: Settings, down: list[str], answer: dict[str, str]
) -> None:
    if "database" in down:
        monkeypatch.setattr("apps.core.health.connection", ConnectionHandler(STOPPED_DATABASE)["default"])
    if "redis" in down:
        settings.CACHES = STOPPED_REDIS
    response = client.get("/api/v1/health/")
    assert response.status_code == 503
    # The whole answer: a stranger learns which part, and never its address or the error's text.
    assert response.json() == answer
