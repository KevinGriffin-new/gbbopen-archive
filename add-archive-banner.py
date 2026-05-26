#!/usr/bin/env python3
"""Inject an archive-provenance banner into every mirror HTML page.

The banner makes it unambiguous that the page is a community-preserved
copy of gbbopen.org and not the live original. Placed immediately
after the opening <body> tag so it's the first thing a visitor sees,
above the page's own header / nav.

Idempotent: looks for a sentinel data-attribute and skips files where
the banner is already present.
"""

import re
import sys
from pathlib import Path

MIRROR_DIR = Path(__file__).parent / "mirror"

BANNER_SENTINEL = "data-gbbopen-archive-banner"

BANNER_HTML = f'''<div role="region" aria-label="Archive notice" {BANNER_SENTINEL}="1" style="background:#fff3cd; border-bottom:2px solid #ffc107; color:#856404; padding:0.85em 1.2em; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif; font-size:14px; line-height:1.5; text-align:left;">
<strong>Community archive.</strong>
This is a preserved copy of <code>gbbopen.org</code> reconstructed from
Internet Archive snapshots. The live site went offline between May 2024
and early 2026. Original project by <a href="https://dancorkill.com/" style="color:#856404;">Dan Corkill</a>; content is Apache 2.0 per the GBBopen project license.
See the <a href="https://github.com/KevinGriffin-new/gbbopen-archive" style="color:#856404;">archive repository</a> for provenance details and a per-page snapshot date manifest.
</div>
'''

# Match <body> with any attributes, capture so we can preserve them.
BODY_OPEN = re.compile(r"(<body\b[^>]*>)", re.IGNORECASE)


def inject(html: str) -> str:
    if BANNER_SENTINEL in html:
        return html  # idempotent
    return BODY_OPEN.sub(r"\1\n" + BANNER_HTML, html, count=1)


def main() -> int:
    if not MIRROR_DIR.is_dir():
        print(f"ERROR: {MIRROR_DIR} does not exist", file=sys.stderr)
        return 1
    for f in sorted(MIRROR_DIR.rglob("*.html")):
        original = f.read_text(encoding="utf-8", errors="replace")
        injected = inject(original)
        if injected != original:
            f.write_text(injected, encoding="utf-8")
            print(f"banner   {f.relative_to(MIRROR_DIR)}")
        else:
            print(f"skip     {f.relative_to(MIRROR_DIR)} (already has banner)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
