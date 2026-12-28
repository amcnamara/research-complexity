# Restrictions of positive outcomes cannot return early

COUNT · candidate · [orbit equations](quotient.md) · [finite rank lemmas](Ranks.lean)

The factorial construction concerns local admissibility. We now assume a **feasible** family of laws at the same fixed integer inventory and bound what can occur with positive probability. Use the original multiplier rule. Write $`H,V`$ for the two directed cell moves, and $`X,Y`$ for the column and row flags. Assume $`s>k\ge10^5`$, as eventually holds on the schedules. All arguments are on positive outcomes or conditional sums over these laws. They make no assumption that the laws arise from one graph.

**Claim.** In any supported path of at most $`k/1000`$ signed moves between queried roots, the two endpoint names agree if and only if the net displacement is zero in $`\mathbb Z^2`$. Here a supported path has its roots and steps simultaneously observed. An ambient outcome may use every name in the budget. Restrict first to the path.

## Mass in one tied row

We give the needed special case of [cut cancellation](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#cancel-up-to-an-observed-row) to specify the support hypotheses. The [local accounting](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) uses the compiler's disjoint checked cells. Each position can identify its owner and role from its own ball if covered. The root lists precisely those positions. On a pair of names the two incidence indicators agree by simultaneous extension. Sum in both orders. The expected numbers $`M,A,u,f`$ of checked roots, corners, uncovered nonisolates and missed eligible votes are integers from the unannotated inventory and obey

```math
 n=1+2cM-A+u,\qquad n/2=1+cM-A-f,\qquad A+u+2f=1.
```

Divisibility by $`2c`$ excludes $`A=0,u=1`$. Therefore $`M=s^2,A=1,u=f=0`$. Nonnegativity excludes any uncovered nonisolate or missed tail in any supported single-centre reading. Every positive root reading can be extended to the first eligible tail, so the local rule there holds and its moves lead to checked roots. Inverse joins, commutation and all flag and sign tests follow on the corresponding bounded readings, using this extra tail when necessary. A positive tuple extends positively to any requested name within budget by the restriction equation. One may project a positive extension to any subset and continue from it. Thus requests depending on already read names and discarding old readings are legitimate. This gives no permission to combine two arbitrary positive extensions of the same parent.

For any conditioning on at most $`k/2`$ names, brackets denote conditional expected sums over the names, including the indicator for a checked root. Unannotated totals are fixed by (1) of [the equations](quotient.md#fixed-inventory-and-orbit-equations). For a root observable with retained parameters, summing its value at a successor instead gives the same result. Expand the source and target in their joint law, use the inverse move and sum first over the source. This uses at most two more names for the observables below, plus constant room for local checks. The sign rules with cuts give
```math
 P(Hx)-P(x)=Z(x)-X(Hx),\qquad
 N(Vx)-N(x)=Z(x)-Y(Vx)
```
for positive, zero and negative indicators $`P,Z,N`$. Hence $`[X]=[Y]=[Z]=w`$, independent of conditioning.

Given a retained root $a$, the weak prefix at $a$ satisfies
```math
 {\bf1}_{Vx\preceq a}-{\bf1}_{x\preceq a}
     =Y(Vx)-{\bf1}_{x\sim a}.
```
For a nonwrap use strict increase and no intermediate class, and for a wrap use maximum to minimum. Sum once directly and once multiplied by the vertically invariant $X$. Transport cancels the two left sides. This gives
```math
 [x\sim a]=w,\qquad [X(x){\bf1}_{x\sim a}]=1 .
 \qquad (3)
```
At empty external conditioning, sum tied pairs with $X$ at the second root. Conditioning on the first root gives $`s^2`$ by the second equality, and conditioning on the second gives $`w^2`$ by the first equality. Include equal names. Thus $`w=s`$. This proves (3) with row mass $s$ also under every allowed conditioning above.

## No short vertical return to a tie

Suppose $`1\le r\le k/10`$ forward steps form a path whose last root ties the first. Retain this path. In any extension by one further root the ranks in **that** finite preorder advance cyclically by one along the path, because the observed steps are immediate and a wrap goes from maximum to minimum. A nonempty return to the starting rank visits every observed class in the first $r$ positions. Therefore every additional root ties one of these positions. Sum over its possible name, counting even previously requested names. By (3) we get $`s^2\le rs`$, impossible. Backward paths give the same exclusion on reversal.

This argument uses neither a fixed numerical row label nor stability of its expected rank under conditioning. [Ranks.lean](Ranks.lean) proves the finite visit assertion as `covers` by rotating the order at a hypothetically omitted class.

## No short horizontal circuit

Suppose $`1\le p\le k/1000`$ and a forward horizontal path closes in $p$ steps. A backward one can be reversed. Keep its $p$ roots as a cyclic list, allowing repeated positions. Read their vertical successors together, yielding another horizontal circuit by commutation. At each slot $X$ persists, and $Y$ is constant across each circuit. Keep the new circuit and also the first root of every previous circuit. Repeat until there are $`12p+3`$ circuits. The retained representatives form one supported vertical path. At most one row is flagged $Y$ by the short vertical exclusion, so there are at least $`6p+1`$ successive rows free of $Y$.

At every step one needs only the two current lists, the representatives and a bounded local check, at most $`2p+(12p+3)+100`$ names. The previously recorded **letters** form an ordinary array with all the adjacent-row checks, since the current circuit survives each change of conditioning. Its older names need not coexist with the final observation. Take the consecutive unflagged rows in this array.

* If the circuit has an $X$, each row has at least one sign zero. This follows already by summing the horizontal sign identity around that circuit. In any one column the signs admit at most one zero during the uncut vertical interval. There are only $p$ columns.
* Otherwise all horizontal equations are uncut. The multiplier is common along each row and the carries telescope around the circuit. The positive row sums of the digits thus double or divide by three at each step. No value can repeat, since a positive number of these steps cannot have total ratio one. There are at most $`6p`$ possible sums. See also the [compiler's checked row lemma](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ClosedRows.lean).

Both cases contradict the interval length. This is where the literal digit equation is used.

## Reading offsets on a short path

Sort the moves, taking horizontal steps before vertical ones and cancelling inverse pairs. For a swap, retain the old path and query the missing corner of the elementary square. Inverse joins let one orient the square from its lower-left corner, where the forward rule identifies both orders. In detail, for a vertical step of sign $`\epsilon`$ followed by a horizontal step of sign $`\eta`$, place the three known sites at $`(0,0),(0,\epsilon),(\eta,\epsilon)`$. Query the horizontal neighbour at $`(\eta,0)`$ from the first. The top and bottom horizontal sides are now present. Reading from the lower left gives the fourth side by commutation if the left vertical side is known. If the right vertical side is known, commutation gives the horizontal image of the required top left, and injectivity of the horizontal move identifies that top left. Include the two forward paths at the lower left to make this comparison. Each swap needs at most a constant number of extra names and is followed by deletion of any unnecessary names. Endpoints are never discarded. This is the [short path comparison](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#the-walks-that-can-be-used).

Zero displacement now forces coincident endpoints. Conversely on a closed path the vertical portion after sorting starts and ends in the same row class since every horizontal move preserves the class. By the vertical exclusion its length after cancellation is zero. The horizontal exclusion gives the other coordinate. This proves the claim.

## Distances in the queried preorder

Here is a second use of **restrictions**, needed even on paths of ordinary graph edges. In a positive outcome $E$ of up to $k$ centres, number its queried root classes from zero in order. If two queried roots are joined in the displayed union by a path of length $`l\le k/1000`$, their ranks have cyclic distance at most $l$ in that numbering.

Otherwise each open arc between the two ranks contains at least $l$ distinct classes. Retain one queried representative of each of $l$ such classes on **each** arc, the two endpoints and one observing centre per path edge. This uses at most $`3l+2`$ queries. All required comparisons and edges survive. Adjoin the vertices of the path and their checked owners, at most $`2(l+1)`$ more names. These are nonisolated positions for a nonempty path. Every traversed edge either stays within a cell or is a matched external join by the geometry and local checks. The sequence of owners moves by a tie or by one step in either cyclic direction in the new preorder. Its endpoints still have at least $l$ intermediate classes on each arc. This is impossible in $l$ moves, as verified by `twoArcs` in [Ranks.lean](Ranks.lean). The zero-length case is immediate. Thus the distance bound holds in the *original* finite outcome even if it had no room for a single further query. We never add a rank for an unqueried root to that original outcome.

## Verification boundary

[Ranks.lean](Ranks.lean) verifies the finite cyclic visit and distance bounds using Lean 4.19.0 with Std, trust zero and warnings treated as errors. The five declarations report subsets of `propext`, `Classical.choice` and `Quot.sound`. The transfer to conditionally supported paths and the circuit exclusion are hand arguments.
