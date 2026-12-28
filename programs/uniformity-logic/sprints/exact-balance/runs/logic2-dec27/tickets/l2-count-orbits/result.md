# Counting row comparisons in the named ball test

COUNT · [realization](../../../../../../OBLIGATIONS.md) · candidate · [parent test](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test)

**Simultaneous renaming leaves factorially many local answers. Consistency permits a list of single exponential size for the same feasibility problem, even with the inventory fixed.** The saving comes from proving that every omitted probability is zero in every feasible family.

Fix the one-isolate square compiler with its original multiplier, the specified physical scans, ball radius $R$ and any fixed positive integer $C$. Use the scheduled sizes
```math
 j\ge1,\qquad s=S(j)=2j+4+(j+2)^d,\qquad
 n=2cs^2,\qquad k=\min(n,C(j+1)).
```
All constants in costs may depend on this fixed implementation. Input is unary. The group fixes the isolated winner and independently permutes the other winners and the losers. A single permutation acts on all names, including query centres, and carries their comparisons along. The counts below are through $k$ queries, for all sufficiently large schedules under the indicated hypotheses.

| Domain being listed | Number of orbits |
| --- | --- |
| Locally admissible answers before the probability equations | $`2^{\Theta(k\log(k+1))}`$ in the worst case, even at the actual inventory of any accepted schedule |
| Genuine balls from one balanced square, with arbitrary locally valid comparisons on the queried roots | Still at least $`k!`$ |
| Answers from any one balanced square with **its own** order | At least $`2^k`$, at most $`2^{O(k)}`$ even in union over squares |
| Positive answers of any one feasible family | At least $`2^{\lfloor k/5\rfloor}`$, at most $`2^{O(k)}`$ even in union over feasible families and inventories |

The last row counts orbits that meet the support. The list used for feasibility is an effectively generated superset of this union. Nothing requires deciding which entries actually have positive mass.

## Exact bit cost

1. [The quotient and its coefficients](quotient.md) give the simultaneous graph extension test, orbit generation, canonicalization and all linear equations. Use one variable per orbit for the probability of a particular named answer. One-name extensions contribute with multiplicity, including when the name is already visible. Condition also on the comparisons. For $N$ variables there are $`O_R((n+1)N+1)`$ rows with $`O_R(\log(n+2))`$ bits per coefficient. Enumerate admissible integer inventories separately at polynomial cost in $n$. Constructing the full list and testing exact rational feasibility over these choices costs $`2^{O(k\log(k+1))}\mathrm{poly}(n)`$ bit operations. The matching lower bound on list size uses pairings of losing rim vertices that preserve **every** induced edge and the same strict order.
2. [Short paths in positive observations](paths.md) explain why arbitrary identifications cannot persist. Tied rows have conditional mass $s$. A short vertical return to a tie would visit every observed class. A short horizontal period would give too many uncut rows of a bounded circumference, contradicting the signs or the digit sums. Small connected readings therefore admit local coordinates. Retaining witnesses on both arcs bounds the cyclic distance between observed ranks along a displayed path, even in a full observation.
3. [Encoding support](support.md) records the positions and edges in a connected reading by a traversal, with a linear total cost for rank changes. At the full level there may be no spare query. Partition large components into a bounded number of connected blocks and encode each overlapping pair from a smaller restriction. Align only their observed graphs. The witnessing coordinate choices may disagree. This covers all positive answers, and closing the resulting list under deletion allows extension by zero in the reverse direction.
4. The reduced system, including list generation, testing every inventory and exact feasibility, takes
```math
 2^{O(k)}\mathrm{poly}(n)
 =2^{O(j+1)}\mathrm{poly}(n)
 =2^{O(n^{1/(2d)})}
```
bit operations. Use the full test for the effectively bounded initial exceptions. The positive lower bound comes from selecting the first-column bit independently in each of many ordered classes. Thus a representation listing even just the positive orbits separately still has exponential size on feasible instances.

## What follows for existence

