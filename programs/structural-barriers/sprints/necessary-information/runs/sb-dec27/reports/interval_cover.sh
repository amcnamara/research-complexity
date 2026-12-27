#!/bin/sh
# Run in the repository root. Only the current module and three pinned inputs are used.
set -eu
file="$PWD/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/IntervalCover.lean"
pkg="$PWD/../math/.lake/packages"
test "$(git -C "$pkg/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
obj=$(mktemp -d)
clean_interval_modules() {
  for f in "$obj"/*.lean "$obj"/*.olean; do
    if [ -f "$f" ]; then unlink "$f"; fi
  done
  rmdir "$obj"
}
trap clean_interval_modules EXIT
export LEAN_PATH="$obj:$(printf '%s:' "$pkg"/*/.lake/build/lib/lean)"
tickets=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
pin=4728b27b2d75b9f3d15ee38a42b893b333166246
git show "$pin:$tickets/sb-random-width/Reach.lean" > "$obj/Reach.lean"
for mod in Blocks Fan; do
  git show "$pin:$tickets/sb-path-intervals/$mod.lean" > "$obj/$mod.lean"
done
cd lean
"$HOME/.elan/bin/lean" --version
for mod in Reach Blocks Fan; do
  "$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true --root="$obj" -o "$obj/$mod.olean" "$obj/$mod.lean"
done
"$HOME/.elan/bin/lean" -j 2 --trust=0 -DwarningAsError=true "$file"
