#!/bin/sh
# Run at the repository root. The two local imports live only during this check.
set -eu
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/check-rank
lib="$(cd lean && printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
cd "$d"
tmp="$(mktemp -d "$PWD"/.rank.XXXXXXXX)"
trap 'rm -f "$tmp/Switched.olean" "$tmp/Charge.olean"; rmdir "$tmp"' EXIT
export LEAN_PATH="$tmp:$lib"
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true Transport.lean
for f in Switched Charge; do
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true -o "$tmp/$f.olean" "$f.lean"
done
"$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true Estimate.lean
