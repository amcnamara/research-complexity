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
source=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-layer-slack
rev=8c61a8bf3b4c2cc637095175e7dee7a7086d6813
for mod in Contract Offsets Endpoints Volume Siblings; do
  git show "$rev:$source/$mod.lean" > "$obj/$mod.lean"
done
cd lean
"$HOME/.elan/bin/lean" --version
for mod in Contract Offsets Endpoints Volume Siblings; do compile_module "$obj" "$mod"; done
for mod in Pasts Menus Records Paths Markers Size Wires Bridge Order Stretch Model Rows Program; do compile_module "$dir" "$mod"; done
