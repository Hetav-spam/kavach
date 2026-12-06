"""Background worker: fleet tick every minute (provisioning, wake/sleep, metering) and the lifecycle job hourly
(it is idempotent, so hourly just means reminders go out within the hour). Run: python -m control.worker
"""
from __future__ import annotations

import logging
import signal
import time

from . import autopay, backups, lifecycle
from .bootstrap import build
from .fleet import Fleet

log = logging.getLogger("control.worker")
TICK, LIFECYCLE_EVERY = 60, 3600


def main() -> None:
    c = build("worker")
    fleet = Fleet(c.engine, c.s, c.cloud, c.signer, c.mailer)
    stop = {"now": False}
    signal.signal(signal.SIGTERM, lambda *_: stop.update(now=True))
    last_lifecycle = 0.0
    while not stop["now"]:
        t0 = time.monotonic()
        _safe("fleet tick", fleet.tick)
        if t0 - last_lifecycle >= LIFECYCLE_EVERY:  # each hourly job on its own: one failing must not skip the rest
            _safe("lifecycle", lifecycle.run, c.engine, c.s, c.cloud, c.signer, c.mailer)
            _safe("autopay sync", autopay.sync, c.engine, c.s, c.gw, c.mailer)
            _safe("backup housekeeping", backups.housekeeping, c.engine, c.s, c.cloud, c.mailer)
            last_lifecycle = t0
        time.sleep(max(1.0, TICK - (time.monotonic() - t0)))


def _safe(name: str, fn, *args) -> None:  # noqa: ANN001
    try:
        fn(*args)
    except Exception:  # noqa: BLE001 - never let one bad job stop the worker
        log.exception("%s failed", name)

if __name__ == "__main__":
    main()
