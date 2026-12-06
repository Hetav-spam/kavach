"""Screenshot protection, server side (KAVACH_FEATURES=screen_protect). See docs/runbooks/native-apps.md.

The native apps protect the screen themselves (FLAG_SECURE on Android, the secure layer on iOS/iPadOS, capture
exclusion on Windows). The server does two things:
- tells the apps from a browser by the request Origin, so an admin can allow documents to open only in protected
  apps ("protected viewing"), and
- writes capture attempts the apps and the web app report (screenshot, recording, PrintScreen, print) to the audit log.

Each app has its own Origin, which a browser page can never send: Capacitor uses the reserved ".invalid" host, Tauri its
own scheme. A non-browser client (curl with a stolen token) can send any header, so this is a policy against viewing
in the browser, not a defence against someone who already holds a token: the role gate and audit log still apply.
"""
from __future__ import annotations

import time
from collections import defaultdict, deque

# Origin -> platform. "desktop" is macOS or Linux (same Tauri origin); the X-Kavach-Client header says which.
APP_ORIGINS = {
    "https://app.vaqard.invalid": "android",
    "capacitor://app.vaqard.invalid": "ios",
    "http://tauri.localhost": "windows",
    "https://tauri.localhost": "windows",
    "tauri://localhost": "desktop",
}
# Platforms with a real or strong capture block. macOS and Linux are best effort only.
STRONG = frozenset({"android", "ios", "windows"})

# Admin setting "protected_viewing": where documents may be viewed or downloaded.
MODES = {
    "anywhere": "Browser and apps",
    "apps": "Vaqard apps only (no browser)",
    "strong": "Android, iPhone/iPad and Windows apps only",
}
DEFAULT_MODE = "anywhere"

EVENTS = {
    "screenshot": "screenshot taken",
    "recording": "screen recording or mirroring started",
    "recorder": "screen recorder running",
    "print_key": "PrintScreen key pressed",
    "print": "print attempted",
}
_RATE = 20  # events per user per minute; more is noise (or someone flooding the audit log)
_recent: dict[str, deque[float]] = defaultdict(deque)


def client_platform(origin: str | None, client: str | None) -> str | None:
    """The protected app this request comes from, or None for a browser (or anything else)."""
    platform = APP_ORIGINS.get((origin or "").rstrip("/"))
    if platform == "desktop":
        return "macos" if (client or "").lower() == "macos" else "linux"
    return platform


def viewing_allowed(mode: str, platform: str | None) -> bool:
    if mode == "apps":
        return platform is not None
    if mode == "strong":
        return platform in STRONG
    return True


def refusal(mode: str) -> str:
    if mode == "strong":
        return "Your company allows documents to open only in the Vaqard app on Android, iPhone, iPad or Windows"
    return "Your company allows documents to open only in the Vaqard app, not in a browser"


def get_mode(db) -> str:
    row = db.one("SELECT value FROM app_settings WHERE key = 'protected_viewing'")
    return row["value"] if row and row["value"] in MODES else DEFAULT_MODE


def set_mode(db, mode: str) -> None:
    with db.tx() as c:
        c.execute("INSERT OR REPLACE INTO app_settings VALUES ('protected_viewing', ?)", (mode,))


def allow_event(username: str, now: float | None = None) -> bool:
    """Per-user rate limit for reported capture events."""
    now = time.monotonic() if now is None else now
    q = _recent[username]
    while q and now - q[0] > 60:
        q.popleft()
    if len(q) >= _RATE:
        return False
    q.append(now)
    return True


def event_detail(kind: str, platform: str | None, extra: str = "") -> str:
    where = platform or "browser"
    return f"{EVENTS[kind]} ({where})" + (f": {extra}" if extra else "")
