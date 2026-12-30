"""The Django admin: who enters, what it shows of an account, and the names of its cookies."""

import pytest
from django.test import Client

from apps.accounts.models import Account
from apps.core.brand import brand_name

pytestmark = pytest.mark.django_db

PASSWORD = "maize-rain-hoe-47"


@pytest.fixture
def owner() -> Account:
    return Account.objects.create_user("juma@example.com", PASSWORD)


@pytest.fixture
def admin() -> Account:
    return Account.objects.create_superuser("admin@example.com", PASSWORD)


def test_only_an_admin_enters_the_admin(client: Client, owner: Account, admin: Account) -> None:
    # The right password is not enough.
    client.post("/admin/login/", {"username": owner.email, "password": PASSWORD})
    assert client.get("/admin/").status_code == 302

    # Logged in on the site already, as owners will be: still no.
    client.force_login(owner)
    assert client.get("/admin/").status_code == 302
    client.logout()
    # Behind the door too: Django asks these for each page.
    assert not owner.has_perm("accounts.view_account")
    assert not owner.has_module_perms("accounts")

    client.post("/admin/login/", {"username": admin.email.upper(), "password": PASSWORD})
    assert client.get("/admin/").status_code == 200


def test_the_admin_never_shows_a_password(client: Client, owner: Account, admin: Account) -> None:
    client.force_login(admin)
    for address in ("/admin/accounts/account/", f"/admin/accounts/account/{owner.id}/change/"):
        page = client.get(address)
        assert page.status_code == 200
        assert owner.email in page.text
        assert "argon2" not in page.text


def test_the_admin_only_looks_at_accounts(client: Client, owner: Account, admin: Account) -> None:
    client.force_login(admin)
    for change in ("add", f"{owner.id}/change", f"{owner.id}/delete"):
        answer = client.post(f"/admin/accounts/account/{change}/", {"email": "other@example.com", "is_admin": "on"})
        assert answer.status_code == 403
    owner.refresh_from_db()
    assert (owner.email, owner.is_admin) == ("juma@example.com", False)


def test_the_admin_shows_the_name_of_the_site_and_no_groups(client: Client, admin: Account) -> None:
    client.force_login(admin)
    page = client.get("/admin/")
    assert brand_name() in page.text
    # Groups give permissions, and our account has none: the page would promise something that does nothing.
    assert "/admin/auth/group/" not in page.text


def test_our_cookies_have_names_of_their_own(client: Client, admin: Account) -> None:
    client.get("/admin/login/")
    client.post("/admin/login/", {"username": admin.email, "password": PASSWORD})
    # The whole list: with Django's usual names, another project on this laptop would log us out.
    assert set(client.cookies) == {"shop_finder_csrf", "shop_finder_session"}
    # Scripts on a page can't read the login (ADR-0012).
    assert client.cookies["shop_finder_session"]["httponly"]
