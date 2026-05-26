#!/usr/bin/env python3
"""Strip Wayback Machine injections and URL rewrites from mirrored HTML.

waybackpack downloads HTML with Wayback's playback toolbar JS/CSS injected
at the top of <head>, an archival-provenance comment at the bottom, and
every URL rewritten through /web/<timestamp>/. This script reverses all
three so the mirror is a clean local copy of the original gbbopen.org
pages, with all gbbopen.org-internal links resolved to relative paths
and external links restored to their original URLs.

Idempotent. Safe to re-run.
"""

import re
import sys
from pathlib import Path

MIRROR_DIR = Path(__file__).parent / "mirror"

# Wayback toolbar JS/CSS block injected at the top of <head>.
# Bounded between <head><script ...> and <!-- End Wayback Rewrite JS Include -->.
TOP_INJECTION = re.compile(
    r"<head>\s*<script[^<]*?(?:<[^>]+>[^<]*)*?<!-- End Wayback Rewrite JS Include -->\s*",
    re.DOTALL,
)

# Archival-provenance comment at the bottom of the file.
BOTTOM_ARCHIVED = re.compile(
    r"<!--\s*FILE ARCHIVED ON.*?-->\s*", re.DOTALL,
)

# Playback timings comment.
BOTTOM_TIMINGS = re.compile(
    r"<!--\s*playback timings \(ms\):.*?-->\s*", re.DOTALL,
)

# gbbopen.org self-references rewritten to /web/TS[suffix]/http://gbbopen.org/PATH.
# Strip the prefix entirely so the URL becomes a clean relative path.
SELF_REWRITE = re.compile(
    r"/web/\d+[a-z_]*/https?://(?:www\.)?gbbopen\.org/",
    re.IGNORECASE,
)

# External URLs rewritten to https://web.archive.org/web/TS[suffix]/http(s)://...
# Strip the wrapper, keeping the original scheme + host + path.
EXTERNAL_REWRITE = re.compile(
    r"https?://web\.archive\.org/web/\d+[a-z_]*/",
    re.IGNORECASE,
)


def scrub(html: str) -> str:
    html = TOP_INJECTION.sub("<head>\n", html, count=1)
    html = BOTTOM_ARCHIVED.sub("", html)
    html = BOTTOM_TIMINGS.sub("", html)
    # ORDER MATTERS: EXTERNAL_REWRITE must run first. The SELF_REWRITE
    # pattern matches /web/<TS>/http://gbbopen.org/ which also appears
    # nested inside Wayback-wrapped external URLs like
    # https://web.archive.org/web/<TS>/http://gbbopen.org/svn/...
    # — if we strip the inner self-rewrite first, we'd leave a broken
    # "https://web.archive.org" prefix glued to the suffix path.
    html = EXTERNAL_REWRITE.sub("", html)
    html = SELF_REWRITE.sub("", html)
    return html


def main() -> int:
    if not MIRROR_DIR.is_dir():
        print(f"ERROR: {MIRROR_DIR} does not exist", file=sys.stderr)
        return 1
    files = sorted(MIRROR_DIR.rglob("*.html"))
    if not files:
        print("ERROR: no .html files under mirror/", file=sys.stderr)
        return 1
    for f in files:
        original = f.read_text(encoding="utf-8", errors="replace")
        scrubbed = scrub(original)
        if scrubbed != original:
            f.write_text(scrubbed, encoding="utf-8")
            print(f"scrubbed {f.relative_to(MIRROR_DIR)} "
                  f"({len(original)} -> {len(scrubbed)} bytes)")
        else:
            print(f"  clean {f.relative_to(MIRROR_DIR)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
