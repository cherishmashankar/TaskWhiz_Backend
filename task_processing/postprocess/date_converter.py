from datetime import datetime, timedelta
from zoneinfo import ZoneInfo
import dateparser


DEFAULT_REMINDER_HOUR = 9
DEFAULT_REMINDER_MINUTE = 0
DEFAULT_DUE_HOUR = 23
DEFAULT_DUE_MINUTE = 59


def to_epoch_millis(dt: datetime) -> int:
    return int(dt.timestamp() * 1000)


def parse_due_date(due_text: str | None, timezone: str = "Europe/Berlin") -> int | None:
    if not due_text:
        return None

    tz = ZoneInfo(timezone)

    parsed = dateparser.parse(
        due_text,
        settings={
            "TIMEZONE": timezone,
            "RETURN_AS_TIMEZONE_AWARE": True,
            "PREFER_DATES_FROM": "future",
        }
    )

    if not parsed:
        return None

    parsed = parsed.astimezone(tz)
    due_dt = parsed.replace(
        hour=DEFAULT_DUE_HOUR,
        minute=DEFAULT_DUE_MINUTE,
        second=0,
        microsecond=0
    )

    return to_epoch_millis(due_dt)


def parse_reminder_datetime(
    reminder_text: str | None,
    timezone: str = "Europe/Berlin"
) -> int | None:
    if not reminder_text:
        return None

    tz = ZoneInfo(timezone)
    now = datetime.now(tz)

    parsed = dateparser.parse(
        reminder_text,
        settings={
            "TIMEZONE": timezone,
            "RETURN_AS_TIMEZONE_AWARE": True,
            "PREFER_DATES_FROM": "future",
            "RELATIVE_BASE": now,
        }
    )

    if not parsed:
        return None

    parsed = parsed.astimezone(tz)

    has_time = any(char.isdigit() for char in reminder_text) and (
        "am" in reminder_text.lower()
        or "pm" in reminder_text.lower()
        or ":" in reminder_text
    )

    if not has_time:
        parsed = parsed.replace(
            hour=DEFAULT_REMINDER_HOUR,
            minute=DEFAULT_REMINDER_MINUTE,
            second=0,
            microsecond=0
        )

    if parsed < now:
        parsed = parsed + timedelta(days=1)

    return to_epoch_millis(parsed)