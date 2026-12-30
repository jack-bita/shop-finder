"""The account: an email, a password and a language. It has no username, because nobody here has one (ADR-0012)."""

from typing import Any

from django.contrib.auth.base_user import AbstractBaseUser, BaseUserManager
from django.db import models
from django.db.models.functions import Lower

from apps.core.languages import Language
from apps.core.models import BaseModel


class AccountManager(BaseUserManager["Account"]):
    """Makes accounts, and finds one at login. Both turn the email into small letters; a plain `.get()` doesn't."""

    @classmethod
    def normalize_email(cls, email: str | None) -> str:
        # Django's own version keeps the capitals before the @, so one person could have two accounts.
        return (email or "").strip().lower()

    def get_by_natural_key(self, username: str | None) -> Account:
        """Django's login and createsuperuser find a person through this."""
        return self.get(email=self.normalize_email(username))

    def create_user(self, email: str, password: str | None = None, **fields: Any) -> Account:
        """No password means nobody can log in with one, until it is set."""
        email = self.normalize_email(email)
        if not email:
            raise ValueError("An account needs an email.")
        account = self.model(email=email, **fields)
        account.set_password(password)
        account.save(using=self._db)
        return account

    def create_superuser(self, email: str, password: str | None = None, **fields: Any) -> Account:
        """Django's `createsuperuser` command calls this by name. Here it makes an admin."""
        return self.create_user(email, password, **{**fields, "is_admin": True})


class Account(BaseModel, AbstractBaseUser):
    email = models.EmailField(unique=True)
    language = models.CharField(max_length=2, choices=Language, default=Language.SWAHILI)
    # The door to the Django admin, and nothing else. What an owner may change comes from shop_member (R6).
    is_admin = models.BooleanField(default=False)

    objects = AccountManager()

    USERNAME_FIELD = "email"

    # Django's admin asks these three. We have no groups or single permissions: an admin may do everything there.

    @property
    def is_staff(self) -> bool:
        return self.is_admin

    def has_perm(self, perm: str, obj: models.Model | None = None) -> bool:
        return self.is_admin

    def has_module_perms(self, app_label: str) -> bool:
        return self.is_admin

    class Meta:
        constraints = [
            # With `unique` above: one person, one account, whatever the letter case. Two sign-ups in the same
            # second both pass a check in Python; only the database sees both.
            models.CheckConstraint(condition=models.Q(email=Lower("email")), name="account_email_is_lowercase"),
            models.CheckConstraint(condition=models.Q(language__in=Language.values), name="account_language_is_known"),
        ]
