# gbbopen-archive

Community-preserved copy of [gbbopen.org](http://gbbopen.org/) — the
project website for [GBBopen](https://github.com/lisp-mirror/GBBopen),
Dan Corkill's open-source generic blackboard problem-solving framework
for Common Lisp.

The live site went offline between **May 2024** and **early 2026**.
This repository reconstructs it from
[Internet Archive](https://web.archive.org/web/*/http://gbbopen.org/)
snapshots so the documentation, project overview, application stories,
and historical record stay reachable.

This is **not** the original gbbopen.org. It's a community archive,
clearly marked as such by a banner on every page, with no claim of
ongoing maintenance. If the original author or a designated
successor resumes the project, please point us at it and we'll
redirect.

## Provenance

- **Original author**: Dan Corkill — `dancorkill.com` (personal site)
- **License**: Apache 2.0 (the same license GBBopen itself is
  released under; see [LICENSE](LICENSE) here, mirrored from the
  upstream tree)
- **Live site status**: offline as of early 2026; domain
  `gbbopen.org` continues to resolve to a generic "Coming Soon"
  placeholder. WHOIS shows the domain paid through Sept 2026 with
  `clientRenewProhibited` set — i.e., explicitly winding down.
- **Snapshot vintage**: most pages mirrored from late-life 2024
  captures; a few from 2023 (pages that stopped being re-crawled
  after Feb 2023). Exact per-page snapshot timestamps in
  [SNAPSHOT-MANIFEST.txt](SNAPSHOT-MANIFEST.txt).
- **Last content update on the live site**: November 2019 per the
  footer on every page — the site was already dormant for several
  years before the domain went offline.

## How this was built

```sh
# 1. Install waybackpack (Python; PyPI).
pip install --user waybackpack

# 2. Pull the latest pre-2026 capture of each page that the original
#    site linked to. See `mirror.sh` for the exact URL list and the
#    date windows used.
./mirror.sh

# 3. Strip Wayback's playback toolbar JS/CSS injections and rewrite
#    /web/<timestamp>/ URLs back to the originals. Idempotent.
python3 scrub-wayback.py

# 4. Inject the "Community archive" banner at the top of <body> on
#    every page. Idempotent (sentinel attribute on the banner div).
python3 add-archive-banner.py
```

The raw waybackpack dump lives under `snapshots/` and is gitignored —
it's the unprocessed source material, not the published archive. The
clean published mirror is under `mirror/`.

## Repository layout

```
gbbopen-archive/
├── README.md                  ← this file
├── LICENSE                    ← Apache 2.0 (vendored from GBBopen)
├── SNAPSHOT-MANIFEST.txt      ← per-page Wayback timestamps used
├── mirror.sh                  ← reproducibility: re-fetches from Wayback
├── scrub-wayback.py           ← strip Wayback rewrites + toolbar
├── add-archive-banner.py      ← inject archive-provenance banner
└── mirror/                    ← the published static site
    ├── index.html
    ├── overview.html
    ├── ... (12 more HTML pages)
    ├── styles/gbbopen.css
    ├── favicon.ico
    └── images/                ← 12 site graphics
```

## Hosting

Suitable for any static-hosting target (GitHub Pages, Netlify,
Cloudflare Pages, a plain S3 bucket, etc.). No server-side logic;
no build step. Point a host at `mirror/` and it serves correctly.

## What this archive does NOT include

- **The `hyperdoc/` reference manual subtree** — that's the bulk of
  GBBopen's substantive documentation and is already preserved in
  the [vendored upstream tree](https://github.com/KevinGriffin-new/gbbopen-with-bordeaux-threads/tree/master/gbbopen/hyperdoc).
- **The `svn/` SVN repository** — the project's source was
  historically served via Subversion at `gbbopen.org/svn/`. The
  authoritative current copy lives at the
  [lisp-mirror/GBBopen GitHub mirror](https://github.com/lisp-mirror/GBBopen).
  Links to `gbbopen.org/svn/` in the archived pages are preserved
  as-is (they don't resolve, but they're historically accurate
  references to where the content used to live).
- **The Twitter feed** — `@GBBopen` last activity predated the site
  going down by years; archive scope is the website itself.

## Why this exists

Multi-year academic projects with substantial code, documentation,
and a long-running user community deserve more than a single point
of failure. When the author retires, the website host bill stops
getting paid, the domain locks, the page goes dark — sometimes
quickly, sometimes over a decade. The Internet Archive is a
safety net for the historical record; this repository is a
publish-back layer on top of it so the content stays accessible at
human-readable URLs and on whatever hosting the community picks.

If you're Dan Corkill and you'd prefer this taken down or pointed
at a successor site you control, please open an issue or get in
touch — happy to defer.
