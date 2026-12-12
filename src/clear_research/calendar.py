"""Weekly source schedule; no acquisition or claim of publication time."""

from datetime import datetime, timedelta, timezone


def required_sources(origin: datetime):
    """Return the 380 daily dates and 112 weather-cycle/lead slots."""
    if (
        origin.tzinfo is None
        or origin.utcoffset() != timedelta(0)
        or origin.weekday() != 6
        or origin.time().replace(tzinfo=None) != datetime.min.time()
    ):
        raise ValueError("Expected Sunday 00:00 UTC")
    origin = origin.astimezone(timezone.utc)
    daily = [(origin - timedelta(days=381 - i)).date().isoformat() for i in range(380)]
    weather = [
        ((origin - timedelta(weeks=i)).isoformat(), lead)
        for i in range(4)
        for lead in range(30, 193, 6)
    ]
    return daily, weather