For the [effective level of the parent](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#effective-level), **conditional on its sufficiency proof**, the disjunction over inventories decides whether a single simple subcubic graph at the given size wins on exactly half its singleton markings. A balanced graph supplies all laws using that same graph. The reverse implication may supply a graph with different counts. Preserving feasibility at each inventory leaves the question of its actual realization open. Reject zero and nonscheduled sizes by divisibility, integer square root and inversion of the strictly increasing schedule. This last reduction uses the [compiler](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and [clock layout](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md). The [numerical row review](https://github.com/amcnamara/research-complexity/blob/833f29d103c868b50206df09dcf7b3fc73b9a911/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-axis/review.md) concerns a stronger observation.

The same exponential scale for existence already follows by counting the at most $j$ binary decisions on each [actual post-guess branch](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/decisions.md#decision-sources) with polynomial work per branch. The result here bounds the cost of the full local consistency formulation, including its conditional equations. The [square and waiting controls](comparisons.md) have the same list costs at accepted sizes even when arithmetic alone decides existence by testing for odd side. The [earlier weighted penalty](https://github.com/amcnamara/research-complexity/blob/c6f14fb1a397dbb97d0867dc3fbc7120c38f327e/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-penalty/result.md) has the same limitation. These costs give no lower bound for arbitrary decision procedures.

For a polynomial unary bound at this level, an improvement within this approach would have to handle whole collections of observations together. A concrete test is whether one can aggregate the ordered words of first-column bits while still recovering all one-name extension sums when a further query intersects the previously named balls. Lowering the level to logarithmic size instead faces the earlier rejected examples described in [the comparison](comparisons.md#cost-for-the-two-fixed-controls).

## Related results and priority

* [Bödi, Herr and Joswig, Proposition 13 and Theorem 15](https://arxiv.org/pdf/1012.4941v2#page=5) justify the invariant linear program. [Grohe, Kersting, Mladenov and Selman, Lemma 7.1](https://arxiv.org/pdf/1307.5697v2#page=17) give the related equitable partition reduction. Here it matters that the smaller matrix can be produced without first materializing the original one. [Aspvall and Stone on Khachiyan's theorem](https://www.sciencedirect.com/science/article/pii/0196677480900024) supply the polynomial bit cost in the resulting rational input length.
* [Raghavendra and Tan, section 3, Lasserre SDP hierarchy](https://arxiv.org/pdf/1110.1064v1#page=10) also constrain expected totals under conditioning in a hierarchy with semidefinite conditions. Here only linear constraints are used. The answers include overlapping named graphs and comparisons, and the integer counts refer to their unannotated types.
* [Becker and Mosheiff, Lemma 4.20](https://arxiv.org/pdf/1811.00578v1#page=33) justify sorting words when relations hold on a box in a given permutation action. Benjamini and Ellis prove [a lattice covering result, Theorem 1](https://arxiv.org/pdf/1409.7587v9#page=3) and study [enumeration of unlabelled locally lattice graphs, Theorem 6](https://arxiv.org/pdf/1802.02002v7#page=6). Here global permutations or a whole locally lattice graph are unavailable. The objects are partial observations with a query budget. The pair restrictions recover coincidences without requiring a common action on all names.

I checked repository evidence, lexical and semantic searches on lifted linear programming, local marginal laws, symmetry, lattice graphs and overlapping observations, primary statements and samples of both citation directions by preprint and publication identifiers. The local coverage includes the November 10, 2026 CS snapshot with citing years from 2020, July 2026 Crossref and arXiv release 316 through December 25. Stale search vectors, sparse reference lists, missing publication matches for lattice papers and uncertain version alignment leave priority open. The support bound is an owner derivation pending independent review.

## Checks and first review targets

[local.py](local.py) checks the exact rim geometry on strips, the pairing count and the multiplicities of the quotient equations on a finite fixture. [blocks.py](blocks.py) checks 112 split-torus observations including winding, with 755 overlapping pairs. [Ranks.lean](Ranks.lean) checks the cyclic visit and distance lemmas. Its five declarations use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The graph, transport, circuit and compression arguments are hand proofs. First challenge the retention of a vertical path while rolling a horizontal circuit, then the reconstruction of a full-size tuple with incompatible auxiliary coordinates across pairs.

Replay from the checkout with Python 3 and the pinned Lean 4.19.0 toolchain.

```sh
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits
python3 -B "$D/local.py"
python3 -B "$D/blocks.py"
(cd lean && "$`HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 --stdin) < "`$D/Ranks.lean"
node graph/github_math.cjs "$D"/*.md
node --test graph/test_markdown_math.cjs
```
