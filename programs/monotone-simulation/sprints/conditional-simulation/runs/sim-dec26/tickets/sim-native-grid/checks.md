# Verification and comparison

## What the checks establish

The [selection theorem](selection.md), [conditional covering loss](covers.md), [chain lower bound](uses.md), [complete and sparse comparison](comparison.md), [repair theorem](repair.md), [one-sided bound](answers.md), three constructions [(1)](array.md), [(16)](tails.md), [(18)](responsive.md) and [native transfer](native.md) are hand arguments. The formal files verify individual steps. Neither the information arguments nor the asymptotic claims, global wiring proofs and graph placement conclusions are formalized here. The parts using the [deletion profile (7)](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/deletions.md) require that earlier argument. Independent review and priority remain open.

Run the following in this ticket directory with Python 3. No nonstandard packages are needed.

```sh
python3 -B array.py
python3 -B selection.py
python3 -B repair.py
python3 -B expose.py
```

* [array.py](array.py) checks two incidence systems over four symbols including the field of order four, 13,824 insertions on seeded chains, 256 planted pivots, 12,000 weighted incidence comparisons and 94 dimension checks. The small system scales down the ranks and uses deterministic probe lists. Unused second-copy inputs can be omitted with their two transmitted wires.
* [selection.py](selection.py) checks the selection experiment on a complete two-by-two component with all vertex partitions, class and vertex coins, the 168 increasing Boolean functions and 12,376 covered pivot cases. It checks 4,096 character entries and 256 Gram entries on the sparse graph, plus 70,380 rectangle bounds for (12) on a complete four-by-four component.
* [repair.py](repair.py) checks 2,688 forced deletion identities and 13,608 fair restrictions by scaled integer probabilities. It checks 99 pair probabilities and the group collision bound on a three-by-three grid. Its high-rank control checks 6,912 insertions, 256 planted pivots and 64 transversal restrictions.
* [expose.py](expose.py) checks 9,600 insertions for the scaled four-copy construction in both graphs. Each of the 256 primary pivot cases has 18 successful repairs using a ready batch, 4,608 total. With extra copies fixed, it tests four specified changes per deletion, one possible new bit per probe column and avoiding all listed rows. An initial one-step gap between the regular count and the probe threshold allowed restorations. In the retained comparison, 368 of 1,024 such changes repair with the one-step gap. All 1,024 fail with a two-step gap. At side length four the two exported ranks are swapped to realize the latter gap. In the growing construction the probe rank stays below the tail ranks, and its distance from every regular count tends to infinity. This small test neither enumerates all changes nor estimates a limiting probability.

For Lean, start in the same ticket directory. The replay stops if the shared revision, toolchain or required compiled imports do not match. An interruption of the shared build was reported earlier in the run. All required imports were present for the checks here. No dependency update or restoration was used.

* [Grid.lean](Grid.lean) checks the weighted count implication in (6), charging changes on a chain injectively to increasing answers and the integer reserve for each step.
* [Selection.lean](Selection.lean) checks the double-incidence bound, aggregation of the exponential chord inequality given the pointwise and mean bounds, and the small-rectangle estimate in (12).
* [Repair.lean](Repair.lean) checks the finite rearrangement for forcing a particular deletion, the variance estimate in (14) and the disjoint family bound from avoidance and maximality.

The nine lemmas replayed together. The axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`, with `Classical.choice` absent for `GridBoundary.reserve`.

```sh
set -e
ticket="$PWD"
cd "$(git rev-parse --show-toplevel)/../math"
lib=".lake/packages/mathlib"
test "$(git -C "$lib" rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
test "$(cat lean-toolchain)" = leanprover/lean4:v4.19.0
for dep in Data/Real/Sqrt Algebra/Order/BigOperators/Ring/Finset Tactic/Linarith Tactic/Positivity Tactic/Ring
do
  test -s "$lib/.lake/build/lib/lean/Mathlib/$dep.olean"
done
export LEAN_PATH="$(printf '%s:' .lake/packages/*/.lake/build/lib/lean).lake/build/lib/lean"
for file in Grid Selection Repair
do
  "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "$ticket/$file.lean"
done
```

From the repository root the Markdown checks use `node graph/github_math.cjs` with the ticket Markdown paths and `node --test graph/test_markdown_math.cjs` with a temporary index including new files.

## Closest comparisons

* [Paturi, Pudlák and Zane, §2, Lemma 2 and Fact 3](https://cseweb.ucsd.edu/%7Epaturi/myPapers/pubs/PaturiPudlakZane_1999_cjtcs.pdf#page=9) give a shorter code from isolated coordinates. Forbid each local set of zeros forcing a required bit low by a positive clause. The resulting width-$`k`$ CNF has the same conjunction bit. At $`P/8`$ isolated directions, the direct counting estimate gives at most $`2^{-P/(8k)}`$ of the cube. Our additional logarithm uses more structure.
* [Gurumukhani et al., v3, Theorem 1.4](https://arxiv.org/pdf/2601.04072v3#page=4) count weight-$`t`$ solutions at width three under the promise of no lighter solution. Here width grows, a high word need not have minimum weight and even most present coordinates can be nonpivotal.
* [Lecomte and Ramakrishnan, v2, §3, Theorem 2](https://arxiv.org/pdf/2609.34029v2#page=7) allow tests of shifted block weights for distinct residues. These comparisons need not be increasing since increasing a weight can create a collision. Neither monotonicity nor conservation of all the outputs follows from that representation.
* [Cioabă, Lazebnik and Li, §1 and Theorem 2.1](https://arxiv.org/pdf/1402.3341#page=4) already give the change of coordinates to powers and the spectrum for the sparse incidence in (11). We use this known bound and supply a short character argument in the needed case. The new test concerns certifying many pivotal deletions even after grouping those vertices.
* [The strict product result](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/overlap.md#statement) allows arbitrary intersections but needs polynomial slack in the normalized product. [The previous use test](https://github.com/amcnamara/research-complexity/blob/0edd77db95f8bed55497a2ea80bb6c1729636f1c/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-blocks/reads.md) counts inner answers from both sides. The gain in (15) uses the small probability of two retained labels in one charged group while allowing joint access on the opposite side. [The earlier noisy prediction](https://github.com/amcnamara/research-complexity/blob/09b86a49884e4ee60cafe6a4fef7c6a65fe08d17/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-native-deficit/overlap.md) concerns the overlap of output supports at two words. The experiments here sample input stars independently of the supplied words, and charge a choice made later if it uses information beyond a transcript.

Program and historical index searches included overlapping partitions and pivotal deletions. The historical index was stale. Academic and primary searches included monotone depth-three majority, maximal independent sets in hypergraphs, threshold counting and Wenger graphs. A local broad hypergraph search was incomplete after reaching the DuckDB temporary space limit. The academic snapshot included S2AG computer science through 2026-11-10 with citing years from 2020, Crossref to arXiv through 2026-07 and arXiv metadata through 2026-12-25. Both directions of citation lookup were checked for `10.1109/SFCS.1997.646146`, `2609.34029`, `2601.04072`, `1402.3341` and `10.1016/j.jctb.2014.02.008`. Local records for coding and Wenger lacked outgoing references, and the width-three record uses an earlier title. The comparisons use the linked primary versions. No priority determination follows.
