#!/bin/sh
# Compile the exact ancestors of the finite converse in a fresh module path.
set -eu
here=$(cd "$(dirname "$0")" && pwd)
root=$(git -C "$here" rev-parse --show-toplevel)
out=$(mktemp -d "$here/.replay.XXXXXXXX")
clean_replay() {
    for file in BatchError.lean BatchError.olean OneMiss.lean OneMiss.olean
    do
        if [ -f "$out/$file" ]; then unlink "$out/$file"; fi
    done
    rmdir "$out"
}
trap clean_replay EXIT
pin=51ff5a97f9727a85d2dce8303fa0671a7e9ed85d
parent=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets
git -C "$root" show "$pin:$parent/sb-batch-error/BatchError.lean" > "$out/BatchError.lean"
git -C "$root" show "$pin:$parent/sb-one-miss/OneMiss.lean" > "$out/OneMiss.lean"
packages="$root/../math/.lake/packages"
export LEAN_PATH="$out:$(printf '%s:' "$packages"/*/.lake/build/lib/lean)"
cd "$root/lean"
lean="$HOME/.elan/bin/lean"
for module in BatchError OneMiss
do
    "$lean" --root="$out" --trust=0 -DwarningAsError=true \
        -o "$out/$module.olean" "$out/$module.lean"
done
"$lean" --trust=0 -DwarningAsError=true "$here/IntermediateLoss.lean"
