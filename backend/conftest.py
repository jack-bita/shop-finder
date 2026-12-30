"""What every backend test may ask for by name, in any app."""

from collections.abc import Callable
from datetime import datetime

import pytest


@pytest.fixture
def set_clock(monkeypatch: pytest.MonkeyPatch) -> Callable[[datetime], None]:
    """Stops the time at a moment the test chooses: `set_clock(datetime(2026, 12, 30, 21, 30, tzinfo=UTC))`."""

    def stop_at(moment: datetime) -> None:
        # Django's own clock, which core's clock asks: the dates Django fills in by itself stop too.
        monkeypatch.setattr("django.utils.timezone.now", lambda: moment)

    return stop_at
