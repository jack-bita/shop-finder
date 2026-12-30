"""The database's extensions. pytest builds an empty database for every run, so `pg_trgm` and `fuzzystrmatch` can
only come from our migration. `postgis` would be there without it: Django adds that one before it migrates.
"""

import pytest
from django.db import connection

pytestmark = pytest.mark.django_db


def test_the_database_has_its_extensions() -> None:
    with connection.cursor() as cursor:
        cursor.execute("SELECT extname FROM pg_extension")
        names = {name for (name,) in cursor.fetchall()}
    assert {"postgis", "pg_trgm", "fuzzystrmatch"} <= names


def test_the_database_can_compare_two_spellings() -> None:
    # R18: "uria" is one letter away from "urea", and the two share some three-letter pieces.
    with connection.cursor() as cursor:
        cursor.execute("SELECT levenshtein('uria', 'urea'), similarity('uria', 'urea')")
        letters_to_change, likeness = cursor.fetchone()
    assert letters_to_change == 1
    assert 0 < likeness < 1
