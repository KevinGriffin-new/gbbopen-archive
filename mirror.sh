#!/usr/bin/env bash
# Re-fetch every page in the gbbopen.org archive from the Internet
# Archive. Idempotent — safe to re-run; waybackpack skips files that
# already exist at the same path. Produces a per-timestamp tree under
# snapshots/. Run scrub-wayback.py + add-archive-banner.py after this
# to regenerate mirror/.
#
# Wayback's CDX API is rate-limited; we sleep between requests to
# stay polite (and avoid the "Difficulty connecting" error that
# fires when calls come too fast).

set -u

if ! command -v waybackpack >/dev/null 2>&1; then
  echo "ERROR: waybackpack not on PATH. Install with:" >&2
  echo "  pip install --user waybackpack" >&2
  exit 1
fi

# HTML pages, sorted by which 2024 capture window they sit in.
LATE_2024_PAGES=(
  index.html
  FAQ.html
  contact.html
  overview.html
  ports.html
  practices.html
  status.html
  support.html
  thanks.html
)

# Pages whose last live captures are from Feb 2023 (Wayback didn't
# re-crawl them after that point — either dropped from the live site
# or no inbound link refreshed their crawl priority).
EARLY_2023_PAGES=(
  changes.html
  documentation.html
  downloads.html
  stories.html
)

# Static assets: latest pre-2026 captures.
ASSETS_RECENT=(
  styles/gbbopen.css
  favicon.ico
)

# Images: latest captures (most predate 2017 because they didn't
# change, so Wayback stopped re-capturing them).
IMAGES=(
  images/GBBopen-layers.gif
  images/GBBopen-logo.png
  images/MadewithLisp-small.png
  images/MadewithLisp.png
  images/Node3-sm.jpg
  images/franz_logo.png
  images/ixologo.png
  images/liftoff.jpg
  images/lispworks.png
  images/rss-tiny.png
  images/smaller-GBBopen-logo.png
  images/tacmet-at-dropzone.jpg
)

fetch() {
  local path="$1"
  local from="$2"
  local to="$3"
  echo "  [$from..$to] http://gbbopen.org/$path"
  waybackpack -d snapshots --from-date "$from" --to-date "$to" \
    --quiet "http://gbbopen.org/$path" || true
  sleep 4
}

echo "==> Late-2024 pages"
for p in "${LATE_2024_PAGES[@]}"; do fetch "$p" 20240401 20240601; done

echo "==> Early-2023 pages (last live captures)"
for p in "${EARLY_2023_PAGES[@]}"; do fetch "$p" 20230201 20230301; done

echo "==> Static assets"
for a in "${ASSETS_RECENT[@]}"; do fetch "$a" 20240401 20240601; done

echo "==> Site images (older captures; content stable since ~2016)"
for img in "${IMAGES[@]}"; do fetch "$img" 20130101 20240601; done

echo
echo "Done. Now run:"
echo "  ./consolidate.sh   # pick latest pre-2026 snapshot per file → mirror/"
echo "  python3 scrub-wayback.py"
echo "  python3 add-archive-banner.py"
