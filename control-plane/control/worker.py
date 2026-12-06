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
        try:
            fleet.tick()
            if t0 - last_lifecycle >= LIFECYCLE_EVERY:
                lifecycle.run(c.engine, c.s, c.cloud, c.signer, c.mailer)
                autopay.sync(c.engine, c.s, c.gw, c.mailer)
                backups.housekeeping(c.engine, c.s, c.cloud, c.mailer)
                last_lifecycle = t0
        except Exception:  # noqa: BLE001 - never let one bad tick stop the worker
            log.exception("worker tick failed")
        time.sleep(max(1.0, TICK - (time.monotonic() - t0)))


if __name__ == "__main__":
    main()
