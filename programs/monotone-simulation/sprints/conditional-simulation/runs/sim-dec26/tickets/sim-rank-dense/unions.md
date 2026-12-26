# The larger class of increasing functions of two unlabelled neighborhoods

There are two natural readings of increasing pair scores. [The first proof](proof.md) assumes monotonicity in the displayed coordinates. Here we only require that the **pair value** be nondecreasing when edges are added. It can be any function of the same four statistics. For example, the size of the union of the two neighborhoods is increasing under edge additions and decreases with codegree at fixed degrees.

The conclusion (10), including omissions of any whole pairs, holds on this reading as well. The weights use (7) with a small change to $E$. In particular each test can be an asymmetric, labelled sum of local functions invariant under simultaneous permutations of the other $`v-2`$ vertices at each pair. No invariance between different pairs is required. Each summand must itself be increasing under edge additions.

## The right order

At a pair $i,j$ let $x$ be its shared bit, and let $S,T$ be the two sets of neighbors after excluding the other endpoint. Use the ordered data

```math
\big(x,\ |S|,\ |T|,\ |S\cap T|,\ |S\cup T|\big)
 = \big(x,\ d_i-x,\ d_j-x,\ c_{ij},\ d_i+d_j-2x-c_{ij}\big).
\qquad (12)
```

Every coordinate is increasing in the input bits. Conversely, if these data weakly increase, one can permute the other labels so that both old sets are contained in their respective new sets. To see this, place the old common neighbors first in the new intersection. Place each old exclusive class into its corresponding new exclusive class up to capacity. Place its excess in the remaining new intersection. If just one class overflows, its own size inequality for the full row gives enough room. If both overflow, the union inequality gives enough room. Place the remaining old labels arbitrarily. Together with the shared bit this proves the assertion. Thus an increasing value depending only on the two degrees, bit and codegree is monotone for (12) on attained data. Those four statistics determine the counts of all four types of remaining vertex.

## One failure and one repair

In [the original helper graph](graph.md#a-core-with-two-sides) take $`z=y^{1-i}_d`$ in the opposite stage set. It is never adjacent to the main vertex $`a_{1-i}`$, even after the advance, but sees **all five** new neighbors of $`a_i`$. Thus $`\{a_i,z\}`$ loses one element of its external neighborhood union. This is a real loss for an increasing incident-bit score. The example concerns one payment argument only.

Modify the graph before labelling. Reserve the third vertex of each triple of $`Z_i`$, forming a set $`B_i`$ of size $d$ on each side. Erase their helper edges to both stage sets. Join $`B_0`$ completely to $`B_1`$. Leave all edges to the core and the order of advances unchanged. Inside the helpers this is the disjoint union of the earlier five-partite graph on the unreserved labels and a complete bipartite graph on the reserved labels. Thus the clique bound still holds. In (6) substitute

```math
E'=E-2d\cdot4(d+1)+d^2 .
\qquad (13)
```

Neither the degrees of advancing vertices nor common-neighbor counts *between* them change at any synchronized or intermediate stage. The temporary deletion still has the same direct and twin comparisons as before.

## Every other pair

Consider an incident pair $`a_i,z`$ away from the other endpoint and the fresh twins. The bit at this pair cannot decrease. Both row sizes in (12) weakly increase since $`a_i`$ gains five neighbors and loses one, and $z$ loses none. For the last two coordinates it suffices to check two cases.

* If $z$ saw $`a_{1-i}`$, the old union keeps that label through $z$. We need a new neighbor of $`a_i`$ adjacent to $z$ to replace the lost intersection. The [original coverage check](graph.md#all-remaining-incident-pairs) works for all unreserved vertices. A reserved vertex seeing $`a_{1-i}`$ belongs to $`B_{1-i}`$ and sees the newly added neighbor in $`B_i`$.
* If $z$ did not see $`a_{1-i}`$, the intersection loses nothing. We need a new neighbor of $`a_i`$ distinct from $z$ and nonadjacent to $z$. A stage helper misses the new reserved neighbor. Any triple helper misses the two new **unreserved** triple neighbors, at least one distinct from itself. An outside vertex or residual isolate misses both new stage helpers. Every core or universal vertex under consideration saw the opposite endpoint, so this exhausts the second case.

No other pair away from the deleted endpoints needs an adjustment.

## Paying for the exceptions

Continue to write the four arguments of $f$ as in (9). For (11) take the **positive part** of each of the two differences. Indeed the middle tuples in a comparison may be incomparable in (12). To justify this change we check all lower bounds on the actual new tuples.

| Edge | Four-coordinate reference dominated by the new tuple in order (12) | Reason |
| --- | --- | --- |
| Deleted edge | $`(D,D,0,C_r)`$ | Each endpoint now has degree $`D+4`$. Exactly four new common neighbors occur, the two new stage helpers on each side. The external union gains four relative to the reference. |
| Inserted matching edge | $`(D,D,1,C_r)`$ | The new degrees are $`D+5`$ and there are four new common bank neighbors. |
| Deleted endpoint with a fresh twin | $`(D,D,1,D-2)`$ | Its new codegree is exactly $`D-2`$, since the twin sees none of the five new neighbors. The row at the advanced endpoint grew in size. |
| Advanced companion with a remaining twin | $`(D,D,1,D-1)`$ | The companion has gained the missing stage helper. The unchanged twin's entire external row is now common. |

Every old tuple is exactly as in [the graph calculation](graph.md#four-coordinates-at-a-step). Therefore the two possible decreases are bounded by the respective positive parts. Both paying pairs gain at least the positive parts because their actual row sets also only grow. The inequalities in (12) suffice even for asymmetric scores at either endpoint. This proves the same simultaneous sum comparison by [the two orders of payment](proof.md#prepare-both-orders-of-payment-before-assigning-labels). All graph slots, pricing parameters for the rank obstruction and advances per step are unchanged.
