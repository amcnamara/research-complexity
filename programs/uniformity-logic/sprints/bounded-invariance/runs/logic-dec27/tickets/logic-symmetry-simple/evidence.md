# Why the extra point matters

## The homogeneous case

In each [prescribed layout](layout.md) the nonisolated component has neither isolates nor a vertex adjacent to every other point of that component. The two long tips have distance greater than two. In particular every vertex in the component has a neighbor and a different nonneighbor there.

Remove the predicate for the first point. Every ordinary two-variable formula on such a graph depends only on the isolation status of the assigned points, their equality and their adjacency. For the induction, quantifying one name leaves at most one old point. If it is in the component, the other name can take that very value, a neighbor, a different nonneighbor in the component, or the isolate. With the isolate retained, the choices are itself and a nonisolated point. With no name retained both sorts are nonempty. These possibilities are identical at every step. Thus even within an encoding with trivial automorphism group, no unary formula in the unpointed language can separate any two points of the component.

This is the obstruction to replacing the old test of a loop by ordinary, unpointed colour definitions. The singleton $F$ changes the available predicates. At every nonisolated start, distances **from that particular singleton** identify the same structural markers. The comparison of the starting row to another row uses a second consequence of $F$. Its neighborhood is available as a unary predicate even inside another quantifier.

