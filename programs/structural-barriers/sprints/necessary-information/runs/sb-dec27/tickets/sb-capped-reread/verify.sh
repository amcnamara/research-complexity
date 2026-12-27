#!/bin/sh
# Run at the checkout root with the pinned Git history and Mathlib packages.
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
again=c3d5a28b33a7af5513a99d3e753a6229c2467d1d
cover=b5181a4c3640bdc0265590c440cef74754e6fe21
for mod in Reach Report; do git show "$parent:$tickets/sb-random-width/$mod.lean" > "$obj/$mod.lean"; done
for mod in Shortest Semantic Mixture; do git show "$again:$tickets/sb-reread/$mod.lean" > "$obj/$mod.lean"; done
for mod in Blocks Fan Window Grouped Pairs Route Balanced; do git show "$previous:$tickets/sb-path-intervals/$mod.lean" > "$obj/$mod.lean"; done
git show "$cover:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/reports/IntervalCover.lean" > "$obj/IntervalCover.lean"
git show "$previous:$tickets/sb-adaptive/Scan.lean" > "$obj/Scan.lean"
cd lean
"$HOME/.elan/bin/lean" --version
for mod in ReadOnce Reach Report Choice Shortest Semantic Mixture Blocks Fan Window IntervalCover Scan Grouped Pairs Route Balanced; do compile_module "$obj" "$mod"; done
for mod in Weighted Count Actual Restore Bias Lower Cap Uniform Padding; do compile_module "$dir" "$mod"; done
