# Reproducing the checks

CLOCK · [squares](squares.md) · [isolate classes](boundary.md)

From the checkout root, using Lean 4.19.0 and the built Mathlib tree at [c44e0c8](https://github.com/leanprover-community/mathlib4/tree/c44e0c8ee63ca166450922a373c7409c5d26b00b), run

```sh
set -eo pipefail
base=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
here=$base/logic-clock-squares
parent=$base/logic-symmetry-degree
git diff --exit-code 65c92b2356fd6c203e4bb7815879cd642ee42c06 -- "$parent"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  for f in Balance Grid Multiples Failures
  do
    "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$here/$f.lean"
  done
  "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "../$parent/ClosedRows.lean"
)
for f in boundary partial replay
do
  python3 -B "$here/$f.py"
done
for f in histories squares integration
do
  python3 -B "$parent/$f.py"
done
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal coverage

All fifteen named results printed in the four local Lean files checked with axioms contained in `propext`, `Classical.choice` and `Quot.sound`. Trust was zero and warnings were errors.

| File | Formal conclusion | Hand inputs |
|---|---|---|
| [Balance.lean](Balance.lean) | Correct isolate count, exactly one corner, full coverage, every eligible position voting and the total size | Disjoint parsed cells, tail sizes, guards, balance and a corner when every cell has a vote |
| [Grid.lean](Grid.lean) | The map from period coordinates is bijective. A zero in each row and column, unique in each, forces the side lengths equal and determines the cell count. | The two injective commuting maps, mark invariance, a unique joint mark, marks on all cycles and the zero condition |
| [Multiples.lean](Multiples.lean) | The exponential schedule misses one of the first $n+5$ multiples of each positive $n$ under any strictly increasing map. The residue query is exact on an additive set. | The sparse schedule bound and, separately, additive closure on the relevant sizes |
| [Failures.lean](Failures.lean) | The surplus inequality gives more live corners than dead cells. One scan endpoint determines the entire address. A clean corner gives finite live rows. The seam tests align consecutive widths and final flags. | Vote bounds, injectivity on live sources, interpretation of the scans, commutation and the mark checks |

These statements do not implement the entire formula or machine compiler. The [port interpretation](corner.md#changing-the-cell-test), derivation of rule hypotheses, exact computation histories, complexity transfers and literature comparisons are hand arguments. In particular `Grid.lean` applies directly to the one-corner theorem. A surviving rectangle amid failed cells uses the separate scan argument in `Failures.lean`.

## Pointed graph replay

[pointed.py](pointed.py) reads the first point from adjacency, the finite alphabet and the local test. It propagates terminal-depth predicates as bits, checks singleton walks, and verifies all cell positions, tips and joins. [replay.py](replay.py) imports the pinned generator, local table fixtures and a control reader after checking their digests. The new reader gets no vertex coordinates from the generator. Tests use restricted fixture alphabets. They instantiate the unary set computations without expanding the full text of the two-name formula.

* Of 568 graph tests covering 192,293 first choices, ten were balanced. All expected sets and counts matched. A common two-tape table allows an initial stop and distinct chains of one and two transitions. It uses 13 fixture letters and $c=195$.
* For $`1+4+4=9`$ cells, the combined graphs were tested at **the very sizes** 3,510 and 3,512 at which genuine side-three squares succeed. For $`1+1+1=3`$ cells they were tested at sizes 1,170 and 1,172 in a gap. In each one-isolate example one additional edge on two fresh points restored the size after shortening three tails. All four combined graphs had $`2b-n=-4`$.
* The original cell test balanced a single square and its disjoint double. Both new tests rejected the double. They also rejected two valid squares sharing the allowance, both disjoint and joined across cuts. The replay covered zero through four isolates, missing flags, unmarked cells, an initial symbol error, a bad carry, a spare edge and a triangle. Removing the nonneighbor guard allowed just an edge and two isolates to balance in the two-isolate variant.
* For a singleton square all 397 edge deletions across the two versions and 128 sampled insertions preserving the degree cap were rejected. Sampling used $`(13a+b)\bmod251=0`$ for increasing endpoint indices $a,b$.

## Boundary controls

[partial.py](partial.py) enumerates live subsets and pairs of permutations through four cells, with flags preserved across the corresponding live edges and at least one live corner. This covers the restrictions of partial injections, with repetitions from distinct extensions. It checked 155,349 systems for address uniqueness, recording 62,674 dead endpoints. Of the systems, 20,307 forced a clean corner by the count alone. With the extra seam and commutation tests, 53,073 clean rectangles had the asserted edge alignment. The tests also exhibited a failure when two live edges merge, and the six-cell examples without one of the seam checks. Ten shuffled surplus graphs covered 9,548 starts and six balances. Two valid copies could pay for four isolates and a spare edge.

[boundary.py](boundary.py) checked 80 timer durations, 29,497 truncated additive sets with cutoffs, and 181,924 residue queries. Negative controls show that a finite exception or a second additive class can give a wrong period. Using the earlier type refinement, 3,472 first choices agreed after adding a different summand within class zero or within the at-least-three class. Six tests with one or two isolates detected duplication.

I also reran [the parent checks](../logic-symmetry-degree/evidence.md#finite-controls) for signs and digits, histories, integrated graphs and the three `ClosedRows.lean` statements. They passed, including 4,009 cut systems with a surviving unmarked part before the row test, 4,094 single-field history changes, and 70,800 starts on 25 graphs for the unmodified integration. These are finite controls. Independent review of the strengthened claims remains open.
