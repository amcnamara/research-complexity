# Checks for the connected cubic clock

CLOCK · [translation](blocks.md) · [spectrum](spectrum.md) · [inspectors](inspection.md)

## Reproduction

Run from the repository root with the pinned Lean toolchain, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and Python 3.14. The following uses a fresh ignored directory for Lean objects. For the two new source files the only imports besides Mathlib are the pinned `Grid` and `ClosedRows` modules and this ticket's `Blocks` module.

```sh
set -eo pipefail
root=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here="$root/logic-clock-cubic"
prev="$root/logic-clock-connected"
reg="$root/logic-symmetry-regular"
deg="$root/logic-symmetry-degree"
mkdir -p .research-cache
work="$(mktemp -d "$PWD/.research-cache/logic-clock-cubic.XXXXXXXX")"
export ELAN_TOOLCHAIN="$(cat lean/lean-toolchain)"
export LEAN_PATH="$work:$(find "$HOME/Workspace/math/.lake/packages" -type d \
    -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
check_module() {
  "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true "$@"
}
(cd "$prev" && check_module -o "$work/Grid.olean" Grid.lean)
(cd "$deg" && check_module -o "$work/ClosedRows.olean" ClosedRows.lean)
(cd "$here" && check_module -o "$work/Blocks.olean" Blocks.lean)
(cd "$here" && check_module Assembly.lean)
for f in "$reg/Recovery" "$reg/Geometry" "$deg/Cells"
do
  check_module "$f.lean"
done
python3 -B "$deg/histories.py"
python3 -B "$reg/inspection.py"
python3 -B "$here/blocks.py"
python3 -B "$here/replay.py"
```

## Formal coverage

All checks used Lean 4.19.0. [Blocks.lean](Blocks.lean) proves that each decoded horizontal and vertical neighbor is involutive with stays at missing neighbors. The two logical inverse laws follow from the bit flips. `sameEdges` and `sameConnected` transfer the entire reflexive edge relation and connectivity. `complete` constructs a physical permutation from commuting involutions that change the corresponding bits on real steps. Swaps in a rectangular block satisfy its hypotheses because they act on separate coordinates.

[Assembly.lean](Assembly.lean) connects this result to the pinned grid and closed-row arguments.

* `Signs.endpoint` excludes an infinite backward path from a zero in a finite set. `Signs.uniqueZero` gets one zero on a complete path from the local end and sign inequalities. `parallelLine` transports a line to every row or column using commutation and reset. `squareOfSigns` then applies the coordinate argument with a single zero anywhere.
* `Signs.closed` proves that in the absence of a zero the axis is a permutation without fixed points. Otherwise a missing predecessor gives a whole path and hence a zero. `returns` obtains a positive return time for each of the two finite permutations.
* `Digits.telescope` propagates the local carry equations to a horizontal sum. A horizontal return time at one point works throughout its vertical orbit by commutation. `Digits.marked` iterates the sum relation to the vertical return time and applies the pinned impossibility of a nonempty closed run on positive totals. It derives the required zero without an extra marking premise.
* `Readout.square` combines these results. Its hypotheses are finite nonempty cells, two permutations with the stated local decomposition and bit flips, connectedness on those permutations, four perpendicular commutations of decoded steps with stays, and the local sign, digit and carry conditions. It concludes that the number of cells is a positive square. The sign test allows arbitrary integers of the three signs, and the digit test needs positivity but no upper bound.

The printed axiom lists from the new and rerun checks are subsets of `propext`, `Classical.choice` and `Quot.sound`. The new `rotateUndo` uses only `propext`. The prior [recovery](../logic-symmetry-regular/Recovery.lean), [closest hub](../logic-symmetry-regular/Geometry.lean) and [coverage](../logic-symmetry-degree/Cells.lean) checks still assume their respective layer, lifting and injection hypotheses. The expansion into a two-name formula, verification of these hypotheses on the actual graphs, rational realization of the finite digit fields, machine histories and complexity implications remain hand arguments.

## Finite controls

[blocks.py](blocks.py) tested all rectangles with sides one through 18 in all four choices of reversing the two permutations. The 1,296 examples checked 116,964 positions against the actual four coordinate neighbors. Of the 324 basic rectangles, 320 had noncommuting physical permutations. It also checked all 149,828 choices of two permutations and two bits at each of one through four labelled points. Among these 8,044 passed local decomposition, all with the same distinct neighbor sets and inverse steps, and 6,172 also passed the geometric availability and commutation tests. This count includes disconnected and unmarked cases.

[replay.py](replay.py) checks the digests of the pinned cubic decoder and history fixture, which in turn checks its four imports. The actual reader gets shuffled adjacency, a finite alphabet and the local rule. No intended cell, vertex ordering or decomposition is supplied to that reader. It uses the published physical checks and replaces the example's raw commutation test with the decoded ones. It checks every first vertex, with the construction data used afterwards to test the predicted voters. The following deficit is size minus twice the successful count.

| Common machine, 14 fixture letters, 1,600 vertices per cell | Connected | Size | Deficit |
|---|---|---:|---:|
| Sides one, two, three individually | Yes | 1,600 / 6,400 / 14,400 | 0 each |
| Two side-one squares joined, unchanged parity | Yes | 3,200 | 3,200 |
| Two side-two squares joined across both rows | Yes | 12,800 | 4,800 |
| Side two joined to side one | Yes | 8,000 | 4,800 |
| Two side-two squares joined to each other and a singleton | Yes | 14,400 | 9,600 |
| Two side-two squares crossed at one interior join | Yes | 12,800 | 12,800 |
| Each of the four mixtures of sizes above with the parts separate | No | Corresponding size | 0 each |

For a second common machine accepting only at zero and one transition, one cell costs 1,344 vertices. Three examples all used 12,096 vertices and the same alphabet. Two side-two squares and one singleton balanced separately. Joining them gave deficit 8,064. Reassembling the area as a three-by-three history with an indexed forced stop repeated in the last two rows gave deficit 4,032. All tags were recognized. Precisely the three cells with a stop below the final row lost their votes.

Including a recoloured singleton pair and a wrong initial symbol, the main batch counted 158,272 starts on 17 graphs. Eight graphs balanced, three connected. Separate controls reproduced the following.

* The pinned modular rule accepted a connected joined pair on 7,680 vertices.
* Requiring raw commutation alone after the physical test retained only 1,600 of 7,200 planned votes on the valid side-three example.
* Crossing edges inside two terminal caps preserved cubicity and made one connected graph on 1,536 vertices with zero votes.

The pinned history script also checked 4,094 single-field changes and 32 timers. The pinned inspection script covered 33,867 simple graphs through six vertices including 71 cubic ones, and 50,362 rank comparisons. The replay alphabets are restricted to the fixtures. The mathematical compiler takes all finite fields. These checks do not enumerate arbitrary input graphs or generate the full expanded sentence and are not independent review.
