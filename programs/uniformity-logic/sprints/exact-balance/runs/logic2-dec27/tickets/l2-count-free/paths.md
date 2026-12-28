# Returns and the number of positive observations

COUNT · candidate · [corner bounds](corners.md) · [earlier paths with an inventory](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/paths.md)

Assume $`s\gt k\ge10^5`$ and any of the three tests, with the logarithmic cut bound for the centred version. We need only the support exclusions, corner exclusivity and conditional diagonal inequalities of [the corner argument](corners.md#diagonals-force-a-corner-with-three-names-to-spare). We never replace a given family by laws conditioned on a single preferred corner. On a positive tuple, an additional query always admits a positive extension when the budget permits. Restricting the tuple to a subset keeps it positive. This permits a sequence of changes of observation, without coupling the discarded data.

## Vertical returns lock all classes

Suppose a forward vertical path of length $`q\ge1`$ ends tied to its start. Keep its roots, their answers and all their comparisons. If the observed set has at most $`k-3`$ names, use (3) to extend positively to one corner. If it already includes a corner, up to $`k-2`$ names are allowed. Retain that answer, with comparisons, for this argument alone.

In every extension the steps of the path advance by one on the cycle of **observed** classes. This includes the wrap from the maximum into the first class. A positive number of advances returning to the same class visits every observed class in its first $q$ places, by [the finite lemma `covers`](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/Ranks.lean). Hence the number $r$ of distinct classes on the path exhausts every extension by an additional root, with $`r\le q`$. There is no room to insert a class elsewhere, including beyond an endpoint. Reversing a backward path gives the same conclusion.

Condition on the path and corner. The incidence identity and pair exclusion give $`[M]=s^2`$ and $`[A]=1`$. Write $`w=[W_X]=[W_Y]`$, possibly depending on this conditioning. Apply both tied-mass identities at one retained representative of each class. Every root belongs to exactly one such class, term by term on its own extension. Therefore
```math
 w=r[A]=r,\qquad s^2=r w,\qquad r=s .
 \qquad (6)
```
This excludes a return shorter than $s$ in the stated budget. The two spare names cover the incidence and transport identities. We did not multiply two conditional means. In particular the argument does not use a fixed axis mass or a reweighting. [Mass.lean](Mass.lean) checks the last arithmetic step.

## Horizontal periods use linear space in queries

Suppose a horizontal circuit has $`1\le p\le k/1000`$ steps. Reverse if necessary. Keep the $p$ roots as a cyclic list, allowing repetitions. Adjoin the vertical successors. They form another such circuit by commutation, $X$ agrees at corresponding slots and $Y$ is constant on each circuit. Keep the new list and the first root of each earlier list, discarding other old readings. Continue to $`12p+3`$ lists. At any time two lists, all representatives and a bounded local check need at most
```math
 2p+(12p+3)+100\le k
```
names. For instance each local diamond needs a source, its first tail, the two successors and their common destination. Local implications already proved on those projections hold also at the current budget. The first roots form one vertical path of length $`12p+2`$ in the last observation. This path alone fits the reserve in (6). Two $Y$ readings there would give a short return to a tie. Hence at most one list has $Y$, leaving at least $`6p+1`$ consecutive unflagged lists.

Keep a written record of the letters of the lists as chosen. Every pair of successive lists was observed together and the shared list survives the restriction unchanged. Thus all the adjacent tests hold on this array. It does not require simultaneous answers for all its entries.

* If any slot has $X$, sum the horizontal sign identity around each list. There is at least one zero sign in each. Along a fixed slot the uncut vertical sign rules permit only one zero in the entire interval. There are only $p$ slots.
* Otherwise there is no horizontal cut. The multiplier is common to a list and the carries telescope around it. The sum of its digits belongs to $`[1,6p]`$ and on each of the uncut transitions doubles or divides by three. No sum can recur, since $`2^a=3^b`$ for nonnegative integers forces $`a=b=0`$. There are too many lists.

This is the [literal sign and digit rule](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md). No period is thereby excluded for a replacement rule that permits a constant uncut configuration.

## Small paths inside full observations

For a path of at most $`k/1000`$ signed horizontal and vertical moves on queried roots, the endpoint names coincide **if and only if** the total displacement vanishes. First restrict to the path. Commute consecutive perpendicular moves and cancel inverse pairs, keeping the endpoints. The [signed diamond argument](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/paths.md#reading-offsets-on-a-short-path) adjoins the missing corner of an elementary square, using the two positive directions at the lower left and the reciprocal joins. Even a negative direction only costs a bounded number of further readings. Then discard unused intermediates. This sorts all horizontal moves before the vertical ones. Zero displacement now gives identical endpoints. For a closed path the vertical part must return to a tie because the horizontal part preserves its class. Equation (6) excludes a nonempty reduced vertical part, and the circuit argument excludes the remaining horizontal part.

A second bound uses the **whole** order of the original observation. If two queried roots are connected by $`b\le k/1000`$ displayed graph edges then their cyclic distance in the original consecutive ranks is at most $b$. Otherwise keep one queried representative from each of $b$ distinct intermediate classes on each open arc, both endpoints, and one observer per edge. Now request the path vertices and their checked owners. This uses at most $`3b+2+2(b+1)`$ names. A nontrivial path consists of covered nonisolates. Every edge stays inside a cell or crosses a matched join. The owner ranks can therefore move only by a tie or by one cyclic step. Both open arcs still contain the retained classes, impossible in $b$ steps by [`twoArcs`](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/Ranks.lean). The case $`b=0`$ is immediate. This proves the rank bound even at level $k$. No assumption about the number of unobserved classes in the parent is used.

## Positive entries even at the top

Every feasible family has at least $`2^{k-2}`$ positive orbits **at exactly level** $k$ in either renaming convention. The following uses no independence of random bits.

Start with a positive corner and follow $V$ to obtain $`k-2`$ roots including that corner. They all have $X$ and have distinct classes in increasing order by (6). An $X$ root and its horizontal successor are different by the period-one exclusion. They tie, and the successor cannot have $X$. Otherwise retain just these two and extend to a corner by (3). The tied first-column mass would be at least two instead of one.

For any prescribed binary word in the $`k-2`$ classes, replace the selected roots one at a time by their horizontal successors, adjoining one name and then forgetting the old root. Each replacement preserves its position in the strict class order by the tie. The two-root exclusion still applies if the original corner has been discarded. This yields every pattern of $X$ flags in rank order. Finally query two different nonroot tail positions in one of the displayed checked cells. Their identities as nonroots follow from the owner test and disjointness. The resulting $k$-tuples still encode the prescribed word on exactly $`k-2`$ queried roots. A simultaneous renaming must preserve these flags and the order, so distinct words give distinct orbits. This lower bound prices explicit lists of positive entries only.
