"""Switches on the PostgreSQL extensions the site needs, so a new server gets them without anyone typing SQL.

It lives in core, the lowest layer. An app whose table or index uses one of them names this migration in its
`dependencies`, and then it always runs first.
"""

from django.contrib.postgres.operations import CreateExtension
from django.db import migrations


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        # Points on the map, and distances in metres (ADR-0005).
        CreateExtension("postgis"),
        # Finds similar words quickly, through an index (R18, ADR-0004).
        CreateExtension("pg_trgm"),
        # levenshtein(): how many letters to change from one word to another (R18).
        CreateExtension("fuzzystrmatch"),
    ]
