"""The clock: the server counts in UTC, and a farmer's day starts three hours earlier."""

from collections.abc import Callable
from datetime import UTC, date, datetime

import pytest

from apps.core import clock


@pytest.mark.parametrize(
    ("moment", "day"),
    [
        # One minute before midnight in Tanzania, then half an hour after it. In UTC both are 30 December.
        (datetime(2026, 12, 30, 20, 59, tzinfo=UTC), date(2026, 12, 30)),
        (datetime(2026, 12, 30, 21, 30, tzinfo=UTC), date(2026, 12, 31)),
    ],
)
def test_today_is_the_day_in_tanzania(set_clock: Callable[[datetime], None], moment: datetime, day: date) -> None:
    set_clock(moment)
    assert clock.today() == day


def test_now_is_the_moment_in_utc(set_clock: Callable[[datetime], None]) -> None:
    moment = datetime(2026, 12, 30, 21, 30, tzinfo=UTC)
    set_clock(moment)
    assert clock.now() == moment
    # Two times can be equal in different zones, so ask for the zone too.
    assert clock.now().tzinfo == UTC
