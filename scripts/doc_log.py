"""Keep every Markdown file time-stamped like a log (owner, 6 Dec 2026).

For each tracked .md file this writes, from git history:
  * a "Last updated" line under the first heading, and
  * a "Log" section at the end: one dated line per commit that changed the file, newest first.

Both live between marker comments, so the script can be re-run at any time and only rewrites its own lines.
Times are IST, like CHANGELOG.md and docs/chat-log.md. Run it before pushing a branch that changes docs:

    python scripts/doc_log.py            # rewrite the blocks
    python scripts/doc_log.py --check    # exit 1 if a block is out of date

A merge conflict inside a log block is resolved by taking either side and re-running the script.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Files that are already logs, are generated, or come from a vendor template.
SKIP = {
    "CHANGELOG.md",
    "docs/chat-log.md",
    "graphify-out/GRAPH_REPORT.md",
    "apps/mobile/ios/App/CapApp-SPM/README.md",
}

TOP_START, TOP_END = "<!-- doc-log:updated -->", "<!-- /doc-log:updated -->"
LOG_START, LOG_END = "<!-- doc-log:start -->", "<!-- /doc-log:end -->"
TOP_RE = re.compile(
    r"\n*" + re.escape(TOP_START) + r".*?" + re.escape(TOP_END) + r"\n*", re.DOTALL
)
LOG_RE = re.compile(
    r"\n*" + re.escape(LOG_START) + r".*?" + re.escape(LOG_END) + r"\n?", re.DOTALL
)
H1_RE = re.compile(r"^# .*$", re.MULTILINE)


def git(*args: str) -> str:
    env = {**os.environ, "TZ": "Asia/Kolkata"}
    return subprocess.run(
        ["git", *args], cwd=ROOT, env=env, check=True, capture_output=True, text=True
    ).stdout


def history(path: str) -> list[tuple[str, str]]:
    fmt = ("log", "--date=format-local:%Y-%m-%d %H:%M", "--format=%ad\t%s")
    # Merge commits only when a file arrived in one (e.g. added while resolving a conflict).
    out = git(*fmt, "--follow", "--no-merges", "--", path) or git(*fmt, "--", path)
    rows = []
    for line in out.splitlines():
        when, _, subject = line.partition("\t")
        subject = subject.replace("|", "/").strip()
        if not subject.startswith("Docs: refresh doc logs"):
            rows.append((when, subject))
    return rows


def render(text: str, rows: list[tuple[str, str]]) -> str:
    body = LOG_RE.sub("", TOP_RE.sub("\n\n", text).lstrip("\n")).rstrip("\n")
    if not rows:
        return body + "\n"
    top = f"{TOP_START}_Last updated {rows[0][0]} IST. Dated history in the Log at the end._{TOP_END}"
    h1 = H1_RE.search(body)
    if h1:
        body = body[: h1.end()] + "\n\n" + top + "\n\n" + body[h1.end() :].lstrip("\n")
    else:
        body = top + "\n\n" + body
    body = body.rstrip("\n")
    log = "\n".join(f"- {when} IST · {subject}" for when, subject in rows)
    return f"{body}\n\n{LOG_START}\n## Log\n\n{log}\n{LOG_END}\n"


def main() -> int:
    check = "--check" in sys.argv
    stale = []
    for path in git("ls-files", "*.md").splitlines():
        if path in SKIP or "node_modules" in path:
            continue
        file = ROOT / path
        text = file.read_text(encoding="utf-8")
        new = render(text, history(path))
        if new != text:
            stale.append(path)
            if not check:
                file.write_text(new, encoding="utf-8")
    if check and stale:
        print(
            "Doc logs out of date (run python scripts/doc_log.py):", *stale, sep="\n  "
        )
        return 1
    print(f"{len(stale)} file(s) {'stale' if check else 'updated'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
