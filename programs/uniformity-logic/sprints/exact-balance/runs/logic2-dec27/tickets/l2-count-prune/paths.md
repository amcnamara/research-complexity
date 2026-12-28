# Quantitative transport of short walks

Use the [fixed-winner case with no inventory](https://github.com/amcnamara/research-complexity/blob/de79836ba4a894ce417ba13e5aaa143cc7e63e4f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-free/cost.md#symmetry-and-local-checks) on the [physical universal scans](https://github.com/amcnamara/research-complexity/blob/e886a6afa418c785bc597c14cd853b41d5f3b114/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-marginals/universal.md#fixing-the-universal-scans). Write
```math
 s=2j+4+(j+2)^d,\quad n=2cs^2,\quad R=10c(W+5),\quad
 b=3\cdot2^R-2 .
```
Each set $I$ of up to $k$ queried names has a nonnegative normalized law $`p_I`$ on the named induced balls including rim edges and **all** comparisons of queried checked roots. Use the same simultaneous graph extension as balls, isolate at one, prescribed winners through $`n/2`$, and [ordered support tests](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data). Only the restriction equations change. Total variation, half the sum of absolute differences, is at most $`\epsilon`$ for each single deletion on each prescribed set. The following argument does not require permutation invariance.

Use an integer radius $`r\ge2`$ measured in steps between intersecting balls. Set
```math
 D=2(R+c),\qquad q=2Dr,\qquad L=100(D+1)(r+1),\qquad L\le k\le n.
```
The generous constants are for counting simultaneous names. In the estimates below take $`n\ge100`$. For $`J\subseteq I`$, the projected law differs from $`p_J`$ on any event by at most $`(|I|-|J|)\epsilon`$. This follows by contraction of variation and the triangle inequality. It includes queries visible in other balls and the induced smaller preorder, with old comparisons preserved.

## Recovering the local checks

Write $`p_{J+x}`$ for the law on $`J\cup\{x\}`$, reusing a previously queried name. For any event $E$ on $J$ with two places to spare,
```math
 \left|\sum_i p_{J+i}[{\bf1}_E d_i]-p_J(E)\right|
 \le 4n^2\epsilon,\qquad d_i=A_i+U_i+2F_i . \qquad (1)
```
Brackets integrate on the indicated table. The three indicators denote a checked corner root, uncovered nonisolate and missed eligible tail vote. The [slot incidences](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md#local-accounting-by-names) apply in a common extension of each queried pair. Count a listed off-tail slot with sign $+1$ and an eligible tail slot with sign $-1$. Summing the signed list at a root gives its corner indicator. The reading at a nonisolated name $i$ gives its signed slot as $`1-2B_i-U_i-2F_i`$, where $`B_i`$ is its prescribed vote. There is no signed slot at one. Compute the signed incidences in the tables with both the owner and the slot adjoined to $J$. Moving to the corresponding one-name tables at either end costs at most $`4n(n-1)\epsilon`$ altogether. The signed indicator is in $`[-1,1]`$, so each projection costs at most twice variation. The $n$ diagonal pairs require no projections. Keep all $n$ choices on **both** sides, including a possible reference to name one as owner or slot before it is queried. The joint test with centre one makes the corresponding incidence zero. The sum of $`1-2B_i`$ over nonisolates is one. Removing the extra name from these prescribed constants costs at most $`n\epsilon`$. This proves (1).

A single missed eligible vote has mass at most $`4n^2\epsilon`$ in its own table, by taking that reading as $E$ in (1). Likewise two specified distinct uncovered names together have mass at most $`4n^2\epsilon`$. A checked root failing any required local consequence of a successful first tail has mass at most $`n(4n^2+1)\epsilon`$ in its own table. Split by the named first tail, adjoin it and apply (1) on the **joint** event with that tail, charging only the extension error. The consequences used here are local letter tests, reciprocal moves to checked neighbours and the forward commuting diamond. They are read with room inside the [compiler radius](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md#full-level-and-local-semantics). The root need only pass these tests, irrespective of its own vote.

For an uncovered nonisolate choose a named neighbour and adjoin it. It cannot be the isolate when one is queried too, at a further cost of $`\epsilon`$. If uncovered use the pair bound. If covered, adjoin its owner and the first tail of that owner. A successful tail would force every edge of the owner's cell to meet a covered position, contrary to the original reading. Split by the neighbour, owner and tail names, using at most $`n^3`$ choices and at most three additions on each branch. On a final branch witnessing a failure apply (1) with that event retained. These bounds show that on **any** set of at most $k$ names the probability of an uncovered centre, a checked root failing the stated consequences, or a nontrivial ball displaying name one is at most $`n^9\epsilon`$. Indeed transfer each unary bound with at most $`k\epsilon`$ error and sum over centres. Display of one is excluded by adding it at the unary level. Call a tuple avoiding these faults clean.

## Sorting without losing a factor per interchange

Consider a word $w$ of length $`a\le q`$ in the two cell moves and their inverses, with net displacement zero in $`\mathbb Z^2`$. For an ordered vector of names $`v=(v_0,\ldots,v_a)`$, let $`P(w,v)`$ be the event on its set of distinct names that these queried checked roots follow $w$ and $`v_0\ne v_a`$. Use the actual edge names. Define
```math
 T(w)=\sum_v p_{\{v_0,\ldots,v_a\}}(P(w,v)).
```
Repeated names use a single reading, including all ties. For an adjacent interchange of perpendicular steps, or cancellation of inverse neighbours, giving $w'$, one has
```math
 T(w)\le T(w')+n^{a+13}\epsilon . \qquad (2)
```

For the interchange, write the three old names as $`x,y,z`$. From the reading at $x$ obtain the name $u$ reached by the second direction taken first. Split the event according to that name. Adjoin $u$, losing at most $`\epsilon`$ per choice, and charge unclean outcomes on the union. In a clean union the path can be replaced by $`x,u,z`$. In detail orient the square with the positive directions right and up. Both sides parallel to the second direction are present. The other given edge is either the near or far one when viewed along that direction. In the first case commutation from the lower left gives the missing edge. In the second case commutation there gives equality after a positive step in the second direction, and its reciprocal identifies the needed endpoint. This argument also works if corners coincide. It uses the forward identity at a queried root and the unique reverse joins in the common extension, as in [the signed diamond check](https://github.com/amcnamara/research-complexity/blob/84c3739a5147a3fcb6eeacae11141b6fa589efd6/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-orbits/paths.md#reading-offsets-on-a-short-path).

Project to the new path, imposing also that the named first old step at $x$ goes to $y$. This last test is still readable **after forgetting** $y$ as a query. For any one new vector, all the old vectors leading to it differ only in that recovered name. Thus the projected events for those choices are disjoint in the new table. One more deletion costs at most $`\epsilon`$ per vector and choice. There are at most $`n^{a+2}`$ such pairs. If a name is reused the corresponding addition or deletion costs zero. For cancellation, the return is to $x$ by the reciprocal edge, and the sole dropped intermediate name is recovered by the same test. The two endpoints are still specified. This proves (2), including when some events have mass smaller than the error.

Sort the two directions and cancel, using at most $`q^2+q`$ changes. The empty word has zero mass of different endpoints. By (2) every such $`T(w)`$ is at most $`(q^2+q)n^{q+13}\epsilon`$. A union bound over words and transfer to a fixed table of size at most $L$ now show that
```math
 p_I(\text{unclean or some zero-displacement walk of length at most }q
       \text{ has different endpoint names})\le n^{4L}\epsilon . \qquad (3)
```
Here a walk is on queried roots. There are at most $`4^{q+1}`$ words, with at most $`n^{q+1}`$ name vectors per word, and at most $L$ deletions to each path table. These estimates with $`q\le L/10`$ suffice. The number of swaps enters additively. Sending every history independently to the next path without the recovery test would not give (2).

## Two requests for small extensions

For $`|I|\le L`$ take $`E_I^0`$ to be the fault in (3). Recursively let $`E_I^{h+1}`$ mean that for **some** $`J\supseteq I`$ of size at most $L$ there is no admissible extension outside $`E_J^h`$. It suffices to use extensions of positive mass in $`p_J`$. Include $`J=I`$. For each fixed $J$ the failed readings have mass at most $`p_J(E_J^h)+L\epsilon`$ by projection. The number of choices is at most $`n^{L+1}`$. Two rounds therefore cost at most $`n^{8L}\epsilon`$. Finally on any set $S$ of up to $k$ names, including exactly $k$, exclude a restriction to any at most $L$ names with fault $`E_I^2`$. Project each such event directly, paying at most $`k\epsilon`$ and summing over at most $`n^{L+1}`$ subsets. The total excluded mass is bounded by
```math
 n^{10L}\epsilon . \qquad (4)
```
Call the remaining readings regular. No computation of these exceptional sets will be needed. Any retained small restriction can request one batch of names and then another batch depending on the first answers, provided the union stays within $L$. The final observation is clean and has the endpoint implication in (3). The choices merely witness local statements. There is no proposed law extending a full table or coupling distinct requests.
