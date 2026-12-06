"""A/B tests on the public website (VAQARD_FEATURES=experiments), as Invaq ran them, without a third-party service.

The site gives each visitor a random id kept in the browser (no cookie) and picks a variant from it, so a visitor
always sees the same one. It reports one "view" and at most one "convert" per visitor and experiment. Browsers that
send Global Privacy Control or Do Not Track are never counted. Nothing personal is stored: the visitor id is random,
and the IP is used only, hashed, for an abuse cap.
"""

import math
import re
from datetime import datetime, timezone
from typing import Annotated, Literal

from fastapi import Depends, FastAPI, Request, Response
from pydantic import BaseModel, Field

from .auth import User
from .quota import client_ip

MAX_EXPERIMENTS = 20
MIN_VIEWS = 100   # per variant, before a winner is named
ALPHA = 0.05
EXPERIMENT = re.compile(r"[a-z][a-z0-9_]{1,39}")
VISITOR = re.compile(r"[0-9a-f]{16,64}")

SCHEMA = """
CREATE TABLE IF NOT EXISTS exp_events (
    day TEXT NOT NULL, experiment TEXT NOT NULL, variant TEXT NOT NULL, visitor TEXT NOT NULL, kind TEXT NOT NULL,
    UNIQUE (experiment, visitor, kind)
);
"""


class ExpEvent(BaseModel):
    experiment: str = Field(max_length=40)
    variant: Literal["a", "b", "c", "d"]
    visitor: str = Field(max_length=64)
    kind: Literal["view", "convert"]


def two_proportion_p(conv_a: int, n_a: int, conv_b: int, n_b: int) -> float | None:
    """Two-sided p-value of a two-proportion z-test; None when it can't be computed yet."""
    if not n_a or not n_b:
        return None
    pooled = (conv_a + conv_b) / (n_a + n_b)
    se = math.sqrt(pooled * (1 - pooled) * (1 / n_a + 1 / n_b))
    if se == 0:
        return None
    z = (conv_b / n_b - conv_a / n_a) / se
    return math.erfc(abs(z) / math.sqrt(2))


def results(db) -> list[dict]:
    out = []
    for (exp,) in db.all("SELECT DISTINCT experiment FROM exp_events ORDER BY experiment"):
        rows = db.all("SELECT variant, SUM(kind = 'view') AS views, SUM(kind = 'convert') AS conversions"
                      " FROM exp_events WHERE experiment = ? GROUP BY variant ORDER BY variant", (exp,))
        variants = [{"variant": r["variant"], "views": r["views"], "conversions": r["conversions"],
                     "rate": round(r["conversions"] / r["views"], 4) if r["views"] else 0.0} for r in rows]
        base = next((v for v in variants if v["variant"] == "a"), None)
        winner = None
        for v in variants:
            v["p_value"] = None
            if base and v is not base:
                p = two_proportion_p(base["conversions"], base["views"], v["conversions"], v["views"])
                v["p_value"] = round(p, 4) if p is not None else None
                enough = min(base["views"], v["views"]) >= MIN_VIEWS
                if enough and p is not None and p < ALPHA and v["rate"] > base["rate"] and \
                        (winner is None or v["rate"] > winner["rate"]):
                    winner = v
        out.append({"experiment": exp, "variants": variants, "winner": winner["variant"] if winner else None,
                    "min_views": MIN_VIEWS, "alpha": ALPHA})
    return out


def register(app: FastAPI, ctx) -> None:
    db = ctx.db
    with db.lock:
        db.conn.executescript(SCHEMA)

    @app.post("/api/x/event", status_code=204)
    def record(body: ExpEvent, request: Request):
        """Public (the website has no session). Bad input and over-cap calls are dropped without detail."""
        ok = EXPERIMENT.fullmatch(body.experiment) and VISITOR.fullmatch(body.visitor)
        if ok and ctx.quota.hit("exp", f"ip:{client_ip(request)}", 300, 86400):
            day = datetime.now(timezone.utc).date().isoformat()
            with db.tx() as c:
                known = c.execute("SELECT 1 FROM exp_events WHERE experiment = ? LIMIT 1", (body.experiment,)).fetchone()
                count = c.execute("SELECT COUNT(DISTINCT experiment) FROM exp_events").fetchone()[0]
                if known or count < MAX_EXPERIMENTS:
                    # A conversion counts only for a visitor who saw that same variant.
                    seen = body.kind == "view" or c.execute(
                        "SELECT 1 FROM exp_events WHERE experiment = ? AND visitor = ? AND kind = 'view' AND variant = ?",
                        (body.experiment, body.visitor, body.variant)).fetchone()
                    if seen:
                        c.execute("INSERT OR IGNORE INTO exp_events VALUES (?,?,?,?,?)",
                                  (day, body.experiment, body.variant, body.visitor, body.kind))
        return Response(status_code=204)

    @app.get("/api/experiments")
    def list_results(user: Annotated[User, Depends(ctx.require("admin.manage"))]):
        return results(db)
