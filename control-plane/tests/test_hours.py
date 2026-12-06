from __future__ import annotations

from datetime import timedelta

import pytest

from control import hours
from helpers import mon


def test_limits():
    with pytest.raises(ValueError, match="12 hours"):
        hours.validate({"days": [0], "start": "08:00", "end": "21:00", "tz": "Asia/Kolkata"})
    with pytest.raises(ValueError, match="6 working days"):
        hours.validate({"days": list(range(7)), "start": "09:00", "end": "18:00", "tz": "Asia/Kolkata"})
    with pytest.raises(ValueError):
        hours.validate({"days": [0], "start": "18:00", "end": "09:00", "tz": "Asia/Kolkata"})
    ok = hours.validate({"days": ["4", "0"], "start": "9:00", "end": "18:30", "tz": "Asia/Kolkata",
                         "holidays": ["2027-01-26"]})
    assert ok["days"] == [0, 4] and ok["start"] == "09:00"


def test_windows_holidays_and_warmup():
    oh = hours.validate({**hours.DEFAULT, "holidays": [mon(1).date().isoformat()]})
    assert hours.in_hours(oh, mon(0, 9, 0)) and not hours.in_hours(oh, mon(0, 8, 50))
    assert hours.in_hours(oh, mon(0, 8, 50), warmup=True)
    assert not hours.in_hours(oh, mon(1, 11))   # holiday
    assert not hours.in_hours(oh, mon(6, 11))   # Sunday
    assert hours.next_open(oh, mon(0, 20)) == mon(2, 9)  # skips the holiday
    assert hours.describe(oh) == "Mon–Sat, 09:00–19:00"


def test_change_lock():
    t = mon(0)
    assert hours.can_change(t, None, False, t + timedelta(hours=2)) == (True, "", True)
    ok, why, _ = hours.can_change(t, t + timedelta(hours=3), True, t + timedelta(days=5))
    assert not ok and "can next be changed" in why
    assert hours.can_change(t, t + timedelta(hours=3), True, t + timedelta(days=31))[0]
