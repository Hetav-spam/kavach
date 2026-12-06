"""In-app action tracking (KAVACH_FEATURES=analytics), the Invaq product-analytics idea kept on the company's server.

The web app sends screen views and named button presses. Stored per event: day, role, event name, screen and a
pseudonymous actor (HMAC of the username with a server secret), never a document, a search term, a name or an IP.
Admins see totals, active people per day, top actions and screens. Rows older than RETENTION_DAYS are deleted.
"""

import re
from datetime import datetime, timedelta, timezone
from typing import Annotated

from fastapi import Depends, FastAPI, Query, Response
from pydantic import BaseModel, Field

from .auth import User

RETENTION_DAYS = 180
DAILY_CAP = 3000  # events per person per day; the rest are dropped quietly
NAME = re.compile(r"[a-z][a-z0-9_.]{1,47}")
SCREEN = re.compile(r"[a-z0-9_-]{0,40}")

SCHEMA = """
CREATE TABLE IF NOT EXISTS usage_events (
    day TEXT NOT NULL, ts TEXT NOT NULL, actor TEXT NOT NULL, role TEXT NOT NULL, name TEXT NOT NULL,
    screen TEXT NOT NULL DEFAULT ''
);
CREATE INDEX IF NOT EXISTS idx_usage_day ON usage_events(day);
"""


class Event(BaseModel):
    name: str = Field(max_length=48)
    screen: str = Field(default="", max_length=40)


class EventBatch(BaseModel):
    events: list[Event] = Field(max_length=50)


def register(app: FastAPI, ctx) -> None:
    db = ctx.db
    with db.lock:
        db.conn.executescript(SCHEMA)

    @app.post("/api/events", status_code=204)
    def track(body: EventBatch, user: Annotated[User, Depends(ctx.current_user)]):
        now = datetime.now(timezone.utc)
        day, ts = now.date().isoformat(), now.isoformat(timespec="seconds")
        actor = ctx.quota.who(f"actor:{user.username}")
        rows = [(day, ts, actor, user.role, e.name, e.screen) for e in body.events
                if NAME.fullmatch(e.name) and SCREEN.fullmatch(e.screen)]
        with db.tx() as c:
            used = c.execute("SELECT COUNT(*) FROM usage_events WHERE day = ? AND actor = ?", (day, actor)).fetchone()[0]
            rows = rows[:max(0, DAILY_CAP - used)]
            c.executemany("INSERT INTO usage_events VALUES (?,?,?,?,?,?)", rows)
            if rows and not used:  # first event of the day for this person: a cheap moment to apply retention
                cutoff = (now - timedelta(days=RETENTION_DAYS)).date().isoformat()
                c.execute("DELETE FROM usage_events WHERE day < ?", (cutoff,))
        return Response(status_code=204)

    @app.get("/api/analytics/summary")
    def summary(user: Annotated[User, Depends(ctx.require("admin.manage"))],
                days: Annotated[int, Query(ge=1, le=RETENTION_DAYS)] = 30):
        since = (datetime.now(timezone.utc) - timedelta(days=days - 1)).date().isoformat()
        where = ("WHERE day >= ?", (since,))
        q = lambda sql: db.all(sql.format(w=where[0]), where[1])  # noqa: E731
        daily = q("SELECT day, COUNT(*) AS events, COUNT(DISTINCT actor) AS people FROM usage_events {w}"
                  " GROUP BY day ORDER BY day")
        total = db.one(f"SELECT COUNT(*) AS events, COUNT(DISTINCT actor) AS people FROM usage_events {where[0]}",
                       where[1])
        ctx.audit.record(user.username, user.role, "analytics_view", detail=f"usage summary, {days} days")
        return {
            "days": days,
            "events": total["events"],
            "people": total["people"],
            "daily": [dict(r) for r in daily],
            "top_actions": [dict(r) for r in q("SELECT name, COUNT(*) AS count, COUNT(DISTINCT actor) AS people"
                                                 " FROM usage_events {w} AND name NOT LIKE 'view.%'"
                                                 " GROUP BY name ORDER BY count DESC LIMIT 15")],
            "screens": [dict(r) for r in q("SELECT screen, COUNT(*) AS views, COUNT(DISTINCT actor) AS people"
                                             " FROM usage_events {w} AND name LIKE 'view.%'"
                                             " GROUP BY screen ORDER BY views DESC LIMIT 15")],
            "roles": [dict(r) for r in q("SELECT role, COUNT(*) AS events, COUNT(DISTINCT actor) AS people"
                                           " FROM usage_events {w} GROUP BY role ORDER BY events DESC")],
        }
