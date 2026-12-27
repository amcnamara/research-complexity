#!/bin/sh
# Run from the repository root with the pinned Git history and Mathlib.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
pkg=${MATH_PACKAGES:-"$PWD/../math/.lake/packages"}
math_pin=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$pkg/mathlib" rev-parse HEAD)" = "$math_pin"
obj=$(mktemp -d)
clean_objects() {
  for f in "$obj"/*.lean "$obj"/*.olean
  do
    if [ -f "$f" ]; then unlink "$f"; fi
  done
  rmdir "$obj"
}
trap clean_objects EXIT
tickets=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
parent=2c3f0fc7d6bd03983a743dbe6257d005a9b5ea38
machine=baafb0a7a88536c643a2e229730a9315e2312640
score=558727e7d40f1b3c4dd4248b03ce48a6d1459e49
git show "$machine:$tickets/sb-width/ReadOnce.lean" > "$obj/ReadOnce.lean"
git show "$score:$tickets/sb-check-coins/Choice.lean" > "$obj/Choice.lean"
for mod in Reach Report; do git show "$parent:$tickets/sb-random-width/$mod.lean" > "$obj/$mod.lean"; done
export LEAN_PATH="$obj:$(printf '%s:' "$pkg"/*/.lake/build/lib/lean)"
cd lean
compile_module() {
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true --root="$1" -o "$obj/$2.olean" "$1/$2.lean"
}
"$HOME/.elan/bin/lean" --version
for mod in ReadOnce Reach Report Choice; do compile_module "$obj" "$mod"; done
for mod in Shortest Semantic Mixture Scale Layout Digit; do compile_module "$dir" "$mod"; done
