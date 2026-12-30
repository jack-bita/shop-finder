"""Accounts in the Django admin: to look, not to change.

People sign up themselves (OWN-1), and `createsuperuser` makes the admins. An admin who could set a password
could log in as that person.
"""

from typing import TYPE_CHECKING

from django.contrib import admin
from django.contrib.auth.models import Group
from django.http import HttpRequest

from apps.accounts.models import Account

# The type checker wants to know which model; Django's class can't be asked that while it runs.
if TYPE_CHECKING:
    AccountModelAdmin = admin.ModelAdmin[Account]
else:
    AccountModelAdmin = admin.ModelAdmin

# Django puts its groups in the admin. They give permissions, and our account has only `is_admin`.
admin.site.unregister(Group)


@admin.register(Account)
class AccountAdmin(AccountModelAdmin):
    # Named one by one: without this list the page would show the scrambled password too.
    fields = ["email", "language", "is_admin", "last_login", "created_at"]
    list_display = ["email", "language", "is_admin", "last_login", "created_at"]
    search_fields = ["email"]
    ordering = ["-created_at"]

    def has_add_permission(self, request: HttpRequest) -> bool:
        return False

    def has_change_permission(self, request: HttpRequest, obj: Account | None = None) -> bool:
        return False

    def has_delete_permission(self, request: HttpRequest, obj: Account | None = None) -> bool:
        return False
