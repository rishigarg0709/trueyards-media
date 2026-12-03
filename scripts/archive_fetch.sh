#!/usr/bin/env bash
# Restore files that were moved out of main on 3 Dec 2026 (see archive/MANIFEST-2026-12-03.txt).
# usage: scripts/archive_fetch.sh <repo path> [<repo path> ...]   -> writes each file back to its path (not committed)
set -e
for p in "$@"; do
  mkdir -p "$(dirname "$p")"
  curl -sSfL -o "$p" "https://raw.githubusercontent.com/rishigarg0709/trueyards-media/media-archive-2026-12/$p" && echo "restored $p"
done
