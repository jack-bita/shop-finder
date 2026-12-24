"""The settings of each environment: production must refuse to start half-configured."""

import importlib
import sys
from types import ModuleType

import pytest
from django.core.exceptions import ImproperlyConfigured

PROD = "config.settings.prod"


@pytest.fixture(autouse=True)
def configured_environment(monkeypatch: pytest.MonkeyPatch) -> None:
    """Everything production needs; each test takes away the one thing it is about."""
    monkeypatch.setenv("DJANGO_SECRET_KEY", "a-key-for-this-test")
    monkeypatch.setenv("DJANGO_ALLOWED_HOSTS", "shops.example.com, www.example.com")


def load_prod(monkeypatch: pytest.MonkeyPatch) -> ModuleType:
    # Python runs a module once and remembers it. Forget it, so it reads this test's environment.
    monkeypatch.delitem(sys.modules, PROD, raising=False)
    return importlib.import_module(PROD)


def test_prod_refuses_to_start_without_a_secret_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("DJANGO_SECRET_KEY")
    with pytest.raises(ImproperlyConfigured, match="DJANGO_SECRET_KEY"):
        load_prod(monkeypatch)


def test_prod_refuses_an_empty_secret_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("DJANGO_SECRET_KEY", "")
    with pytest.raises(ImproperlyConfigured, match="DJANGO_SECRET_KEY"):
        load_prod(monkeypatch)


def test_prod_reads_its_environment_and_keeps_debug_off(monkeypatch: pytest.MonkeyPatch) -> None:
    prod = load_prod(monkeypatch)
    assert prod.SECRET_KEY == "a-key-for-this-test"
    assert prod.ALLOWED_HOSTS == ["shops.example.com", "www.example.com"]
    assert prod.DEBUG is False
