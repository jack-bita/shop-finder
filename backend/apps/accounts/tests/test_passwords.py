"""Passwords: kept with Argon2, and the easiest ones to guess are refused."""

import pytest
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

from apps.accounts.models import Account


@pytest.mark.django_db
def test_a_password_is_kept_with_argon2() -> None:
    account = Account.objects.create_user("neema@example.com", "maize-rain-hoe-47")
    assert account.password.startswith("argon2$argon2id$")
    assert "maize" not in account.password


@pytest.mark.parametrize(
    ("password", "reason"),
    [
        ("password123", "password_too_common"),
        ("hoe-47", "password_too_short"),
        ("8302957146", "password_entirely_numeric"),
        ("neema.usariver", "password_too_similar"),
    ],
)
def test_an_easy_password_is_refused(password: str, reason: str) -> None:
    with pytest.raises(ValidationError) as refused:
        validate_password(password, Account(email="neema.usariver@example.com"))
    assert reason in [error.code for error in refused.value.error_list]


def test_a_good_password_is_accepted() -> None:
    validate_password("maize-rain-hoe-47", Account(email="neema.usariver@example.com"))
