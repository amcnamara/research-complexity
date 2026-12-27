#!/bin/sh
# Invoke from the checkout root. Pinned sources come from the same Git history.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
pkg=${MATH_PACKAGES:-"$PWD/../math/.lake/packages"}
test "$(git -C "$pkg/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
obj=$(mktemp -d)
remove_objects() {
  for f in "$obj"/*.lean "$obj"/*.olean
  do
    if [ -f "$f" ]; then unlink "$f"; fi
  done
  rmdir "$obj"
}
trap remove_objects EXIT
export LEAN_PATH="$obj:$(printf '%s:' "$pkg"/*/.lake/build/lib/lean)"
compile_module() {
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$1" -o "$obj/$2.olean" "$1/$2.lean"
}
tickets=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
parent=2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38
previous=eda226422d428139976991bdf2aaa2f9cef40f40
machine=baafb0a7a88536c643a2e229730a9315e2312640
score=558727e7d40f1b3c4dd4248b03ce48a6d1459e49
git show "$machine:$tickets/sb-width/ReadOnce.lean" > "$obj/ReadOnce.lean"
git show "$score:$tickets/sb-check-coins/Choice.lean" > "$obj/Choice.lean"
for mod in Reach Report FixedTable Random; do git show "$parent:$tickets/sb-random-width/$mod.lean" > "$obj/$mod.lean"; done
for mod in Blocks Intervals; do git show "$previous:$tickets/sb-path-intervals/$mod.lean" > "$obj/$mod.lean"; done
git show "$previous:$tickets/sb-adaptive/Scan.lean" > "$obj/Scan.lean"
for mod in Grouped Pairs; do git show "$previous:$tickets/sb-path-intervals/$mod.lean" > "$obj/$mod.lean"; done
cd lean
"$HOME/.elan/bin/lean" --version
for mod in ReadOnce Reach Report FixedTable Choice Random Blocks Intervals Scan Grouped Pairs; do compile_module "$obj" "$mod"; done
for mod in Budget Jump Frame Fixed Score Width Gates Code Timing Selection Parameters; do compile_module "$dir" "$mod"; done
