#!/bin/sh
# Run with sh from the repository root. Use only an isolated temporary build.
set -eu
here="$PWD/$(dirname "$0")"
pkgs=${MATH_PACKAGES:-"$HOME/Workspace/math/.lake/packages"}
test "$(git -C "$pkgs/mathlib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
toolchain=$(cat lean/lean-toolchain)
tmp=$(mktemp -d)
trap 'rm -f "$tmp/Midpoint.lean" "$tmp/Midpoint.olean" "$tmp/Returns.lean" "$tmp/Returns.olean" "$tmp/Direction.lean"; rmdir "$tmp"' EXIT
old=06a1247a5bb35474337ad29bba7773ad28218f24:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-power-saving
review=27305dbe9de308ef517c17b7137cecea7ae875ff:programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-check-two
git show "$review/Midpoint.lean" > "$tmp/Midpoint.lean"
git show "$old/Returns.lean" > "$tmp/Returns.lean"
git show "$old/Direction.lean" > "$tmp/Direction.lean"
export LEAN_PATH="$tmp:$(find "$pkgs" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
cd "$tmp"
check_lean() {
    "$HOME/.elan/bin/lean" +"$toolchain" -j 2 --trust=0 -DwarningAsError=true "$@"
}
check_lean -o Midpoint.olean Midpoint.lean
check_lean -o Returns.olean Returns.lean
check_lean Direction.lean
check_lean "$here/Peeling.lean"
check_lean "$here/Excursions.lean"
