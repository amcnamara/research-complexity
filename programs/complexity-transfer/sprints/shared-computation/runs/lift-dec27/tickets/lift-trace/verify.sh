#!/bin/bash
# Run from anywhere in the checkout. Build all ticket modules in a fresh directory.
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
root="$(git -C "$src" rev-parse --show-toplevel)"
out="$(mktemp -d)"
trap 'rm -rf -- "$out"' EXIT
cd "$root/lean"
lean_bin="${LEAN_BIN:-$HOME/.elan/bin/lean}"
packages="${LEAN_PACKAGES:-$HOME/Workspace/math/.lake/packages}"
export LEAN_PATH="$out:$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
"$lean_bin" --version
for unit in Forced Merges Five Routes Optimum; do
  "$lean_bin" --trust=0 -DwarningAsError=true --root="$src" \
    -o "$out/$unit.olean" "$src/$unit.lean"
done
cat > "$out/Inspect.lean" <<'END'
import Optimum
#print Five.Achieves
#print Five.Valid
#check @Five.optimum
#print axioms Five.optimum
END
"$lean_bin" --trust=0 -DwarningAsError=true --root="$out" "$out/Inspect.lean"
python3 -B "$src/replay.py"
