# From a small vote square to measured rows

Use the [model](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/result.md#common-data) and the [absolute error rules](loss.md#absolute-errors). Throughout this file the scale is $`e=Q=4L[(B-n/2)^2]`$. Write $`b=p(E)`$ for the current mass of the whole retained observation. Equalities with $`\simeq`$ have absolute error $`O_*(Q)`$, uniformly in all external observations in the budget. In particular, a conclusion that $b$ is small means the **specified observation** is rare. There will be no divisions by $b$.

## Start with one measured corner

In the original normalized laws use the [incidence accounting and strip inequality checked at the parent](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#the-centred-test). We need

```math
 \begin{aligned}
 D&=A+U+2F,\qquad L[D-1]=n-2L[B],\\[0pt]
 P&=L[D(D-1)]=Q+L[D-1],\qquad 0\le P\le3Q,\\[0pt]
 2c[M]_E&=(n-1)b+[A-U]_E.
 \end{aligned}
```

Here $M$ counts checked roots, $A$ corners, $U$ uncovered nonisolates, $F$ failed eligible votes. These are formal sums on named readings. In particular $`Q\ge0`$ and $`|L[D]-1|\le2Q`$. The only long strip used for this invocation is the [parent's scalar strip](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/scalar.md#budget-and-quantifiers). Its conclusion is an inequality on the **original** laws, even when $Q$ is positive.

Each pair of distinct defect units is charged in $P$, including two units on one eligible failure. Hence $`2L[F]\le P`$. The mass of uncovered nonisolates is small too. With one retained, inspect a neighbour. A second uncovered nonisolate costs a distinct pair. A covered neighbour has a checked owner. Query that owner and its first eligible tail. A success certifies all one-step neighbours as checked, so every edge out of its listed positions leads to coverage, impossible. A failure costs two units. This is [the same neighbour test](https://github.com/amcnamara/research-complexity/blob/7002ba4dcaa189c3dbe5b82b32fb7df50df0709a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-free/review.md#incidences-and-the-first-two-tests) with the prohibited cases now charged. Sum the bounded refinements and starting names. Thus $`L[U]\simeq0`$ and $`L[A]\simeq1`$.

For each name and each of its full checked-corner answers $`\kappa`$, use unnormalized restrictions retaining it. The sum of their masses is $L[A]$. For any $E$ including this answer, other corner occurrences cost pairs. Restriction and the exact incidence equality give

```math
 [A]_E\simeq b,\qquad [M]_E\simeq s^2 b . \qquad (1)
```

Any local rule violation at a checked root costs small mass by adding its eligible tail. This applies to simultaneous comparisons of roots by a union bound. On the remaining readings use the [checked ports](https://github.com/amcnamara/research-complexity/blob/65c92b2356fd6c203e4bb7815879cd642ee42c06/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-symmetry-degree/ports.md#exact-neighborhood-checks) and [cell rules](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md). In particular horizontal and vertical steps $h,v$ have reciprocal inverses, commute and preserve the first-row and first-column flags $Y,X$ respectively. The rules for symbols, head flags, tag and moves are tested at the actual cells. For reindexing, insert also the local certificate at a target or at an alleged inverse source when necessary. Each excluded reading still projects to an eligible failure. Hence summing a bounded test over checked roots, including the required auxiliary readings, is unchanged up to small error upon moving its argument by $h$ or $v$. This also holds for inverse moves. We use [the incidence rule](loss.md#absolute-errors) with each external parameter fixed.

## Tilt without a conditional denominator

Write $`W_X,W_Y`$ for the corresponding flag totals on checked roots. Summing the [two sign differences](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#the-two-transports) equates their masses with that of zero signs, up to small errors. With $a$ a retained root, apply the preorder rule

```math
 {\bf1}_{vx\preceq a}-{\bf1}_{x\preceq a}
       =Y(vx)-{\bf1}_{x\sim a}.
```

For a nonwrap there is no intermediate class. On a wrap the destination is first and the source maximal. Summing over roots and also summing with weight $`X(x)=X(vx)`$ gives

```math
 \left[\sum_x {\bf1}_{x\sim a}\right]_E\simeq [W_Y]_E,\qquad
 \left[\sum_x X(x){\bf1}_{x\sim a}\right]_E\simeq [A]_E\simeq b.
```

In these sums and below, comparisons are zero off the checked-root domain. Sum over tied pairs $`(a,x)`$ with $X$ at $x$, including the diagonal. First conditioning on the answer at $a$ gives $`[M]_E`$. First conditioning on $x$ gives $`[W_X W_Y]_E`$ and the sign transport at this very refinement gives $`[W_X^2]_E`$, all up to small errors. Thus

```math
 [W_X^2]_E\simeq[W_XW_Y]_E\simeq s^2 b.
```

Use the unnormalized version of [the positive change of measure](https://github.com/amcnamara/research-complexity/blob/53cdd81340f6437c0b64961cebe928439e183bdc/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-free/reweight.md#a-positive-change-of-measure). For every observation extending $`\kappa`$ put

```math
 p'(E)=s\,p(E)+[W_X]_E .
```

The extra position is summed out with its comparisons. Nonnegativity and restriction are exact with one fewer name, by termwise projection. The total of these measures over all choices of $`\kappa`$ is at least $`sL[A]`$. Any previous small exceptional mass stays small by expansion with the extra indicator. Identities (1) and both transport identities hold in each new measure by applying them at every refinement by the extra root. Moreover

```math
 [W_X]'_E=s[W_X]_E+[W_X^2]_E\simeq s p'(E),
 \qquad [W_Y]'_E\simeq s p'(E).
```

Now use these measures throughout, suppress primes and take $b$ to mean the new retained mass. Every tied row has mass $`sb`$ and first-column mass $b$ up to small errors. Its last column has the same unit estimate by horizontal transport of the first. The same applies to each physical tape head by the [arrival proof](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#cancel-up-to-an-observed-row). Specifically, sum arrivals in the weak prefix through the retained row. The initial contribution is the corner. All other arrivals pair with departures in the strict prefix by local moves and immediacy, including horizontal displacement. The common local direction on adjacent uncut cells prevents two arrivals at the same cell, with exits across the cut forbidden. The only unpaired terms cost local failures. Subtracting the strict prefix leaves the unit estimate. Each of these estimates holds after retaining any of the tested terms. Repeated representatives therefore agree up to small exceptional mass.

## Induction and short returns

A bounded violation indicator $V$ on roots, or just on the vertically invariant first column, is small on observation if it vanishes at $Y$ and $`V(vx)\le V(x)`$ on nonwraps, both except on small mass. Indeed, retain a violation and its witnesses at $a$. Reindex and use the two hypotheses to obtain

```math
 \left[\sum_y V(y){\bf1}_{y\preceq a}\right]_E
 \le \left[\sum_x V(x){\bf1}_{x\prec a}\right]_E + O_*(Q).
```

The difference includes the retained mass $b$. This is [order induction](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/cuts.md#induction-on-the-order-with-no-fixed-ranks) with an error for every missing comparison or local implication. The test at an argument can use its own bounded paths and fixed parameters. This proof uses no rank or repeated conditioning along an unknown chain.

Let

```math
 L_0=2\lceil\log_2(6s+1)\rceil,\qquad J=j+2.
```

Use $`L=L_0`$ for strip length in the stack calculation, distinct from the expectation functional. A vertical list from $Y$ to a wrapping source with $`r\le\max(2L_0,J)`$ successive classes costs small mass. With the list fixed, every observed root must tie one of those classes by the extremal and immediacy tests. The first-column total is therefore $`rb+O_*(Q)`$ instead of $`sb+O_*(Q)`$, and $`s-r\ge1`$ for large schedules. The endpoints may be in any column. Consequently a vertical strip of $`L_0`$ edges avoiding the wrap is available forward or backward apart from rare readings. Try forward first. Tied rows make the same choice, by adding the vertical steps together and testing ties and flags. Individual failures in these paths are charged to their local tests.

## Horizontal order and the cost of the residues

Use the [actual strip calculation](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#a-cut-and-a-cyclic-residue) on a tied row, with a retained first-column reading. For a multiplier word with products $`P_0,Q_0`$ of first and second factors let $`M_0=\max(P_0,Q_0)`$. The weighted carry sum supplies an interval start $`\phi`$ modulo $`M_0`$. On an uncut horizontal step the word is preserved and the next start advances by the chosen endpoint digit $`D_0\in\{1,\ldots,6\}`$. This is a local equality of integers on valid paths, using one commuting square at each height and the carry equations. It costs small error on joint readings by the path tests above. Importantly,

```math
 6s\lt 2^{L_0/2}\le M_0\le 3^{L_0}\le 9(6s+1)^4.
```

Here are the details that make the strict order robust.

1. Disagreement with the retained tag or word cannot increase along a horizontal step. It is unchanged off the cut and absent at the first column by uniqueness, all except on small mass. By reindexing, total decreases are also small, as the increase and decrease terms are nonnegative. Hence the disagreement is invariant up to small error. With a disagreement retained, restrict it to the offending word. This subset is invariant too, as the word passes along uncut steps and disagreement on a cut edge has small mass.
2. On such a subset let $`F_r`$ be the joint mass of intervals covering residue $r$. The change $`F_r-F_{r-1}`$ is beginnings minus marks just after the intervals. Reindexing pairs these marks, so the change is small. One retained interval gives coverage at least $b$ at some residue, hence at least $`b-O_*(Q)`$ everywhere by at most $`M_0`$ additions. But $`\sum_r F_r\le 6sb+O_*(Q)`$, so $`(M_0-6s)b\le O_*(Q)`$. The integer gap is at least one. This proves common tag and word. The same argument excludes any observed member of a horizontally invariant subset avoiding the first column.
3. Include the last column and shift all keys by subtracting the first start modulo $`M_0`$. If $T$ is the residue just after the last interval, the full coverage now satisfies
```math
 F_r-F_{r-1}\simeq b({\bf1}_{r=0}-{\bf1}_{r=T}).
```
The missing cancellation is the last-to-first step, unique by the unit estimates. If $`T=0`$, retain the first interval and use the previous constant-coverage contradiction. Otherwise $`F_r\simeq f+b`$ on $`[0,T)`$ and $`F_r\simeq f`$ on $`[T,M_0)`$, with $`f=F_{M_0-1}`$. A retained interval hitting the latter part, or two distinct retained intervals meeting in the former, imply $`f\ge b-O_*(Q)`$. Again the total coverage is too small. This proves disjointness, absence of wrap and immediacy of each uncut step on observed comparisons, outside small mass. Keys can be reused in all summands sharing the same first root.
4. For a retained $a$ and its vertical image, compare $`{\bf1}_{x\lt a}`$ with $`{\bf1}_{vx\lt va}`$ in the two horizontal orders. Their horizontal differences coincide at ordinary steps and at the cut, by [immediacy and commutation](https://github.com/amcnamara/research-complexity/blob/c3cbdc31bc434b6cc7608837e7024dba3833d10b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-axis/order.md#the-order-is-preserved-in-time). They agree at the first column. The disagreement set therefore qualifies for step 2. This gives preservation across time without iterating a support minimum. Equality and distinctness transport by the inverse moves.

A horizontal walk from the first column returning to it within $J$ moves would leave an invariant complement in the tied row. Retain the list. By step 2 each observed member of that complement costs small mass. The row then has mass at most $`Jb+O_*(Q)`$, contradicting its count unless $b$ is small. Thus a prefix through position $J$ is available. No simultaneous vertical strip at each position of this prefix is required. The closed-list test uses the known joins and applies the interval argument to a disputed member of the complement.

## The physical clock

Retain the initial vertical path of representatives from the chosen corner through source $`j+1`$. One representative per row suffices. Sum over all these path readings in each weighted measure. Local failures and early wraps have small total mass by the preceding calculations, and every valid next name is specified by the current port. Thus the total path mass over all corners is at least $`sL[A]-O_*(Q)`$. Fix one such path below. Conclusions with this fixed path apply also with additional external observations.

We spell out the losses in [the time proof](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md). For each tested row inspect one horizontal prefix through position $J$ when needed. Commutation identifies each place in a successor prefix with the image of its predecessor. Check one diamond at a time, with both prefixes fixed. A prescribed finite prefix update that fails costs $`O_*(Q)`$ by summing these errors. In the retained setup list, a wrong prefix at the next row requires either a failed update or a wrong prefix at the preceding row. Add the preceding prefix, with no simultaneous rectangle. At most $`j+2`$ such recurrences are needed, with a single uniform factor per step. The corner initialization and the indexed tags therefore enforce Begin, mandatory mark and subsequent marks or End up to rare readings.

**End too late.** If the last retained source still writes a mark, the next row has left delimiters at zero, marks in positions one through $`J-1`$ and timer heads at $J$. No right delimiter can later enter the first $J$ places. During the remaining guess the heads only move right, End writes at those heads and later moves create no delimiter. The left delimiter is confined to the first column from Begin. These are the [preserved prefix and single-site tests](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md#exclude-a-longer-guess). Apply order induction to failure at a representative for the prefix and at a cell for the left delimiter. A retained violation can only be paid for by initial or one-step errors. During setup the data and timer heads move together, and Start is at zero by the delimiter check.

At test or hold ticks let $`x_i`$ be the position of timer head $i$ clipped at $J$, as read from the first $J$ places. Use $`p_i=x_i`$ when directed right and $`p_i=J-x_i`$ when directed left. Set the potential to zero at setup and stop. Let $`r_0`$ be the tick indicator and $`r_i`$ the outgoing signals. On a valid comparison,

```math
 (J+1)r_i+p_i'-p_i\le r_{i-1},\qquad 1\le i\le d.
```

A signalled move gains at most one even when entering the prefix. A relay starts at directed potential $J$ and resets it. All relay at the final tick. A failing comparison is rare by the prefix and actual head checks. Sum over first-column roots and transport vertically. Potentials cancel up to small errors, also on the wrap. The stop has mass $b$ up to small error by the inverse step at the corner and the required final tag. Its only possible incoming instruction is the final relay. Thus the last signal has that mass. There are at most $`(s-1)b+O_*(Q)`$ test ticks in mass. Iterating the inequality $d$ times gives

```math
 ((J+1)^d-(s-1))b\le O_*(Q).
```

The coefficient is a positive integer. Such paths have small total mass.

**End in the retained list.** Let $g$ be the observed guess, with $`1\le g\le j`$. The [timer projection](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md#a-short-guess-supplies-a-readable-clock) is checked on one prefix through $`g+1`$. End writes right delimiters and moves left. Return and Start use the prescribed positions. The running timer digits are the directed positions in base $`g+2`$, with the first timer least significant. Each signal increments or resets a digit and passes the carry, including during hold. Begin through End are tested with their retained tags. The allowed later projections are those in this deterministic ledger, including the separate accepting stop. On a nonwrap a valid projection must advance to the next one by the head and tag tests. A failed successor check costs a local failure, wrong head reading, tag disagreement or failed prefix comparison. Apply order induction to the failure of this bounded projection test. This enforces the projection up to small mass. It uses no single globally observed stack of digits.

The index $`\tau`$ is the prescribed setup index, then $`2g+3`$ plus the digit value on running rows, then $`S(g)-1`$ on the stop. Here $`S(g)=2g+4+(g+2)^d`$. The increment on first-column steps is one except for $`1-S(g)`$ on entry to the corner. Assign a default on rare malformed readings. Summing increments costs at most an extra factor polynomial in $s$ from index magnitudes. Thus $`(s-S(g))b\simeq0`$, and all paths with $`g\ne j`$ are rare. For $`g=j`$ keep the entire initial path.

**Comparison.** The sum over first-column readings at any index $`0\le t\lt s`$ is $`b+O_*(Q)`$ by vertical transport from zero, with at most $s$ additions. For an additionally retained representative $a$ of measured time $u$, let $`B_t`$ be the mass at time $t$ weakly before $a$. As in [the comparison recurrence](https://github.com/amcnamara/research-complexity/blob/e5b39d74baa9a397620453f1ced43debacbb5b2b/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize-order/time.md#compare-computed-indices), the inverse image of a weak prefix is the strict prefix for a nonwrap. The only representative tying $a$ is $a$ itself up to small error. Thus

```math
 B_0\simeq b,\qquad B_t\simeq B_{t-1}-b{\bf1}_{u=t-1}
 \quad(1\le t\lt s).
```

This gives $`B_t\simeq b{\bf1}_{t\le u}`$. A contrary pair retained together costs small mass by the appropriate sum or its complement. Two distinct representatives at the same computed index also cost small mass by the unit estimate. Hence a **single** time reading can be inserted for all names in a tied row and a pair for consecutive rows. Everything was proved with the external observation unchanged.

[Coverage.lean](Coverage.lean) verifies the weak-versus-strict cut arithmetic and the integral coverage gap with absolute errors. For the latter, subtract $`b{\bf1}_{[0,T)}`$ from the coverage when needed, then enumerate the residues from an observed excess around the circle. The adjusted total is still bounded by $`6sb`$ plus the error. Taking one uniform error upper bound for the individual estimates gives exactly the hypotheses of `excess`.
