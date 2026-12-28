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
base=6b042ddbdd56b3a63e49e117e84c86b8c81e6cab
git show "$base:$tickets/sb-unlimited-seeds/Packing.lean" > "$obj/Packing.lean"
critical=405505dbf09fdd1993ba1d7d326b677ab5fa2197
for mod in Sampling Errors Widths Refine Leaf; do
  git show "$critical:$tickets/sb-critical-error/$mod.lean" > "$obj/$mod.lean"
done
rare=9eab9d53cd3c8b62ac3d73db466125e209b26d73
for mod in Layout Coverage Lines; do
  git show "$rare:$tickets/sb-rare-errors/$mod.lean" > "$obj/$mod.lean"
done
cd lean
"$HOME/.elan/bin/lean" --version
for mod in Packing Sampling Errors Widths Refine Layout Coverage Leaf Lines; do compile_module "$obj" "$mod"; done
for mod in Contacts Routing Sizes Family Weights; do compile_module "$dir" "$mod"; done
