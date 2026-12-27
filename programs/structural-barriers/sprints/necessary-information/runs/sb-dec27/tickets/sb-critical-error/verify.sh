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
slack=8c61a8bf3b4c2cc637095175e7dee7a7086d6813
git show "$slack:$tickets/sb-layer-slack/Contract.lean" > "$obj/Contract.lean"
git show "$slack:$tickets/sb-layer-slack/Offsets.lean" > "$obj/Offsets.lean"
partial=a66bf941472ee92715a34b725cf758d95d13d45d
for mod in Gaps ScaleUses Direct; do
  git show "$partial:$tickets/sb-missing-wires/$mod.lean" > "$obj/$mod.lean"
done
prior=6b042ddbdd56b3a63e49e117e84c86b8c81e6cab
for mod in Packing Tails Cover Delays Prices; do
  git show "$prior:$tickets/sb-unlimited-seeds/$mod.lean" > "$obj/$mod.lean"
done
rare=9eab9d53cd3c8b62ac3d73db466125e209b26d73
for mod in Layout Coverage; do
  git show "$rare:$tickets/sb-rare-errors/$mod.lean" > "$obj/$mod.lean"
done
cd lean
"$HOME/.elan/bin/lean" --version
for mod in Contract Offsets Gaps ScaleUses Direct Packing Tails Cover Prices Delays Layout Coverage; do compile_module "$obj" "$mod"; done
for mod in Sampling Errors Widths Leaf Refine Defects CritTransition CritPrice CritTotal; do compile_module "$dir" "$mod"; done
