# Evidence and replay

The area bounds are hand proofs. The checks below concern particular steps and adverse examples. No formal or independent verdict on the full result is claimed.

## Finite controls

* [Pins](pins.py) enumerates all 1,464,320 choices of nine free edges and seven binary pins in a complete bipartite graph of side four. It identifies the six matching minterms of a complete bipartite graph of side three up to variable naming and checks every other physical witness projects to a superset of one of these. All 528 qualifying patterns recover the six stars after contraction. In 224 patterns some high pin occurs in no optimum witness. A second graph has two copies sharing a pinned component, 864 optimum witnesses, 24 used pinned edges and one common contracted vertex. The [repeated-variable control](pins.md#shared-contracted-vertices) preserves six masks but only four occur at minimum cost.
* [Local geometry](geometry.py) distinguishes all 3,578 reduced projective words through length 18 and checks 27,912 instances of the translation identity (6). At radii two on moduli 41 and 64 and three on 71 and 128 the maximum pairwise collision counts are 41, 256, 71 and 512. These deliberately short tests of the counting inequalities do not estimate asymptotic exceptional mass.
* [Levels](towers.py) uses integer arithmetic in the golden ratio basis and squared comparisons for rotation, rounding and signed digit choices. It checks two disjoint squares at each side 3, 6, 11, 17 and 31. All 22,656 directed moves, including 11,328 wraps, reach the required endpoint. The largest absolute correction coordinate is two. The maximum counts per point are 22 operation starts and 16 walk visits. The test checks uniqueness of the level and transverse row given the operation and move type. It uses selected centers verified by a separation bound. It does not test the density argument with random cells.

## Lean coverage

| File and version | Checked conclusion | Inputs left to the hand proof |
|---|---|---|
| [Face.lean](Face.lean), 4.38.0-rc2 | `MatchingFace.step` and `directions` give a common two-sided positive step and the projected kernel equality, the second equality of (2). | Positive averages, the optimality and lift hypotheses for nonnegative degree solutions, decomposition, conservation under contraction and recovery of the graph. |
| [Cuts.lean](Cuts.lean), 4.19.0 | `AreaCut.prune` proves the discard stays below one quarter for every supplied sequence of cuts. `charge` derives the physical cost inequality from the core, expansion, congestion and cut estimates. | The test graph, the expansion and boundary inequalities, the affine lift, the partition and the diameter argument. |
| [Levels.lean](Levels.lean), 4.38.0-rc2 | `OrbitLevels.pullback` proves the inverse-action recurrence. `transverse_bound` proves the geometric bound four. `row` proves uniqueness with spacing 20. | The separated squares, the matrix and digit choices, the wrap count, the full traffic proof, the local lemma and conversion to slots. |

The final charge uses the **pruned** expansion rate. For $n$ original vertices, $w$ physical vertices and depth spacing $d$, the number of core vertices is at most 768 times the crossing count by (9). This gives $`dn\le 2903040w`$ when the physical cut has at most $`105 w/d`$ edges. A first formal version used 192 in place of 768, which would require the full pre-pruning expansion. The final version weakens the hypothesis by the required factor four.

All seven declarations passed with `--trust=0 -DwarningAsError=true`. The output of `#print axioms` lists `propext` alone for `pullback`, `propext` and `Quot.sound` for both `AreaCut` theorems and those two plus `Classical.choice` for the other four. No Lean claim covers the entire asymptotic theorem or the circuit transfer.

## Replay from the repository root

The run used the repository's Lean 4.19.0 toolchain and the built cache from the [pinned replay](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py) of [CSLib Frontier](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier). The latter supplies the Mathlib environment for the two files above. For a fresh replay use Python 3.12 or newer with Git, curl and elan on the path.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area"
python3 -B "$ticket/pins.py"
python3 -B "$ticket/geometry.py"
python3 -B "$ticket/towers.py"
(cd lean && LEAN_PATH='' lean -t0 --trust=0 -DwarningAsError=true "$ticket/Cuts.lean")
scratch=$(mktemp -d)
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import / {print $2}' "$ticket/Face.lean" "$ticket/Levels.lean" | sort -u)
  for file in Face.lean Levels.lean
  do
    lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/$file"
  done
)
```
