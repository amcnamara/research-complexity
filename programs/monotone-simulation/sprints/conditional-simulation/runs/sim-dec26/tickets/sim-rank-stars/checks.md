# Checking local orders and the rank induction

**Scope.** These checks address the deterministic implications in [the star lemma](rows.md) and [the repeated steps](blocks.md). The two probability arguments, the wiring prices and the application of the earlier packing lemma in [the mixed case](mixed.md) remain hand arguments. No independent review is claimed.

## Lean 4.19.0

* [Rows.lean](Rows.lean) works over any linearly ordered value range. `beforeFresh` proves the cardinality bound on losses given a monotone local map, nested sets and an injective zero-based index respecting strict deletion order. Use the first added neighbor as the fresh element. `selectPair` takes the summed row loss budget for each selected test and proves there is a single pair of distinct offered vertices preserving both endpoint values for every test. It counts all losses among final neighbors. The estimate by $`X_a`$ in the row proof bounds even this larger count, since a loss must precede every fresh neighbor. The arithmetic input is twice the total allowed directed losses below the off-diagonal pair count, as supplied by (4).
* [Blocks.lean](Blocks.lean) models the level of each vertex in the two disjoint groups of (5). `refill` identifies the end of one block with the opposite group's starting state, including odd block indices. `obstruction` checks all the availability counts and the induction to contradiction for any prefix length and retention flags. It assumes the response step with two vertices advanced from each group, nondecrease of rank and a strict rise at each retained hit. Use the graph rank on admissible level functions and extend it arbitrarily into the same range elsewhere. The graph realization and implication giving the strict rise are by hand. The first block of the noisy variant (7) has a separate filler rule outside this formalization.

The two row declarations and `obstruction` printed `propext`, `Classical.choice` and `Quot.sound`. The refill declaration printed `propext` and `Quot.sound`. Replay with the sibling Mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

## Finite checks with Python 3.14

[rows.py](rows.py) enumerates all 168 increasing Boolean tables on four neighbors. Adding unordered pairs with repetition gives 7,581 distinct increasing three-valued tables. Every such map is a sum of its two upper cuts. With multiplicity over the generating pairs, 397,488 choices of a nonempty proper old row and an old neighbor to delete gave 31,812 losses. Each was strictly earlier in the final deletion order than the first added neighbor. In 7,908 trials an individual summand dropped but the total survived. With one center at $`v=9`$, the script checks the two separate conditional uniformity claims on 1,680 core and permutation choices, giving eight final-row classes and 280 core-and-final-row classes.

[blocks.py](blocks.py) exercises three seeds at each of $`v=207,208`$, in both schedules, with scaled batches $`m=4`$. Each fixture first fixes nine tables of overlapping weighted and subset cutoffs at all vertices. At a simulated hit, three tables are chosen successively to exclude as many remaining candidate pairs as possible at that choice. The guard is a true raw triangle from the list of all triangles. The checks include the fresh rows, initial weight, four advances or first-block fill, heavier no weight, all ordinary degrees and all chosen local values. A bipartite outside and at least three missing core neighbors per outsider certify uniqueness in the noisy examples. In these examples the script also pays for lost triangles by counting distinct newly gained ones using one new cross edge each.

| Schedule | Hits | Omissions | Overshoots | Candidate pairs excluded by scores | Local value checks |
|---|---:|---:|---:|---:|---:|
| (5) | 500 | 183 | 175 | 195,239 | 311,253 |
| (7) | 201 | 44 | 67 | 77,992 | 125,139 |

These are finite examples. The hit flags are supplied, without assuming a full rank exists. The noisy fixtures have the prescribed total initial weight and deliberately chosen exterior structure. They exercise one bounded-arity score, counting all triangles. The full packing argument is separate.

```sh
set -e
d=programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-stars
python3 -B "$d/rows.py"
python3 -B "$d/blocks.py"
for file in Rows Blocks; do
    sourceFile="$PWD/$d/$file.lean"
    (cd ../math && test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b &&
        ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$sourceFile")
done
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
