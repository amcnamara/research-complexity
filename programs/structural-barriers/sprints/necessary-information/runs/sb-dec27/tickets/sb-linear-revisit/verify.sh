#!/bin/sh
# Run at the checkout root with the pinned Git history and Mathlib packages.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
pkg=${MATH_PACKAGES:-"$PWD/../math/.lake/packages"}
test "$(git -C "$pkg/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
obj=$(mktemp -d)
remove_objects() {
  for f in "$obj"/*.lean "$obj"/*.olean "$obj"/converse.patch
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
source=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack
rev=8c61a8bf3b4c2cc637095175e7dee7a7086d6813
for mod in Contract Offsets Endpoints Volume; do
  git show "$rev:$source/$mod.lean" > "$obj/$mod.lean"
done
source=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-one-revisit
rev=213f0790617bbef4b9c1369aae65a09d823da713
for mod in Pasts Menus Records Paths Markers Size Wires Bridge Order Stretch Model Rows Program; do
  git show "$rev:$source/$mod.lean" > "$obj/$mod.lean"
done
git show cfcb649730801e2c954cecd8690e9dabe5a332f9:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-repeat-threshold/converse.patch > "$obj/converse.patch"
(cd "$obj" && patch -F 0 -p0 < converse.patch && unlink converse.patch)
source=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-repeat-threshold
rev=cfcb649730801e2c954cecd8690e9dabe5a332f9
for mod in Digit Circuit Run Cost Shared Inventory Bounds Graph Upper Encoding Translate Limit; do
  git show "$rev:$source/$mod.lean" > "$obj/$mod.lean"
done
cd lean
"$HOME/.elan/bin/lean" --version
for mod in Contract Offsets Endpoints Volume Pasts Menus Records Paths Markers Size Wires Bridge Order Stretch Model Rows Program Digit Circuit Run Cost Shared Inventory Bounds Graph Upper Encoding Translate Limit
do
  compile_module "$obj" "$mod"
done
for mod in Charge Trace Project Locate Count Scales Separate Adapter Linear Criterion
do
  compile_module "$dir" "$mod"
done
