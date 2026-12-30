"""The settings of each environment: production must refuse to start half-configured."""

import importlib
import sys
from types import ModuleType

import pytest
from django.core.exceptions import ImproperlyConfigured

DEV = "config.settings.dev"
PROD = "config.settings.prod"

# Everything production needs.
COMPLETE = {
    "DJANGO_SECRET_KEY": "a-key-for-this-test",
    "DJANGO_ALLOWED_HOSTS": "shops.example.com, www.example.com",
    "DB_HOST": "database.example.com",
    "DB_PORT": "5432",
    "DB_NAME": "a-database",
    "DB_USER": "a-user",
    "DB_PASSWORD": "a-password-for-this-test",
    "REDIS_URL": "redis://redis.example.com:6379/0",
}


@pytest.fixture(autouse=True)
def configured_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """A complete environment; each test takes away the one thing it is about."""
    for name, value in COMPLETE.items():
        monkeypatch.setenv(name, value)


def load(monkeypatch: pytest.MonkeyPatch, name: str) -> ModuleType:
    # Python runs a module once and remembers it. Forget it, so it reads this test's environment.
    monkeypatch.delitem(sys.modules, name, raising=False)
    return importlib.import_module(name)


def load_prod(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    return load(monkeypatch, PROD)


@pytest.mark.parametrize("name", COMPLETE)
def test_prod_refuses_to_start_when_a_variable_is_missing(monkeypatch: pytest.MonkeyPatch, name: str) -> None:
    monkeypatch.delenv(name)
    with pytest.raises(ImproperlyConfigured, match=name):
        load_prod(monkeypatch)


@pytest.mark.parametrize(
    ("name", "value"),
    [*((name, "") for name in COMPLETE), ("DJANGO_ALLOWED_HOSTS", " , ")],
)
def test_prod_refuses_to_start_when_a_variable_is_empty(monkeypatch: pytest.MonkeyPatch, name: str, value: str) -> None:
    monkeypatch.setenv(name, value)
    with pytest.raises(ImproperlyConfigured, match=name):
        load_prod(monkeypatch)


def test_prod_reads_its_environment_and_keeps_debug_off(monkeypatch: pytest.MonkeyPatch) -> None:
    prod = load_prod(monkeypatch)
    assert prod.SECRET_KEY == "a-key-for-this-test"
    assert prod.ALLOWED_HOSTS == ["shops.example.com", "www.example.com"]
    assert prod.DEBUG is False


def test_prod_reaches_the_database_and_redis_it_is_told_about(monkeypatch: pytest.MonkeyPatch) -> None:
    prod = load_prod(monkeypatch)
    database = prod.DATABASES["default"]
    assert (database["HOST"], database["PORT"], database["NAME"]) == ("database.example.com", "5432", "a-database")
    assert (database["USER"], database["PASSWORD"]) == ("a-user", "a-password-for-this-test")
    assert prod.CACHES["default"]["LOCATION"] == "redis://redis.example.com:6379/0"


def test_a_laptop_sends_every_email_to_mailpit(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SMTP_PORT", "11025")
    # The whole setting: a second mailer would be a way out to real people.
    assert load(monkeypatch, DEV).MAILERS == {"default": {"OPTIONS": {"host": "127.0.0.1", "port": 11025}}}


def test_prod_has_no_mailer_until_one_is_chosen(monkeypatch: pytest.MonkeyPatch) -> None:
    assert load_prod(monkeypatch).MAILERS == {}


def test_prod_sends_the_login_cookie_only_over_https(monkeypatch: pytest.MonkeyPatch) -> None:
    prod = load_prod(monkeypatch)
    assert prod.SESSION_COOKIE_SECURE is True
    assert prod.CSRF_COOKIE_SECURE is True