Actually duplicating a vertex in an incidence side is different from this logical indistinguishability. The two copies have equal neighborhoods across the block. If two rows agree, either copy as first point reveals a tie with a different row. If two columns agree, either as first point has another column with no distinguishing row. If the duplicated point is structural, the layout must still be realized with disjoint singleton positions, the prescribed paths and no remaining vertices outside the permitted data sorts. The [layout](layout.md#finite-controls) and [composed test](transfer.md#composition-control) attack these cases separately.

## Prior results and the first missing implication

* [Berkholz, Krebs and Verbitsky, journal record](https://doi.org/10.1145/2732409), [v4, Section 7, Theorem 7.1](https://arxiv.org/pdf/1212.2747v4#page=21) and [Lemma 7.2](https://arxiv.org/pdf/1212.2747v4#page=23) treat uncoloured graphs, normal kernels and collapse of two-variable alternation. A traversal marking one vertex is a genuine unary predicate in the evaluation. Taking a disjunction over its possible locations outside the evaluation is a further operation. The collapse on unpointed graphs does not implement this projection.
* [Kopczyński and Tan, LMCS 2018](https://lmcs.episciences.org/4465), [v5, Theorem 1.1](https://arxiv.org/pdf/1706.08691v5#page=2) transfer spectra over binary relations to bipartite graphs with a linear size transformation and the same number of variables when there are at least three. [Their Step 1](https://arxiv.org/pdf/1706.08691v5#page=7) uses a degree-one test with three active names. Here the extra point stays fixed through an evaluation. A three-variable sentence allowing it to be rebound is a different resource. A spectrum statement alone also omits the labelled multiplicities required here. No bipartiteness of our whole graph is claimed.
* [Alecu, Atminas, Lozin and Malyshev, Algorithmica](https://doi.org/10.1007/s00453-022-01019-6), [v1, introduction](https://arxiv.org/pdf/2104.04471v1#page=1) give the neighborhood inclusion description of chain graphs and its connection with order. We use that standard structure. What needs checking in this setting is that pointed tests force every cut exactly once and can select immediate neighbors while using just two names.
* [Kuželka, v1, Theorem 1(ii)](https://arxiv.org/pdf/2609.32959v1#page=2) supplies the fixed universal tally count. Factorial correction already appears in [Kuželka, v2, Theorem 4](https://arxiv.org/pdf/2608.30580v2#page=14), where unary function terms permit shifts and additional relations record the computation. Our varying start is unary relational, with no function term. [Bednarczyk, Kojelis and Szymański, v1, Observation 4.2](https://arxiv.org/pdf/2610.20937v1#page=9) use adjacent exchanges for invariance. Here a change at the first exchange suffices. When $`n\ge2`$, a graph with $b$ true starts has $`b(n-b)(n-2)!`$ true traversals losing truth on that exchange. Summing these multiplicities would change the requested count.

The shared graph search covered successor invariance, projection and model counting, two variables on graphs, spectra over binary relations, half-graphs and chain graphs, and Lean entries for inclusion and strict linear orders. Consulted the local, program, library and paper collections and the title, citation and reference indexes for the new graph comparisons under preprint and journal identifiers. The local S2AG computer science v2 snapshot is dated 10 November 2026, citing papers from 2020, arXiv release 316 with metadata through 25 December 2026 and July 2026 Crossref links. Some citation and reference lists were empty even at the published identifiers. Historical vectors were stale and the shared programs collection also reported stale vectors during one search. Version locators above refer to the actual preprints read. No exhaustive comparison of journal revisions or subsequent work is claimed. Priority is open.

## Pinned local dependencies

* [SYMMETRY's binary support count](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/result.md) at `b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6` used loops to split the table and the two directions of cross edges for matching and bits. Dropping the loops there leaves no enabled start. Symmetrizing those edges also identifies entries with unrelated roles. The present proof retains the complement count, the [subformula induction](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/projection.md) and [clock accounting](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md). It replaces the entire graph interpretation. The row bits now use markers, so even the [labelled history variant](https://github.com/amcnamara/research-complexity/blob/b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-support/clock.md#history-count-on-two-orders) would require no minimum row count for storage. For that source the queried size would be $`s_r+6(t+1)(2t+1)`$ with its own $r$.
* [SYNTH's pure two-order source](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/result.md) at `1c40eff9c4cafd828760b547b0fee358d5b69715` is the one used in the [main statement](result.md). [CHECK](https://github.com/amcnamara/research-complexity/blob/04bc5a11bd82c246c0b99aba36e031b081b86152/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-orders/review.md) at `04bc5a11bd82c246c0b99aba36e031b081b86152` confirmed the exact indexed history map and other specified statements. That review leaves the new graph transfer and the fixed-query hardness application for separate review.

## Replay from the repository root

```sh
set -e
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
t=$d/logic-symmetry-simple
for file in incidence layout transfer accounting
do
  python3 -B "$t/$file.py"
done
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$t/Incidence.lean")
node graph/github_math.cjs "$t"/*.md

git diff --exit-code 1c40eff9c4cafd828760b547b0fee358d5b69715 -- "$d/logic-synth-orders"
git diff --exit-code b6b8b3e10e682a0015316a7bc9e0d23ee7a76fd6 -- "$d/logic-symmetry-support"
python3 -B "$d/logic-synth-orders/rows.py"
python3 -B "$d/logic-synth-orders/blocks.py"
python3 -B "$d/logic-symmetry-support/timing.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true -j1 "../$d/logic-symmetry-support/Columns.lean")
```

The [incidence](incidence.md#replay), [layout](layout.md#finite-controls) and [transfer](transfer.md#composition-control) notes give exact coverage. [accounting.py](accounting.py) compares inclusion-exclusion with a recurrence partitioning all graphs by their set of vertices of positive degree through size 101. It checks the factorial conversion at seven sizes of the example and all start sets through six vertices. The pinned source controls also passed, including the duplicate-index, row damage, block, timer and lookup tests. The two Lean files cover the cut and extremum lemmas and the earlier abstract lookup and column induction, respectively. Reconstruction, macro expansion, arithmetic complexity and the full reduction remain hand proofs.

**Next decision.** For independent review, try to make two legal decompositions of a graph with distinct centers by varying the start. Also challenge the counting factor by interchanging repeated column patterns or the two orders when they agree. A separate question is whether all graphs contributing to support can be required to be connected **and** have connected complement. Complementation handles connectivity alone. The present switch needs an isolated vertex on one side of that choice.
