#!/usr/bin/env bash
# Walk the per-timestamp snapshots/ tree produced by mirror.sh and
# copy the latest pre-2026 capture of each unique URL into mirror/.
# (2026 captures are the post-takedown "Coming Soon" placeholder
# and aren't useful as content.) Idempotent.

set -u

if [ ! -d snapshots ]; then
  echo "ERROR: no snapshots/ directory — run ./mirror.sh first" >&2
  exit 1
fi

mkdir -p mirror

# Discover every (relative) path under any gbbopen.org/ snapshot,
# pick the lexicographically-latest non-2026 timestamp for each.
find snapshots -type f -not -path "*20260*" \
  | awk -F'gbbopen.org/' 'NF==2 {print $2}' \
  | sort -u \
  | while read -r p; do
      latest=$(find snapshots -type f -path "*/gbbopen.org/$p" -not -path "*20260*" \
               | sort -t/ -k2 -r | head -1)
      [ -z "$latest" ] && continue
      ts=$(echo "$latest" | awk -F/ '{print $2}')
      mkdir -p "mirror/$(dirname "$p")"
      cp "$latest" "mirror/$p"
      printf "%-32s  <- %s\n" "$p" "$ts"
    done
