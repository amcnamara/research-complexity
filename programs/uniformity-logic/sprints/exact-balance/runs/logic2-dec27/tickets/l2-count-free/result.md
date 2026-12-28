# Exact feasibility without the inventory in single exponential time

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate · [the three tests](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md) · [earlier orbit bound](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/result.md)

**Yes for all three tests.** The reduced rational systems represent every feasible family up to simultaneous averaging over names. In particular they retain the exact top-level probabilities of every invariant feasible family. One cannot achieve this by keeping a single corner fixed and then dropping it. Even in a family supported answer by answer on a single genuine square, a positive observation one query short of the limit can have **no** corner extension.

## Bounds and hypotheses

Use the [fixed universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans), original one-isolate compiler and its multiplier. For a fixed positive integer $C$ take
```math
 j\ge1,\qquad s=2j+4+(j+2)^d,\qquad n=2cs^2,\qquad
 A_*\log_2 n\le k\le\min(n,C(j+1)).
```
Here $`A_*=4\cdot10^6(c+2)`$ suffices. The tests use nonnegative consistent laws on sets of up to $k$ actual names, including all named induced ball edges through the fixed radius and the joint preorder on queried checked roots. There is no inventory. The extending graph for one answer must reproduce all its balls together. It may change with the answer. The isolate is fixed at name one. Let $B$ be the formal sum of votes and $L$ the expectation evaluated term by term, including repeated indices.

| Additional requirement | Permitted renamings beyond the isolate | Support argument |
| --- | --- | --- |
| Exactly the first half of the names win when queried | Permute the two other classes separately | Conditional incidence count |
| $`L[(n-2B)(n+1-2B)]\le0`$ | All other names together | Nonnegative defect terms |
| $`L[(B-n/2)^2]=0`$ | All other names together | Logarithmic cut inequality followed by the split argument |

