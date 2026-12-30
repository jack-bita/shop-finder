"""The account table, ours from the first migration on: Django can't change it afterwards (ADR-0012)."""

import uuid

import django.db.models.functions.text
from django.db import migrations, models


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Account",
            fields=[
                ("password", models.CharField(max_length=128, verbose_name="password")),
                ("last_login", models.DateTimeField(blank=True, null=True, verbose_name="last login")),
                ("id", models.UUIDField(default=uuid.uuid7, editable=False, primary_key=True, serialize=False)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("email", models.EmailField(max_length=254, unique=True)),
                (
                    "language",
                    models.CharField(choices=[("sw", "Kiswahili"), ("en", "English")], default="sw", max_length=2),
                ),
                ("is_admin", models.BooleanField(default=False)),
            ],
            options={
                "constraints": [
                    models.CheckConstraint(
                        condition=models.Q(("email", django.db.models.functions.text.Lower("email"))),
                        name="account_email_is_lowercase",
                    ),
                    models.CheckConstraint(
                        condition=models.Q(("language__in", ["sw", "en"])), name="account_language_is_known"
                    ),
                ],
            },
        ),
    ]
