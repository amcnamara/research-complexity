# Removing the counts from the row comparison proof

Use [the preorder model](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md#exact-test), initially with the named winners, deleting the integer inventory and **all** inventory equations. Write $`s=S(j)`$, $`n=2cs^2`$, and $k$ for the level before any losses. If $`k=n`$, take an atom of the full law and its graph extension. In the argument below assume enough constant slack. Use $`L_E`$ for termwise expectation after conditioning on the positive observation $E$, including its full preorder. A term on several additional names uses the law on the union, summing over all compatible cross-comparisons. Omit the subscript at the empty observation.

## Recovering the two counts that come first

Let $M,A,U,F$ be formal sums over names of the indicators for a checked root, a corner root, an uncovered nonisolate and an eligible nonvoter. Put $`D=A+U+2F`$. Write $B$ for the formal total vote. The [independent recount](https://github.com/amcnamara/research-complexity/blob/882902e43cfeb40c1533318bd29145617caa7783/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-upper/recount.md#a-second-way-to-count-the-roots) gives, with two spare names,
```math
 L_E(2cM-A+U)=n-1,\qquad L_E(cM-A-F)=L_E(B)-1,
 \qquad L_E(D)=n+1-2L_E(B).
```
A listed slot and a claimed owner agree when both are queried by checked-cell disjointness in their common extension. Sum the incidences, including the root itself, using $c$ off-tail positions and $c$ tail positions less one at corners. The only other winner is the isolate. These are the [compiler's local tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) with the isolate and nonadjacency guards fixed. Comparisons are additional data on the joint answers and do not change any incidence.

With fixed winners $`L_E(B)=n/2`$ for every such $E$. Retain a putative eligible failure. It contributes two to $D$, impossible. Thus at every positive checked root one may adjoin its first tail to certify the actual letter tests, checked neighbours and commuting inverse moves. Every edge from a covered position now goes to another covered position. If a nonisolated uncovered answer occurred, keep it and query a named neighbour. A covered neighbour could be tested with its owner and first tail and would contradict that first reading. Two uncovered names again exceed the allowance. The exclusions are on support, so persist by restriction. Hence
```math
 L_E(A)=1,\qquad L_E(M)=s^2
 \qquad (|E|\le k-2). \qquad (1)
```
No integrality of conditional expectations entered.

## The second moment from tied pairs

Suppose now that the local exclusions and (1) hold. Let $`W_X,W_Y`$ count roots carrying the first-column and first-row flags. Write $`X_x,Y_x`$ for the indicators, set to zero off roots. At a fixed conditioning, sum an observable over root names and reindex by one horizontal or vertical step. The joint observation of the two endpoints gives the same contribution with the inverse test. Include any required comparisons with previously retained names. In particular the [two sign differences](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#the-two-transports) give
```math
 L_E(W_X)=L_E(W_Y).
```
This number may depend on $E$.

Retain a root $a$. On each vertical step $`x\to vx`$,
```math
 {\bf1}_{vx\preceq a}-{\bf1}_{x\preceq a}=Y_{vx}-{\bf1}_{x\sim a}.
```
This follows from immediacy and the wrap test. Sum with weights one and $`X_x=X_{vx}`$. As in [cut cancellation](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#cancel-up-to-an-observed-row), mass tied to $a$ is $`L_E(W_Y)`$, and first-column mass tied to $a$ is $`L_E(A)=1`$ when $E$ includes this root reading.

At an **external** conditioning $E$, sum probabilities of a pair $`(a,x)`$ of tied roots with $`X_x=1`$. One order of summation first fixes the whole observation on $`E\cup\{a\}`$ and uses the unit tied first-column mass. The other first fixes the observation on $`E\cup\{x\}`$ and uses its own conditional $`W_Y`$ mass. Equality of the sign totals holds under **this latter conditioning** too. Thus
```math
 s^2=L_E(M)=L_E(W_X W_Y)=L_E(W_X^2). \qquad (2)
```
The tie indicator is a two-centre observable. Neither multiplication of conditional means nor independent sampling of the pair is valid. The diagonal is included. The extra anchor costs one name and reindexing uses the source and target, so $`|E|\le k-3`$ suffices once the local step properties have been proved on support. Those properties can be proved first on small tuples by adding one tail at a time and then inherited by restriction to the tested endpoints.

## A positive change of measure

Following the supervisor's proposed weighting, on the atoms $E$ through level $`k-1`$ put
```math
 p'(E)=
 \frac{s\,p(E)+\sum_x p(E,X_x=1)}
 {s+L(W_X)} .
```
The denominator is common and positive. For a restriction, sum over the finer atoms separately in each summand, including any new comparisons. The union with $x$ still fits at level $k$, even for a repeated name. Thus these are consistent laws, with the same positive observations at all retained levels because $`s\gt0`$. In particular all ball extensions and joint preorder tests survive. One need not extend any graph to realize the weighting function.

For any unary sum $Q$ we get
```math
 L'_E(Q)=\frac{sL_E(Q)+L_E(W_XQ)}{s+L_E(W_X)} .
```
Consequently (2) gives $`L'_E(W_X)=s`$. The sign equality after fixing each $X$ term gives $`L'_E(W_Y)=s`$ as well. Applying (1) with that extra conditioning retains $`L'_E(A)=1`$ and $`L'_E(M)=s^2`$. All four hold through $`k-3`$. We may use the new laws at level $`k-2`$ with these identities through one fewer name. Even though the supports agree, expectations at later steps are always taken in the **new** laws.

## Audit after the weighting

The only uses of a fixed inventory in [the order argument](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/result.md) were to obtain (1), the local exclusions and the two fixed axis masses. Here is the rest of the interface.

* [Tied rows and order induction](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md) now apply under the new laws. Each tied row has mass $s$, a unit first and last, and one head per tape by cancellation of the strict departure prefix against the weak arrival prefix. A backward-closed error absent at $Y$ is impossible by summing up to a retained violation. The horizontal strips need just these masses and the local multiplier tests.
* [Time recovery](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md) retains $`j+2`$ first-column readings through the potential End. If the guess is longer, a timer position clipped at $`j+2`$ charges at least $`j+3`$ signals per relay after summing over the first column. The resulting $`(j+3)^d`$ ticks do not fit. Otherwise one horizontal prefix reads the digits for guess $g$ in base $`g+2`$. Summing the increments gives $`S(g)=s`$. Both arguments need $`L'_E(W_X)=s`$ with this conditioning. No rank is presumed fixed before it is read.
* [The stack induction](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/rows.md) uses one shared row reading per tuple, two for transfer. Its short ordered counts are established internally from blank initialization, not supplied in the inventory. [Decision exhaustion](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/decisions.md) uses the actual branch bound, the least last time of a proposed surplus list, and positive extensions with two simultaneous time readings. Neither step consults the original measure. The resulting history accepts after $`s-1`$ transitions and the [compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) gives one balanced graph of the scheduled size.

## An intermediate variant

With the isolate fixed, one may instead require just $`L[(n-2B)(n+1-2B)]\le0`$. This is the [supervisor's split test](https://github.com/amcnamara/research-complexity/blob/54727d893f05e7bbf031e208c3806b22afcdaa17/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/ball_moments.md#the-local-accounting-identity), also analyzed in [PRIOR's certificate](https://github.com/amcnamara/research-complexity/blob/088239cb8ff81f8b165a71eb0399d29b565dcec9/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-prior-laws/aggregate.md#a-sufficient-local-certificate). Replace $`n+1-2B`$ by $D$ in the quadratic by multiplying the incidence equalities by a constant or one unary term at a time. Three names suffice. The result is $`L[D(D-1)]\le0`$, a sum of nonnegative single-site and distinct-pair penalties. It excludes eligible failures and any pair of defects. The neighbour argument then excludes uncovered names. It also makes corners pairwise exclusive.

Some corner must be supported. Otherwise the weighted cut cancellation with a retained root gives zero tied first-column mass, excluding any $X$ root by retaining it. Then the signs exclude $Y$ too. The entire root class is now a backward-closed event avoiding $Y$, impossible by summing up to one observed root. Roots exist by the unsigned count. Fix one positive corner answer at the price of a single name. Its own unit contribution and pair exclusion give (1) in the residual laws by the slot count. Apply the weighting as before. This argument avoids the longer corner-finding walk of the earlier test because the preorder is available. The split test has a different linear coefficient from the centred square alone.
