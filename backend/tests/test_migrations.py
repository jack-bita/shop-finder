"""The migrations describe the models: a forgotten one would break the next deploy, not this laptop."""

import pytest
from django.core.management import call_command


@pytest.mark.django_db
def test_every_model_change_has_a_migration() -> None:
    # It stops with an error when a model has a change that no migration makes.
    call_command("makemigrations", check=True, dry_run=True, verbosity=0)
