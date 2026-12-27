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
machine=baafb0a7a88536c643a2e229730a9315e2312640
git show "$machine:$tickets/sb-width/ReadOnce.lean" > "$obj/ReadOnce.lean"
slack=8c61a8bf3b4c2cc637095175e7dee7a7086d6813
for mod in Contract Mask Siblings; do git show "$slack:$tickets/sb-layer-slack/$mod.lean" > "$obj/$mod.lean"; done
git show "$slack:$tickets/sb-layer-slack/Offsets.lean" > "$obj/Offsets.lean"
cd lean
"$HOME/.elan/bin/lean" --version
for mod in ReadOnce Contract Mask Offsets Siblings; do compile_module "$obj" "$mod"; done
for mod in Gaps ScaleUses Direct Merging SparseTrace Paths ExactPrices Grid Forecast Score Lower Uniform Blocks Buckets; do compile_module "$dir" "$mod"; done
