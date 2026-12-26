# Comparing values at a fixed labelled pair

A profile consists of the bit, the two degrees in label order, and the multiset of **full degrees** of common neighbors. Its size gives the codegree. At each pair allow any real function of this profile nondecreasing under adding graph edges on the whole cube. In particular a summand can see [one cutoff](order.md) chosen for its labelled pair. A sum of several such increasing contributions at a pair is itself allowed here.

At a step of [the construction](mirror.md) write $X$ for the old yes and $Y$ for the graph with **all** additions and deletion of the cross-main edge $`e=\{a_0,a_1\}`$. Every vertex degree is nondecreasing from $X$ to $Y$, including the two deleted endpoints, which net four new edges each. A common neighbor can be lost only at a pair incident with a deleted endpoint. The proof below also covers scores that are increasing under edge additions but lack a stated coordinatewise monotonicity property.

## Disjoint pairs

For the one-cutoff case both observed rows only grow, and the full degree of every surviving common neighbor only grows. Thus all six entries in (1) increase weakly. In particular one must compare $X$ directly with $Y$. Looking only at the last deletion could register spurious losses at disjoint pairs.

For the full profile, fix **any** pair disjoint from $e$. On each side choose one of the three new triple neighbors $`t_i`$ of $`a_i`$ avoiding the observed pair. Choose them so at least one is unreserved. To force both to be reserved would require excluding four distinct labels. The edge between $`t_0,t_1`$ is absent since they are triple helpers and at least one is unreserved. Modify $Y$ by replacing the two edges $`a_i t_i`$ with $e$ and $`t_0 t_1`$. The resulting graph contains $X$, has exactly the degrees of $Y$ **at every label**, and has both observed rows unchanged from $Y$. Thus the value at that pair cannot decrease. The auxiliary graph can vary with the pair since it only certifies an inequality at that pair for the same $Y$.

## A sufficient order for all comparisons involving a core or matching row

Compare two profiles at the same fixed pair. Require weak growth of the bit, both external row sizes, the intersection and the external union, as in [the two-row order](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/unions.md#the-right-order). Require also that the old common degrees inject into the new ones with each degree weakly increased. This suffices for (1) at **every** cutoff.

For the full profile we use the following additional facts, valid in all comparisons below. There are exactly $k$ universal common neighbors on both sides, where $`k=s`$ or $`s-1`$ according as the pair has zero or one universal endpoint. Match these to each other. Every other common degree is between $`k+2`$ and $`s+32d`$, by adjacency to the observed pair and all universal common neighbors and by the residual degree bound. The new intersection has at most $`32d`$ nonuniversal members since one observed endpoint is nonuniversal.

Realize the two rows by nested sets as in (1), respecting the injection on the old intersection. This is possible because the placements inside the new intersection are arbitrary before placing exclusive labels. Join the $k$ universal common vertices to everybody in both graphs. The other new common vertices need at most $`s+32d-k-2`$ further neighbors apiece. There are at least $`v-2-k-32d\ge101d-2`$ labels outside the new intersection and the observed pair. Use a prefix of that same list for each new common vertex, with the shorter corresponding prefix at the old graph for each old common vertex. There are no other required edges. This realizes both profiles by nested graphs, proving the score comparison. No claim about arbitrary profiles on the entire cube is needed.

## Incident pairs with no loss

Fix $`a_i,z`$ with $z$ different from both endpoints and outside the set $`F_i`$ of other fresh main vertices on side $i$. The bit and both external row sizes weakly increase. If $z$ saw $`a_{1-i}`$ in $X$, the external union retains that label through $z$. There is a new common neighbor replacing the lost one.

* A universal or opposite core row in the main or companion classes sees both new stage neighbors. A remainder row sees one because the colors differ.
* An already advanced main or any companion on side $i$ sees $`y^i_r`$.
* Every unreserved helper sees a new stage neighbor, since these have different colors. A reserved helper seeing the opposite endpoint belongs to the opposite reserved class and sees the new reserved triple neighbor.

This accounts for all possibilities. The new helper has degree at least $`s+16d\gt D`$, where $D$ was the lost degree. Every other old common neighbor remains and its degree weakly increases.

If $z$ missed $`a_{1-i}`$, the intersection loses nothing. To cover the lost union label we need a new neighbor of $`a_i`$ distinct from $z$ that $z$ misses in $X$. A stage helper misses the new reserved helper. A triple helper misses both unreserved triple neighbors, at least one distinct from itself. A vertex supporting just one helper class misses the other class, and the second component and residual isolates miss both. This proves union growth and exhausts the cases.

## Four special comparisons

Write $M$ for the common-degree multiset of any old fresh cross-main pair. [The matching calculation](mirror.md#which-degrees-must-be-matched) gives exactly $M$ at every fresh matching edge. Let $`M_i`$ denote the multiset of any two distinct fresh main vertices on side $i$. It comprises the universal vertices, all core vertices except the two, all opposite stage helpers, both own stage helpers below $r$, $`x^i_r`$ and the first $r$ own triples. Write $`M_i^-`$ for this multiset with one occurrence of the degree of $`x^i_r`$ removed. This is exactly the old common multiset for a fresh companion and a fresh main vertex there. Excluding a companion instead of a main vertex from the core removes the same degree $D$.

All these multisets are determined by $`r,j`$ before labelling or making any choices. In each class the numbers advanced are fixed. All vertices within a class at the same level have the same helper neighbors, so every helper degree is fixed as well. Each old profile below occurs at some pair in the old graph. Relabelling therefore realizes each at any specified pair.

Use these references, suppressing the common endpoint degrees $`D,D`$.

| Kind | High reference (bit, multiset) | Low reference (bit, multiset) |
| --- | --- | --- |
| Direct | $`(1,M)`$ | $`(0,M)`$ |
| Side $i$ | $`(1,M_i)`$ | $`(1,M_i^-)`$ |

The names high and low do not assert an ordering. Each loss starts at the high reference and ends at a profile dominating the low one. Each payment starts at the low reference and ends dominating both. We verify all four.

1. **Deleted pair.** The new degrees are $`D+4,D+4`$ with bit zero. All of $M$ survives with weakly larger degrees. Four stage helpers become common. The external union grows by four from the low reference.
2. **Advanced matching edge.** Both degrees rise by five, the new bit is one, and four new bank vertices become common. All old common neighbors remain with weakly larger degrees. Both external rows grow by five from the high reference, so the union grows by six. Growth from the actual old value also follows from the disjoint comparison.
3. **Deleted endpoint and $`z\in F_i`$.** The bit stays one. The codegree goes from $`D-1`$ to $`D-2`$ because $z$ sees none of the five new neighbors. The new profile keeps $`x^i_r`$ and loses $`a_{1-i}`$ of old degree $D$. Map the occurrence of that lost vertex in $`M_i^-`$ to $`x^i_r`$ of degree at least $`s+16d`$. All other occurrences map to themselves. Relative to the low reference one row grows by four, the other stays fixed and the union grows by four.
4. **Advanced companion and $`z\in F_i`$.** The bit stays one and the companion gains $`x^i_r`$, so the entire external row of $z$ is now common. This covers $`M_i`$ with nondecreasing degrees. Relative to the high reference the companion row and the union grow by five, with the other row unchanged. The pair is disjoint from $e$ so it also retains at least its actual old value.

For a given test take the positive part of the difference between the two reference values at each labelled pair, separately for each kind. Each indicated loss is bounded above by its array entry. Each gain covers at least its entry, including when the formal difference is negative. These arguments work in either endpoint order.
