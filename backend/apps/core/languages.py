"""The languages of the site. The website lists the same two in frontend/src/i18n/routing.ts."""

from django.db import models


class Language(models.TextChoices):
    # Swahili first: it is the language of a first visit (R29).
    SWAHILI = "sw", "Kiswahili"
    ENGLISH = "en", "English"
