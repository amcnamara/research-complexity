# Replay of the equal-order tests

Run from the checkout root with Python 3, C++17 and the pinned Lean 4.19.0 environment. The scripts use standard libraries. Use a scratch directory for binaries.

```sh
set -e
ticket=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-linear-map
scratch=$(mktemp -d)
trap 'rm -f "$scratch/pairs" && rmdir "$scratch"' EXIT
c++ -O3 -Wall -Wextra -std=c++17 "$ticket/pairs.cpp" -o "$scratch/pairs"
"$scratch/pairs"
"$scratch/pairs" all
python3 -B "$ticket/robust.py"
python3 -B "$ticket/types.py"
python3 -B "$ticket/triangle.py"
python3 -B "$ticket/strips.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
for name in Count Slack Types Strips
do
  (cd lean && "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/$name.lean")
done
```

| Evidence | Check | Scope |
|---|---|---|
| [pairs.cpp](pairs.cpp) | 75,286 and 4,341,260 visits by type, 588,625 and 33,517,120 with only translation | Every equality case is a fiber. The two enumerations share the test generator and threshold pruning. |
| [robust.py](robust.py) | 792,788 and 47,520,492 visits at the stricter ratio, 30,880 gate tests | Reuses the C++ search with two parameter changes. The raw gate check is finite. |
| [types.py](types.py) | Rank profiles one through seven, 512 triangle masks and 256 after conditioning | Numeric check of bounds and examples, using the hand pivot exchange. |
| [triangle.py](triangle.py) | All 512 masks and 32 differences for the three-row partition | 364 eligible rejections against budget 352. |
| [strips.py](strips.py) | 768 sampled positive supersets and Bob subsets, lengths one, two and five | 41,456, 83,024 and 207,728 gates, including shared matrices and joins. The wiring and four paths are checked separately. |

[Count.lean](Count.lean) verifies the weighted clipping and global sum conditional on the finite estimate. [Slack.lean](Slack.lean) verifies ten implications behind the ratio and gate costs. [Types.lean](Types.lean) verifies four rank and charging inequalities and [Strips.lean](Strips.lean) four size implications. All 21 declarations report subsets of `propext`, `Classical.choice` and `Quot.sound`. The Lean files do not check the C++ enumeration, the graph arguments or the complete circuit theorems. These tests are author checks. Independent review remains open.
