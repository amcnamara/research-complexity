# Verification and replay

The full result and the fixed-cap extension are hand proofs. None of the computations is used to extrapolate a density or expansion constant.

## Finite tests

[Switch tests](switches.py) exercise several distinctions in the argument.

* On four rooted trees of orders 1, 3, 5 and 6, all nonempty choices of sites and all flag assignments pass 5,082 truth-table checks of [the cycle cover](switches.md#independent-disjunctions-on-local-groups). The program enumerates the unsplit covers and checks that the available minimal supports are precisely the individual site flags. It does not construct the very large port expansion.
* A four-layer chain with four choices per layer records the parity of earlier symbols. Each choice after the first has an occurrence in each state. Every word has a clean path. Of 256 words, retaining just one occurrence per name keeps between zero and 64, with mean 32 over all 4,096 choices. Thus even the clean test should allow a different representative for the same name in different witnesses. This is a test of the word count on the layer transitions.
* A ring with two marked rows per group has maximum degree three. Each row has one edge for each of the two names, to separate columns. One auxiliary row per marked row can fill its spare column or reach into the next pair of columns. Each pure word has to use both occurrences in each group. Other witnesses can mix the names. For two through six groups the program enumerated 17, 65, 257, 1,025 and 4,097 matchings. It starts with the two opposing witnesses, one with cyclically shifted auxiliary edges. For six groups all six columns initially have a discrepancy somewhere. Adaptive choices reduce the numbers of differing rows from six to three, then two, then zero. The last check finds distinct common nonzero rows for the columns in each example.
* In a complete bipartite graph of side three, use the two diagonals of a two-by-two block as the two names, each used twice. Set the other five edges high. Two pure doubled witnesses exist. The other four matchings use single occurrences. All pinned edges together are connected, so the contracted incidence columns vanish despite the presence of doubled witnesses. A nonzero kernel coefficient lifts to a circulation bounded by two. This illustrates why the singleton bound in [the perturbation argument](rank.md#rank-despite-mixed-witnesses) concerns **all** perfect matchings.

[Circulation tests](lifts.py) enumerate all residue matrices with zero modular row and column sums on complete bipartite graphs. The independent entries are those outside the last row and column. Each lifted matrix is checked for the right residues, zero integer margins and the edge bound. Each is also used to perturb the average of all permutations in both directions.

| Side | Modulus | Circulations | Failures of taking least absolute residues separately | Lifts attaining the edge bound |
|---|---|---|---|---|
| 3 | 3 | 81 | 50 | 65 |
| 4 | 3 | 19,683 | 17,312 | 19,065 |
| 3 | 5 | 625 | 408 | 369 |
| 3 | 7 | 2,401 | 1,590 | 1,105 |

Cycle rounding passed on all 22,790 cases. This tests the rounding step on both larger degrees and a range of moduli. It does not establish the nullity estimate by enumeration.

## Lean coverage

[Deficit.lean](Deficit.lean) uses Lean 4.19.0 and Std. `Repeated.coefficient`, `support` and `sparse` convert the modular discrepancy to the support bound from a budget on the two integer deficit sums. `progress` checks the decrease of active rows under the merging hypotheses. `paths` checks the final rank constants given the independent coordinates and a nonzero determinant term. All five declarations report only `propext` and `Quot.sound`.

[Averages.lean](Averages.lean) uses the pinned Mathlib environment below. For clarity on the scaling, let $Q$ be the list length in (4). Double the sum of its matching matrices, then add or subtract the integral lift. Each result is a nonnegative integral matrix of degree $`2Q`$. Hall's condition and removal of one matching at a time decompose each into $`2Q`$ matching matrices. This is the integral form of the two perturbations in [the rank proof](rank.md). The two lists need no pairing of individual matchings.

* `GroupCounts.column` and `average` prove the positive deficit estimate (6) after clearing denominators, from the individual matching counts.
* `GroupCounts.both` takes these two arrays of counts. Its `pure` premise bounds their combined column totals using the original pure list. Its `lift` premise identifies the difference of totals as twice the signed displacement. With the modulo-three residue this yields (7), including the factor four, directly from hits and the singleton caps.

These three report `propext`, `Classical.choice` and `Quot.sound`. All eight declarations passed with warnings as errors and trust level zero. The Lean files do not prove the graph reductions, shattering, existence of matching decompositions, circulation lifting, linear algebra selection, expanding subgraph construction or spatial charge.

## Commands from the repository root

Use Python 3.12 or later, Git, curl and elan on the path. The run reused the built cache of the [pinned replay](https://github.com/amcnamara/research-complexity/blob/ffae9cd401d69024dd71ee27d32d163ac8db9d04/programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py) with [CSLib Frontier](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier) and Lean 4.38.0-rc2 for `Averages.lean`. It imports only Mathlib. The following sets up a fresh scratch directory for that part.

```sh
set -e
ticket="$PWD/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-repeated"
python3 -B "$ticket/switches.py"
python3 -B "$ticket/lifts.py"
(cd lean && LEAN_PATH='' lean -t0 --trust=0 -DwarningAsError=true "$ticket/Deficit.lean")
scratch=$(mktemp -d)
python3 -B programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-host/replay.py "$scratch"
(
  export ELAN_HOME="$scratch/elan" LAKE_CACHE_DIR="$scratch/lakecache"
  export MATHLIB_CACHE_DIR="$scratch/mathcache" LEAN_NUM_THREADS=3
  cd "$scratch/frontier"
  lake build $(awk '/^import / {print $2}' "$ticket/Averages.lean")
  lake env lean -R "$ticket" --trust=0 -DwarningAsError=true "$ticket/Averages.lean"
)
```
