"""Office hours (production plan §3c): Starter, Basic and Business servers are awake during the company's office hours and
asleep outside them unless someone with after-hours access pays with credits.

Rules: up to 12 hours a day and 6 days a week; the server wakes 15 minutes before the start; a change is locked for
30 days, except one free correction within 24 hours of setup.
"""
from __future__ import annotations

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError

DAY_NAMES = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
WARMUP = timedelta(minutes=15)
LOCK = timedelta(days=30)
CORRECTION_WINDOW = timedelta(hours=24)
MAX_HOURS = 12
MAX_DAYS = 6
DEFAULT = {"days": [0, 1, 2, 3, 4, 5], "start": "09:00", "end": "19:00", "tz": "Asia/Kolkata", "holidays": []}


def _t(s: str) -> time:
    h, m = s.split(":")
    return time(int(h), int(m))


def validate(oh: dict) -> dict:
    """Returns a clean copy or raises ValueError with a sentence a customer can read."""
    try:
        days = sorted({int(d) for d in oh["days"]})
        start, end = _t(oh["start"]), _t(oh["end"])
        tz = str(oh.get("tz") or "Asia/Kolkata")
        ZoneInfo(tz)
        holidays = sorted({date.fromisoformat(str(h)).isoformat() for h in oh.get("holidays", [])})
    except (KeyError, ValueError, TypeError, ZoneInfoNotFoundError) as exc:
        raise ValueError("Office hours need working days, a start and end time (HH:MM) and a time zone") from exc
    if not days or any(d < 0 or d > 6 for d in days):
        raise ValueError("Pick at least one working day")
    if len(days) > MAX_DAYS:
        raise ValueError(f"Up to {MAX_DAYS} working days a week are included; choose Always on for 7 days")
    minutes = (end.hour * 60 + end.minute) - (start.hour * 60 + start.minute)
    if minutes <= 0:
        raise ValueError("Office hours must end after they start, on the same day")
    if minutes > MAX_HOURS * 60:
        raise ValueError(f"Up to {MAX_HOURS} hours a day are included; choose Always on for longer")
    if len(holidays) > 40:
        raise ValueError("Up to 40 holidays a year")
    return {"days": days, "start": start.strftime("%H:%M"), "end": end.strftime("%H:%M"), "tz": tz,
            "holidays": holidays}


def _window(oh: dict, day: date) -> tuple[datetime, datetime] | None:
    if day.weekday() not in oh["days"] or day.isoformat() in oh.get("holidays", []):
        return None
    tz = ZoneInfo(oh["tz"])
    return (datetime.combine(day, _t(oh["start"]), tz), datetime.combine(day, _t(oh["end"]), tz))


def in_hours(oh: dict, now: datetime, warmup: bool = False) -> bool:
    local = now.astimezone(ZoneInfo(oh["tz"]))
    w = _window(oh, local.date())
    if w is None:
        return False
    start = w[0] - WARMUP if warmup else w[0]
    return start <= now < w[1]


def next_open(oh: dict, now: datetime) -> datetime | None:
    local = now.astimezone(ZoneInfo(oh["tz"]))
    for i in range(0, 15):
        w = _window(oh, local.date() + timedelta(days=i))
        if w and w[1] > now:
            return max(w[0], now)
    return None


def describe(oh: dict) -> str:
    days = oh["days"]
    if days == list(range(days[0], days[-1] + 1)) and len(days) > 2:
        d = f"{DAY_NAMES[days[0]]}–{DAY_NAMES[days[-1]]}"
    else:
        d = ", ".join(DAY_NAMES[i] for i in days)
    return f"{d}, {oh['start']}–{oh['end']}"


def can_change(set_at: datetime, changed_at: datetime | None, corrected: bool, now: datetime) -> tuple[bool, str, bool]:
    """(allowed, reason if not, is_free_correction)."""
    if not corrected and changed_at is None and now - set_at <= CORRECTION_WINDOW:
        return True, "", True
    last = changed_at or set_at
    if now - last < LOCK:
        when = (last + LOCK).strftime("%-d %b %Y")
        return False, f"Office hours can next be changed on {when}", False
    return True, "", False
