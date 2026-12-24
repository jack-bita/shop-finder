"""Reads what the server tells us through environment variables: secrets, and what differs per machine."""

import os

from django.core.exceptions import ImproperlyConfigured


def required(name: str) -> str:
    """The variable's value. Missing or empty stops the start: a guessed value would hide the mistake."""
    value = os.environ.get(name, "").strip()
    if not value:
        raise ImproperlyConfigured(f"The environment variable {name} is missing or empty.")
    return value


def required_list(name: str) -> list[str]:
    """A list written with commas: `a.example.com, b.example.com`."""
    values = [part.strip() for part in required(name).split(",") if part.strip()]
    if not values:
        raise ImproperlyConfigured(f"The environment variable {name} holds only commas.")
    return values