For **each** version the cost including construction is
```math
 2^{O(k)}\mathrm{poly}(\log(n+2))
```
bit operations from the numerical size and level. Include reading the unary input for the requested $`2^{O(k)}\mathrm{poly}(n)`$ bound. Constants depend on the fixed implementation and $C$. For fixed winners and for split the cost bound holds down to $`k=2`$. For the third, the stated lower cutoff ensures the [strip budget and four more places](corners.md#the-scalar-tests-agree-on-every-table), since $`l+2\le34+2\log_2 n`$. The finite exceptional sizes and bounded levels can use the unpruned list.

For sufficiently large schedules in the range, **every feasible family** has at least $`2^{k-2}`$ distinct positive orbits on exactly $k$ queries. There is a single effective list of $`2^{O(k)}`$ orbits through this level for each version that covers the union of all positive supports. Listing all locally admissible candidates before exclusions can still cost $`2^{\Theta(k\log(k+1))}`$ orbits. The lower bound concerns explicit listings, even when restricted to the positive entries of one family.

## Proof and adverse test

1. [Corner mass](corners.md). The diagonal of the tied-root count and its first-column part force a positive corner extension of **any** positive observation with three places to spare. This avoids assumptions on the fate of a path under conditioning on some preferred corner. As a separate consequence of the [reviewed cut inequality](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md), the two scalar tests have exactly the same feasible families at these logarithmic and larger levels for sufficiently large sizes. Subtract the joint masses with all possible corners on the smaller tables. Any nonzero residual would itself have to support a corner.
2. [Returns](paths.md). A short vertical return to a tie exhausts the classes of every extension. Adjoin a corner on this small observation and count the classes in two ways. Their number must be $s$. To exclude a horizontal period $`p\le k/1000`$, two successive circuits and selected vertical representatives suffice, at most $`14p+103`$ queries. Thus the small coordinate descriptions from the earlier orbit argument apply without a change of measure. To get the positive lower bound, start in the first column and replace selected roots by their horizontal successors, one at a time, preserving each rank.
3. [Enumeration and exact equations](cost.md). Two-block restrictions encode all name coincidences without assuming a globally consistent choice of coordinates. The cyclic rank bound survives even on a full observation by keeping witnesses from both arcs on a smaller restriction. Closing the list under deletion permits extension by zero. Use a probability per named answer, reserve each new centre, and fill ordered slots by binomial coefficients. Equations (7)–(10) include visible names, repeated indices, both orders of distinct centres and the isolated winner.
4. [Last restriction](last.md). Change just the level-$`k`$ labelling experiments by alternating signs on disjoint sets of substitutions. All proper restrictions remain the original uniform labelling laws. The conditional corner sum on the same $`k-1`$ queries can be zero or two. In the fixed-winner case unit corner mass through $`k-2`$ is sharp. In the scalar cases the conditional vote sum itself can move by one. Requiring the conditional half-total one place from the top would delete feasible scalar laws. The proof needs no such constraint.

## Decision and controls

At $`k=\Theta(\log n)`$ in the specified range **there is no remaining polynomial bit-cost obstruction for feasibility**. The problem is the implication from such low-level feasibility to existence of one balanced graph. The [reviewed equivalence](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#levels-and-costs) uses $`k=\min(n,C(j+1))`$ for a sufficiently large effective $C$. At that level the present representation costs $`2^{O(j+1)}\mathrm{poly}(n)=2^{O(n^{1/(2d)})}`$ on the schedules. It supplies no unary polynomial bound at the sufficient level. No simulation of a branch or extraction of a history is used to compress a family.

There is specific contrary evidence for the lower level. **Conditional on** the [earlier rejected physical parity family](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#one-family-of-rejected-frames), along $`j_a+1=J2^a`$ the letter laws work through a positive constant times $`j_a`$. [Named patches](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/graphs.md#pushing-the-laws-forward) use at most $`(2R+1)^2`$ letters per centre and deterministic slot names. The names already fix each root's row. Including comparisons between those coordinates preserves restriction and needs no further letters. All queried votes are prescribed, so both scalar rows hold too. This would give rejected schedules passing every logarithmic level with any fixed leading constant. The cost proof does not depend on this construction.

Even on the [immediately accepting universal frames](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/controls.md#an-accepting-frame-and-genuine-uncertainty-in-the-rank) the positive lower bound and last-restriction example both apply. A fixed prefix and a power-of-two check on the quotient of $`j+1`$ recognize that subfamily. Also take the [stationary waiting control](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/precision.md) with its own fixed compiler constant. Its state toggles each step and it can stop in state zero. Exactly the odd sides are accepted, and on the sampled sides this is just odd $j$. The same graph arguments and both examples apply there at arbitrarily large accepted sizes. They price the representation alone. They give no lower bound for arbitrary procedures given only the size.

## Prior comparisons

* [Bödi, Herr and Joswig, v2, Proposition 13 and Theorem 15](https://arxiv.org/pdf/1012.4941v2#page=5) give invariant averaging for linear programs. [Grohe, Kersting, Mladenov and Selman, v2, Lemma 7.1](https://arxiv.org/pdf/1307.5697v2#page=17) reduce by equitable partitions. [Aspvall and Stone](https://www.sciencedirect.com/science/article/pii/0196677480900024) give the polynomial bit bound used after construction. The extra work is generating a small enough list before building the matrix. In [Faenza, Verdugo, Verschae and Villagra, v1, Theorem 1.1](https://arxiv.org/pdf/2511.07766v1#page=2) high transitivity is on the coordinates of an integer-empty polytope. Here transitivity on names does not even give transitivity on single-centre ball answers. We have no such presentation satisfying that theorem.
* [Burer and Letchford, Proposition 12, equation (7)](https://sburer.github.io/papers/037-miqp.pdf#page=14) supply the split polynomial on the integer lift. The cut bound for these incomplete laws is additional. [Karlin, Mathieu and Nguyen, Theorem 13](https://arxiv.org/pdf/1007.1283v1#page=7) use a semidefinite hierarchy with vanishing subset moments to decompose a projection. Here positivity of the subtracted tables follows from a graph inequality after conditioning. We do not decompose the whole family into global witnesses.
* [Ghorbani, Kamali, Khosrovshahi and Krotov, v2, Lemma 4](https://arxiv.org/pdf/1810.02296v2#page=6) record the classical product of differences underlying the last-level example. Here the substitutions must preserve every named vertex and comparison left after deletion, and simultaneously affect all possible ways of reading a corner.

I checked the pinned parents, searched the program and history by symmetry reduction, conditional cardinalities, corner masses, marginal laws and trades, and compared primary statements and sampled both citation directions by preprint and publication identifiers. Local coverage included S2AG CS v2 of November 10, 2026 with citing years since 2020, July 2026 Crossref links and arXiv release 316 through December 25. Historical search vectors were stale. Some indexed references were empty, and edition matching and forward coverage remain incomplete. Priority is open.

## Reproduction and status

[trade.py](trade.py) checks 449,280 label assignments. [extensions.py](extensions.py) checks 21,806 restriction rows plus scalar coefficients. [Mass.lean](Mass.lean) checks five finite implications used in the proof. Their printed axioms are subsets of `propext`, `Classical.choice` and `Quot.sound`. I also replayed the pinned [cut checks](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/cuts.py), [cut algebra](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/CutSquare.lean), [rank lemmas](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/Ranks.lean) and [overlapping blocks](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/blocks.py). These computations support specific steps. The graph transfer, budgets, disjoint substitutions and cost analysis are hand proofs awaiting independent review. First test cancellation when the extra name is already inside another ball, then test the two-block reconstruction when different auxiliary extensions disagree.

Replay from the repository with Python 3, Lean 4.19.0 build `6caaee842e94` and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free
python3 -B "$D/trade.py"
python3 -B "$D/extensions.py"
(
  cd lean || exit
  export LEAN_PATH="$`(find "`$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$`HOME/.elan/bin/lean" --trust=0 -j1 -DwarningAsError=true --stdin < "../`$D/Mass.lean"
)
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```
