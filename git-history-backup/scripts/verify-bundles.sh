# Report bundle integrity and whether each carries the commits its manifest claims.
#
# Read-only. Reads only objects the repositories already hold, so it is safe on promisor partial
# clones. Manifest format, one line per bundle, tab-separated:
#   repo <TAB> commits <TAB> bytes <TAB> sha256 <TAB> /absolute/path/to/name.bundle
#
# Env: BUNDLE_DIR (default ~/.local/state/git-bundles), PROJECTS_ROOT (default ~/projects)
set -u

OUT="${BUNDLE_DIR:-$HOME/.local/state/git-bundles}"
ROOT="${PROJECTS_ROOT:-$HOME/projects}"
MANIFEST="$OUT/manifest.tsv"

[ -f "$MANIFEST" ] || { echo "no manifest at $MANIFEST" >&2; exit 1; }

FAIL=0
printf '%-32s %8s %6s %-7s %s\n' REPO COMMITS HEADS VERIFY NOTE

while IFS=$'\t' read -r repo count size sha path; do
  [ -n "${repo:-}" ] || continue
  name=$(basename "$path" .bundle)

  if [ ! -f "$path" ]; then
    printf '%-32s %8s %6s %-7s %s\n' "$name" "$count" - MISSING "bundle file absent"
    FAIL=$((FAIL + 1)); continue
  fi

  src="$ROOT/$repo"
  if [ ! -d "$src" ]; then
    printf '%-32s %8s %6s %-7s %s\n' "$name" "$count" - SKIP "source repository gone"
    continue
  fi

  heads=$(git -C "$src" bundle list-heads "$path" 2>/dev/null | wc -l | tr -d ' ')

  if git -C "$src" bundle verify "$path" >/dev/null 2>&1; then v=OK; else v=FAIL; FAIL=$((FAIL + 1)); fi

  note=""
  if [ "${heads:-0}" -gt 0 ]; then
    carried=$(git -C "$src" rev-list --count --branches --tags --not --remotes 2>/dev/null || echo '?')
    if [ "$carried" != "$count" ]; then
      note="carries $carried, manifest says $count (repositories moved on?)"
      FAIL=$((FAIL + 1))
    fi
  else
    note="no heads"
    FAIL=$((FAIL + 1))
  fi

  printf '%-32s %8s %6s %-7s %s\n' "$name" "$count" "${heads:-0}" "$v" "$note"

done <"$MANIFEST"

echo
echo "failures: $FAIL"
[ "$FAIL" -eq 0 ]
