"""The account: one email is one person, whatever the letter case, and the database itself guards that."""

import getpass
import io

import pytest
from django.contrib.auth import authenticate
from django.core.management import CommandError, call_command
from django.db import IntegrityError

from apps.accounts.models import Account

pytestmark = pytest.mark.django_db

PASSWORD = "maize-rain-hoe-47"


def test_email_is_unique_whatever_the_case() -> None:
    Account.objects.create_user("Neema@example.com", PASSWORD)
    with pytest.raises(IntegrityError, match="email"):
        Account.objects.create_user("neema@example.com", PASSWORD)


def test_the_database_refuses_a_capital_letter() -> None:
    # Past the manager, as a script or a forgetful view would: the last guard is the table itself.
    with pytest.raises(IntegrityError, match="account_email_is_lowercase"):
        Account(email="Neema@example.com").save()


def test_the_database_refuses_an_unknown_language() -> None:
    with pytest.raises(IntegrityError, match="account_language_is_known"):
        Account.objects.create_user("neema@example.com", PASSWORD, language="xx")


def test_an_account_needs_an_email() -> None:
    with pytest.raises(ValueError, match="email"):
        Account.objects.create_user("  ", PASSWORD)


def test_login_works_whatever_the_case() -> None:
    account = Account.objects.create_user("Neema@example.com", PASSWORD)
    assert authenticate(username="NEEMA@EXAMPLE.COM", password=PASSWORD) == account
    assert authenticate(username="NEEMA@EXAMPLE.COM", password="not-the-password") is None


def test_ids_are_uuid7() -> None:
    first = Account.objects.create_user("neema@example.com", PASSWORD)
    second = Account.objects.create_user("juma@example.com", PASSWORD)
    assert (first.id.version, second.id.version) == (7, 7)
    # Why 7: it starts with the time, so new rows land at the end of the index.
    assert first.id < second.id


def test_a_new_account_reads_swahili_and_is_no_admin() -> None:
    account = Account.objects.create_user("neema@example.com", PASSWORD)
    assert account.language == "sw"
    assert account.is_admin is False


class Keyboard(io.StringIO):
    """createsuperuser asks its questions only when a person sits at the keyboard."""

    def isatty(self) -> bool:
        return True


def test_createsuperuser_asks_for_an_email(monkeypatch: pytest.MonkeyPatch) -> None:
    asked: list[str] = []
    answers = iter(["Neema@Example.com", "NEEMA@example.com"])

    def answer(question: str = "") -> str:
        asked.append(question)
        # After the second email it would ask again, forever: stop there.
        try:
            return next(answers)
        except StopIteration:
            raise KeyboardInterrupt from None

    monkeypatch.setattr("builtins.input", answer)
    monkeypatch.setattr(getpass, "getpass", lambda prompt="": PASSWORD)

    call_command("createsuperuser", stdin=Keyboard(), stdout=io.StringIO())
    assert asked == ["Email: "]
    assert Account.objects.get().email == "neema@example.com"
    assert Account.objects.get().is_admin is True

    # The same person in capitals is told so, before any password is asked.
    errors = io.StringIO()
    with pytest.raises((SystemExit, CommandError)):
        call_command("createsuperuser", stdin=Keyboard(), stdout=io.StringIO(), stderr=errors)
    assert "already taken" in errors.getvalue()
    assert Account.objects.count() == 1
