# Counting a tied row without assigning it a rank

Use [the fixed scans and named ballots](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/result.md#data-and-quantifiers) at $`n=2cs^2`$. Replace the row residues by the following observations. Write $`x\sim y`$ for equality in a total preorder of the queried checked roots and $`x\prec y`$ for strict comparison. All comparisons restrict with the answers.

* The $Y$ roots tie and strictly precede all other roots. Horizontal neighbours tie.
* A vertical step increases strictly with no observed intermediate class, except that a step entering $Y$ starts at a maximum. Tied sources of two vertical steps have tied targets, and strict comparisons are preserved between nonwrapping steps. Use the inverse conditions too.

The exact conditional counts still use the unannotated ball types, with conditioning on the full observations. Keep the simultaneous graph extensions for the balls only. Throughout include any fixed positive external observation in the laws, with slack as costed below. When retaining or adding several answers we include their actual comparisons too.

## The two transports

Use the [local accounting](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#local-accounting-by-names) and [adaptive observation argument](https://github.com/amcnamara/research-complexity/blob/b291d19f5068e2a5bee202b845d6df31a5ffa0d4/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-upper/returns.md#model-and-cost-convention). In brief, let $M$ count checked cell roots, $A$ corners, $u$ uncovered nonisolates and $f$ missed eligible votes in conditional expectation. Root-to-slot and slot-to-root incidences agree on pair observations by the checked-cell disjointness and the ball extension. All four totals are integers independent of the conditioning by the type equations. The single isolate and the shortened corner give
```math
 1+2cM-A+u=n,\qquad 1+cM-A-f=n/2,\qquad A+u+2f=1 .
```
As $`2c\mid n`$ and $`c\gt1`$, the possibility $`A=0,u=1`$ is excluded. Thus $`M=s^2,A=1,u=f=0`$. Adjoin the first eligible tail to a root test. The resulting success certifies the [letter and neighbour tests](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) there. The moves $h,v$ have inverse joins, commute, and preserve $Y,X$ respectively.

Use brackets for the sum over all names of conditional expectations with the root indicator included. Flags in an expression stand for indicators. The quantities $`[X]`$ and $`[Y]`$ are fixed across conditionings by the unannotated type counts. For functions of a bounded reading with parameters retained in the conditioning,
```math
 [F\circ h]=[F\circ v]=[F].
```
Expand the two names of a move in either order by the inverse test. Any auxiliary paths are ordinary adaptive requests, whose branch probabilities are those of the specified tuples. Joint comparisons with the retained parameters agree under restriction. There is no common sampled order on the set of all names.

Let $Z$ be the zero sign and let $P,N$ indicate the positive and negative signs. The [sign rules](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/squares.md#one-family-of-cuts-is-insufficient) give
```math
 P(hx)-P(x)=Z(x)-X(hx),\qquad
 N(vx)-N(x)=Z(x)-Y(vx) .
```
The endpoint restrictions give these identities also on the cuts. Hence $`[X]=[Z]=[Y]=w`$, say.

## Cancel up to an observed row

Fix a retained root $a$. The first class is exactly $Y$, and any source entering $Y$ is in the last class. For a vertical step from $x$ we have
```math
 {\bf1}_{vx\preceq a}-{\bf1}_{x\preceq a}
   =Y(vx)-{\bf1}_{x\sim a}. \qquad (1)
```
For an increasing step this uses the absence of an intermediate observed class. For a wrap the destination is at the bottom and the source at the top. If an observed root ties the source of a wrap it also wraps, by adjoining its own successor. An actual wrap can always be included, using the inverse of a corner.

Sum (1), also summing it with weight $`X(x)=X(vx)`$. The left sides vanish by transport. Under **every** conditioning with $a$ fixed,
```math
 [x\sim a]=w,\qquad [X(x){\bf1}_{x\sim a}]=[XY]=1 .
```
Here brackets around a relation include its indicator. Double count a pair $`(a,x)`$ of tied roots with $X$ at $x$. First sum over $x$ given $a$, then reverse the summation using the first equality given $x$. This gives $`s^2=w^2`$, so $`w=s`$.

The same conclusion about unit mass holds for a given tape head in the tied row. In fact
```math
 {\bf1}_{y\preceq a}={\bf1}_{y\sim a}+{\bf1}_{y\prec a} .
```
Sum the head bits through $a$. The heads at $Y$ have mass $`[XY]=1`$. Every other arrival in that sum corresponds to a departure strictly before $a$, and conversely. For a nonwrap step, the destination is at most $a$ exactly when the source precedes $a$. This is still true with a horizontal displacement because horizontal neighbours tie. A departure has a legal destination, and the local arrival test is exact, with two incoming heads impossible by agreement of the move on the local uncut segment. Reindex the incidences using the inverse moves. Subtracting the strict prefix leaves one head in conditional mass. This argument uses no determinism of earlier reads.

At conditional mass one, two distinct observed representatives are impossible, since conditioning on one exhausts the mass. To include the representative, sum over its name with the defining indicator. To remove it from any smaller experiment use the same normalization conditional on that experiment. In particular this applies to the unique corner, and in a row tied to a retained root to the first column, each tape head and the last column (by horizontal transport). Representatives of different classes of objects may coincide.

## Induction on the order with no fixed ranks

A violation that can be read at a root cannot persist backwards forever. Suppose an indicator $E$ vanishes at $Y$ and satisfies
```math
 E(vx)\le E(x)
```
in supported vertical comparisons, possibly on a vertically invariant domain such as the first column. It may use auxiliary paths at the root and fixed parameters. Retain one positive violation at $a$, including its witnesses. On the domain, sum the left side below and reindex,
```math
 [E(y){\bf1}_{y\preceq a}]
    =[E(vx){\bf1}_{vx\preceq a}]
    \le [E(x){\bf1}_{x\prec a}] .
```
A wrap contributes zero. But the retained root supplies at least one to the difference of the outer sums. This proves impossibility. Equivalently a bounded test true initially and preserved on every nonwrapping step is true everywhere. This proof conditions on one bad event. It does not minimize expected rank over names. It applies also to conditional facts inside a phase, by requiring the test only in that phase and checking every entry into it.

For instance a fixed observed finite vertical cycle with no wrap is impossible even if only its comparisons in pairs and triples are used. If its arrows are deterministic in the laws, fix one of its roots and compare successive pairs with that root. Strict increase forces all the others above it and eventually the last arrow back to it contradicts the comparisons. In [the two orders construction](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/laws.md#fixed-pools-of-names), the first column lies in the region with fixed packets and Split order. Its extra cycle has no $Y$ and all its named successors are fixed. Thus those particular laws already fail here. More generally even a comparison to a root many columns away must obey (1). Conditioning on that remote root and summing along a fixed cycle cancels both endpoints of every edge. A no-wrap cycle can supply no cell tied to that root. Horizontal ties over separate edges also propagate in comparisons with a retained remote root. Separate choices of preorder in widely separated column intervals do not remove these requirements.

## Horizontal comparisons

We record the other comparisons needed later. For $`s\ge64`$, put $`L=2\lceil\log_2(6s+1)\rceil`$. In any tested row a vertical strip of $L$ edges is available without entering $Y$, either forward or backward. Indeed a return from a $Y$ at the first column back to a $Y$ in $`r\le2L`$ steps without intermediate wraps would give a closed list of $r$ successive positions starting at the unique corner. The endpoint ties the start and is the same corner. Any further observed first-column root must tie a position in this list, since the first and last bound the order and no intermediate class is possible. Each position has first-column mass one in its tied row, contradicting $`[X]=s\gt 2L`$. A pair of nearby successive $Y$ marks in another column transfers to the first by adjoining its tied first root and following that vertical sequence. Equalities of neighbouring row classes pass forward and backward by the step conditions. Thus use the forward strip if it works, the backward one otherwise, making the same choice throughout a tied row.

With a retained row parameter the [earlier horizontal comparison](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#a-cut-and-a-cyclic-residue) now works verbatim with ties to the parameter replacing numeric height. Here are the inputs to that calculation.

1. Horizontal moves preserve the row and are invertible on it. Its conditional mass is $s$ and the two endpoints have unit mass. Vertical moves take the tied row to the row of the parameter's successor, with the inverse property on the returns.
2. On the shared strip direction, the multiplier word and the row tag are constant along uncut horizontal steps. Disagreement with a retained first-column value cannot increase on any step and hence is invariant by transport. A disagreement with a fixed multiplier word would give cyclic intervals of lengths from one to six advancing to the next start, with modulus greater than $`6s`$ by [the carry identity](https://github.com/amcnamara/research-complexity/blob/d7745b2c4b805ceb92a77621c98b0bb8ec7f7f42/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-scans/strip.md#the-phase-of-a-strip). The coverage is constant but has sum at most $`6s`$, impossible after retaining one such interval. Thus the whole tied row agrees, even across a putative extra horizontal cycle.
3. With the first and last intervals fixed, coverage differences are the point mass at the first start minus the point mass just after the last interval. The [interval argument](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#reading-order-including-the-last-endpoint) excludes a wrap or an overlap by conditioning on the offending observations. The resulting keys order each tested row with immediate uncut successors. Their comparisons are preserved by $v$ by [the two finite differences](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#the-order-is-preserved-in-time), using commutation and inverse joins.

For $p$ marked roots in a comparison on a pair of rows, allow $`2000(p+1)(L+1)`$ extra names. This doubles [the previous allowance](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#accounting-for-virtual-comparisons) to include both trial directions at the strip readings and the short-return test, which can be checked one strip at a time. The latter uses at most two paths of length $`2L`$ and an extra first-column comparison. The prefix cancellations use a constant number of additional roots and a single local rule test at a time. An induction test involving other bounded paths is charged for two copies of those paths and a retained violation in addition to this allowance.
