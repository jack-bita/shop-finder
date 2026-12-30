"""The one place that says what time it is, and which day it is in Tanzania.

Nothing else asks the computer: a test can stop this clock (`set_clock`), but not `datetime.now()`.
"""

from datetime import date, datetime
from zoneinfo import ZoneInfo

from django.utils import timezone

TANZANIA = ZoneInfo("Africa/Dar_es_Salaam")


def now() -> datetime:
    """This moment, in UTC: what the database keeps."""
    return timezone.now()


def today() -> date:
    """The day on a calendar in Tanzania. From midnight to 03:00 there, UTC is still on the day before."""
    return now().astimezone(TANZANIA).date()
