# What can be said at an arbitrary fixed gate cap?

Here cuts and the number of levels are unpriced. Keep all the matching projections and the old designated promises. Use any gate cap $P$ for a single agreement test. In particular one may take $`P=\lfloor N^A\rfloor`$ without changing $A$. Here $P$ is a price, separate from the marking predicate.

Split each $`\mathcal C_{v_i}`$ into its two density parts, as in the [promise table](counterexample.md#which-graphs-share-an-old-value). Define three observation budgets in **distinct names per draw**, at error at most $`1/3`$ on every fixed promised graph.

* For each part separately choose an integer function increasing under edge inclusion **within that part**. Require a positive agreement test of price at most $P$ on each level of each projection restricted to the part. The reader is told the index and the part. Let $`b_{\rm part}`$ be the maximum over parts of the minimum budget over these choices. No consistency between choices on different parts is imposed.
* Let $`b_0`$ be the minimum budget for any increasing integer rank on the full cube at that same agreement price. The reader is now told just the old constant vector, on the designated sets as in the question.
* Let $`b_-`$ be the corresponding minimum with the **additional** requirement of loss exactly $`-1`$ on each actual reset under every pair of relabellings.

These minima exist. A full graph can be read in $V$ names, and the HALF-CLIQUE answer itself has constant agreement tests and loss $`-1`$. This is only a statement about unrestricted functions. There is no small cut assumption.

**Comparison.** For all sufficiently large orders,
```math
b_{\rm part}\le b_0\le b_-\le \min\{V,\,3b_{\rm part}+5000\}. \qquad (14)
```
The first two inequalities follow by restriction. For the last, use [the exact promise partition](price.md#a-price-threshold-even-without-using-full-old-levels) with the minimum and maximum over permutations in the endpoint guards. Replace each reserved position by its chosen part's integer function, compressing its finite image in increasing order. Give the three other boxes the native answer bit. Number all positions successively as in (6). This works because distinct positions are ordered on comparable inputs and each inserted function respects order within its own position. Every resulting level lies in one part level or carries a constant answer, hence costs at most $P$. The actual comparisons are in the star box. This proves the required loss irrespective of the local choices.

Use 2,500 independent pair samples at the same threshold $`2/5`$ to guess the part with error at most $`25^2/(4\cdot2500)=1/16`$. Run three independent draws from the corresponding local reader and take a strict majority, with a default in case of a three-way tie. Use fresh randomness independent of the part decision. A local tree may be truncated to its budget on inputs outside its part. On the correct part a majority fails with probability at most $`3(1/3)^2(2/3)+(1/3)^3=7/27`$. Thus total error is at most $`1/16+7/27=139/432\lt1/3`$. The per-draw cost is at most $`5000+3b_{\rm part}`$. A full query gives the other upper bound.

More generally, if the local readers already have error at most $`1/3-\delta`$ for $`\delta\gt0`$, one draw of the local reader suffices after $`\lceil625/(4\delta)\rceil`$ pair samples. This adds at most $`2\lceil625/(4\delta)\rceil`$ names to their budget. Neither form increases the agreement cost.

## Consequences at the stated name limit

* Zero local queries are possible **exactly** when $`P\ge P_{\rm sep}`$ of [the price comparison](price.md#a-price-threshold-even-without-using-full-old-levels). Indeed a graph-independent output law correct with probability above half must have the same correct label throughout each part. Conversely a constant label on that part costs just its part test. In this case 1,250 names already suffice by the sharper direct reading in [(2)](counterexample.md#the-graph-is-fixed-before-any-coins-are-drawn).
* At any smaller price with $`3b_{\rm part}+5000\le k_0`$, the same failure of the proposed lower bound follows within the ticket's exact observation limit. In particular this holds whenever **any** feasible global score at that price has $`o(V)`$ observation cost. At sublinear budgets, feasibility with and without the loss requirement are equivalent up to the constants in (14).
* A nonvacuous affirmative answer at a particular smaller cap would require $`(k_0-5000)/3\lt b_{\rm part}\le b_0\le k_0`$. No conclusion about feasibility at precisely $N$ gates in this interval is needed for the fixed-polynomial counterexample. Equation (14) does not assume that a reader using every allowed name has spare queries or spare success probability.

These statements concern only the unrestricted cuts of the question. See [the separate capacity argument](capacity.md) for polynomial positive cuts at logarithmically reduced range.
