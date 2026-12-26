# Checks and limitations

## Reproduction

Run from this directory in a checkout retaining the parent commit and with the sibling math project available. Use Python with assertions enabled. The only Python dependencies are the standard library and the two pinned graph files. The Lean file has no local library dependencies beyond Mathlib.

```sh
python3 -B replay.py
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/../math"
test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b || exit 1
"$HOME/.elan/bin/lake" env lean --version
"$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$ticket/Support.lean"
```

[Support.lean](Support.lean) passed with Lean 4.19.0 at trust zero. Its seven printed axiom lists contain at most `propext`, `Quot.sound` and `Classical.choice`.

* `replace` uses an injection to compare the two common sets when a lost neighbor has a fresh substitute. `mono` and `intact` establish inclusion monotonicity and the identity criterion for one round.
* `step` proves [the cutoff alternative (4)](blocks.md#minimum-and-preservation) assuming the two support minima, the upper bound at lost edges and support preservation at persistent edges. Its row model covers the two orientations of each edge.
* `thin` and `dichotomy` propagate the indicator through any finite expression of the allowed operators. The inductive structure follows [the earlier vertex-filter argument](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/Survival.lean), with the support comparison replacing the vertex comparison.
* `transfer` proves the signed per-term inequality for an increasing postprocessing map. It uses the raw change on identity branches and zero on ordered branches. The [previous summation proof](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/Orders.lean) gives the algebra of adding the inequalities, although its formal statement uses the old filter type.

These lemmas do not construct the graph, discharge the graph incidence hypotheses for all sizes, or verify the full rank and size arguments. Those are hand proofs. There is no independent review in this return.

## Structural replay

[replay.py](replay.py) checks the parent [graph fixture](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/fixture.py) and [profile functions](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/observations.py) byte for byte against `130336b17eb41dca57a89066423c218affb3a764`. It resizes the joined clique and adds twenty block masks. A mask identifies all old nonsupply labels seen by that block. Internal tripartite edges and supply incidences use their known multiplicities. The replay uses two histories, one even with a single step per schedule block and one odd with two steps, both with one center per list per step.

| $v$ | $d$ | Steps | Intact and deleted snapshots | Opposite edges counted directly | Incident support comparisons |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 1,572,864 | 48 | 3 | 6 | 17,574 | 22,596 |
| 3,145,729 | 96 | 10 | 20 | 234,290 | 150,520 |

* The block degrees matched across sides. Every old nonsupply label saw eight blocks. At every snapshot, bit-set unions tested every old nonsupply row for common blocks or common supply segments. Remaining present edges were checked by counting their common labels directly. The incident counts concern both orientations of the deletion and all old active common neighbors. The joined clique is handled by its size.
* At each step the two orientations used all eight relevant blocks as new observers. The two inequalities (6) passed all 208 cases, tested columnwise by unions and intersections. There were 2,288 tests of extra columns against the eleven old choices of candidate set per orientation and side block. Every such block missed at least one candidate. These are checks of the capacity conditions. They do not build the nested auxiliary graphs.
* All thirteen old main and reversed matching reference profiles matched the shifted tables. In the matching profile the insertion advanced the common count by sixteen and passed the induced threshold in [the old control](control.md#the-surviving-partners). Restoring the main edge on the deleted graph preserved the observed rows, class degrees and induced histogram at that partner. The static block additions to the exclusive lists are the same throughout. Both sizes passed the two numerical margins in (10)–(11).

The schedule sizes here satisfy the graph capacity bounds. They are below the asymptotic requirement in (7). These computations do not sample the permutation success probability or evaluate arbitrary tests.
