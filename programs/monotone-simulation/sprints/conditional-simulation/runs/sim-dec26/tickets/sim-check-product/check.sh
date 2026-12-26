#!/bin/sh
# From the repository root run sh path/to/check.sh ../math.
set -eu
dir=$(cd "$(dirname "$0")" && pwd)
project=$(cd "$1" && pwd)
packages="$project/.lake/packages"
want=c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(git -C "$packages/mathlib" rev-parse HEAD)" = "$want"
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.19.0
test "$(cat lean/lean-toolchain)" = leanprover/lean4:v4.19.0
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/*.lean "$tmp"/*.olean "$tmp"/*.py && rmdir "$tmp"' EXIT
rev=3015df3b7da373bc6068a767b588d880c5a05840
parent=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-table-random
pinned_file() {
    git show "$rev:$parent/$1" > "$tmp/$1"
    test "$(shasum -a 256 "$tmp/$1" | cut -d' ' -f1)" = "$2"
}
pinned_file Core.lean c005b9ea8108c3b0be3cc4a3bce220192a5916f2f88f7a02d908c6d9f130f049
pinned_file Fragment.lean d6340c0829d33169088e02b979d75940f651f58ad9d1083890b0d567a6ae57b0
pinned_file Simultaneous.lean 9aa1090a8470cdc1dd971d53a8eda0c84e567ae239ac7d03df329045e009aace
pinned_file spread.py e6fc41546468e3b8e6fc7a06b1b3a83c80e88dc7a4938f6914c5317fa4e8c4f1
pinned_file transfer.py 05302acb28e8e2e19d5aa6ec120ec35a929c1bccc407d4139899081d2c8dc14d

# Run only the relevant parent probes. Omit the rare-event example
# and the application to copying and guarding signed inputs.
python3 -B - "$tmp" <<'PY'
from pathlib import Path
import sys

folder = Path(sys.argv[1])
spread = (folder / "spread.py").read_text()
assert spread.count("    # Sharp order") == 1
exec(spread.split("    # Sharp order")[0] +
     "\nmonotone_failures()\nfragments()\nlevels()\nprint(dict(count))\n", {})
transfer = (folder / "transfer.py").read_text()
first = transfer[:transfer.index("def labels(")]
loops = transfer[transfer.index("for n in range(3, 7):"):transfer.index("    labels(n, 2)")]
prices = transfer[transfer.index("# Replace e"):transfer.index("for n, q, d in")]
exec(first + loops + prices + "\nprint(dict(checks))\n", {})
PY

LEAN_PATH="$tmp:$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
export LEAN_PATH
cd lean
compiler="$HOME/.elan/bin/lean"
"$compiler" --version
check_module() {
    for i in $(sed -n 's/^import Mathlib\.//p' "$1/$2.lean" | tr . /)
    do
        test -f "$packages/mathlib/.lake/build/lib/lean/Mathlib/$i.olean"
    done
    "$compiler" --trust=0 -DwarningAsError=true --root="$1" -o "$tmp/$2.olean" "$1/$2.lean"
}
for file in Core Fragment Simultaneous
do
    check_module "$tmp" "$file"
done
for file in Loss Containment Product Failure ColourLaw
do
    check_module "$dir" "$file"
done
test "$(git -C "$packages/mathlib" rev-parse HEAD)" = "$want"
