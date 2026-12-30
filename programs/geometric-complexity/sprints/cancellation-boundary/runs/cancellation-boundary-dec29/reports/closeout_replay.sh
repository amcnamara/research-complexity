#!/usr/bin/env bash
# Run from the repository root with Git history, the project Lean toolchain
# and the adjacent math workspace. The integrity check also works on its own.
set -euo pipefail
d=programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29
python3 -B "$d/reports/closeout_checks.py"
git diff --exit-code 3fd99ebb189017c28d3c74b81a08be85f2eaead3 -- "$d/tickets" "$d/results" \
  "$d/reports/prefix_faces.py" "$d/reports/cutoff_ties.py" "$d/reports/PrefixFaces.lean"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
)

check_lean_source() (
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "../$1"
)

# Reproduce the tests attached to all nine independent reviews.
for name in boundary host prices depth transfer images; do
  dir="$d/tickets/check-$name"
  case "$name" in
    boundary) python3 -B "$dir/check.py" ;;
    host) python3 -B "$dir/actions.py"; python3 -B "$dir/routes.py" ;;
    prices) python3 -B "$dir/checks.py" ;;
    depth) python3 -B "$dir/controls.py" ;;
    transfer) python3 -B "$dir/audit.py"; python3 -B "$dir/trees.py" ;;
    images) python3 -B "$dir/images.py" ;;
  esac
  case "$name" in
    transfer|images) sh "$dir/verify.sh" ;;
    *) for file in $(git ls-files -- "$dir/*.lean"); do check_lean_source "$file"; done ;;
  esac
done
for name in span defects rounds; do
  python3 -B "$d/tickets/check-$name/replay.py"
done

# Reproduce the prefix checks and the four latest substantive handbacks.
python3 -B "$d/reports/prefix_faces.py"
python3 -B "$d/reports/cutoff_ties.py"
check_lean_source "$d/reports/PrefixFaces.lean"
for name in aggregate-faces sparse-count grid-faces negative-faces; do
  dir="$d/tickets/$name"
  for file in $(git ls-files -- "$dir/*.py"); do python3 -B "$file"; done
  for file in $(git ls-files -- "$dir/*.lean"); do check_lean_source "$file"; done
done
