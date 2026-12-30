# Matching depth at unit error on integer prices

Keep the [branched assignments](branches.md). Replace differentiation by a whole box of prices that fixes every first maximum, including gates with offsets. The key is that at most **one word per comparison** can hide every large coefficient. At the end, a near-optimal slice of a lift gives an outer approximation to the ordinary matching polytope. The slice needs no assumption on the precision of the lift.

## Claims and budgets

Use $d,L\ge1$, an integer comparison budget $`1\le B\lt 2^L`$ and the [signed model](depth.md#model-and-descent) of arbitrary real affine combinations, constants and finite nonempty maxima with arbitrary sharing. A physical maximum of arity $f$ costs $\binom f2$ comparisons. A network of depth at most $d$ has at most $d$ maxima along any one path from inputs or constants. All choices of representation precede the prices.

Start from a square or the complete graph on $2q$ vertices for even $q\ge4$. Let $H$ be the perfect matching polytope after $d$ expansions of length $L$. Let $E$ be the final edge count, the starting edge count multiplied by $`(7L+1)^d`$. Put

```math
 J=1+5EL(B+1).
```

The box of radius $W$ uses **all integer inputs** with absolute values at most $W$ in every coordinate. There is no randomization.

1. For the square start, no such network approximates $`h_H+C`$ within one on the box $`W=5J^d`$, for any finite convex addition $C$ on the real box. This includes support after arbitrary polytope addition. The matching-only upper comparison in [the sparse proof](branches.md#upper-and-lower-comparisons-on-one-fixed-face) is exact at depth $d+1$.
2. For the complete start put $D=\binom q2$, $T=16q(D+1)$ and $`W=2T J^d`$. Suppose $`|h_H-(G-f)|\le1`$ throughout the integer box. Here $f$ is one network as above. Let $G$ be the maximum of affine functions of the prices indexed by a single real polyhedron with $b$ inequalities and free equations. Both slope and intercept must be affine in the indexing point. Values must be finite and attained at the tested prices. Then

```math
 b+2D+1\ \ge\ 2^{\Omega(q)} .
```

In particular this covers $H+Q=R$ with $`G=h_R`$ from any lift and with $f$ approximating $`h_Q`$ on the stated integer box. The graph in the second case may have high degree at the base vertices. No such dependence is needed for the first case.

These claims use the [supervisor's integer restriction and terminal probing argument](../../reports/2026-12-29-192116-depth.md) at `720ed8d2bb853df6ec8e6e18545bbf2205740073` as a starting point. Its register uses a quadratic comparison and its terminal target is correlation. The matching argument needs different price perturbations and a different transfer to ordinary cost. In the [related coupled-section comparison](../../reports/2026-12-29-193616-matching-sections.md) at `3209fe62638f13a3b5c60df5588f16f8cdaa650b`, the target is correlation and the positive formulation can itself contain matching constraints. Here the target is matching and the positive cost counts ordinary inequalities. Giving a complete matching cone for free would invalidate the second test.

## One step with an explicit margin

Write $s\le E$ for the number of old edges in this step. Use $r\ge1$ for the next integer radius and $M=5Er$. Choose a word $w$ of length $L$, common to all chains. For each old edge $e$ and slot $j$ independently use two numbers $`a_{ej},b_{ej}`$ in the integer grid $0,\ldots,B$. For the new price vector use only the following nonzero allowances, with $`|p_e|\le r`$ the old prices.

| Position | Price |
|---|---|
| First connector of edge $e$ | $`p_e+M\sum_j a_{ej}`$ |
| First edge of alternative $`w_j`$ | $`M a_{ej}`$ |
| First edge of the other alternative | $`-M(1+b_{ej})`$ |

This stays in radius $Jr$. For a selected old edge, the connectors pay the first price. For an unused old edge, each permitted branch is strictly better than its alternative, with gap at least $M$. The old score is thus preserved plus the constant $`M\sum_{ej}a_{ej}`$. Every tied old winner has exactly one continuation. All claims apply also to arbitrary real $p$ in that box when talking about the matching scores themselves.

Consider a first maximum, meaning one with no maximum ancestor. A pair of incoming affine forms has a difference with slope $v$ and arbitrary bias. Write $`v_e`$ for the first-connector entry and $`u_{ejc}`$ for the entry on the first edge of alternative $c$. If $`V=\max_e |v_e|=0`$ then the difference is constant in $p$ for fixed grid values. This includes identical restricted forms. Otherwise fix $e$ attaining $V$. Before the multiplier $M$, the grid coefficients at this edge are

```math
 v_e+u_{ejw_j},\qquad -u_{ej(1-w_j)} .
```

At most one word makes **every** one of these magnitudes strictly below $V/2$. Indeed at a slot where two such words disagree the same alternative would be paired in one and disabled in the other. The triangle inequality would give $`|v_e|\lt V`$. There are at most $B$ comparisons. Pick one word avoiding the exceptional words simultaneously. Each visible comparison now has a grid axis of magnitude at least $MV/2$ including the multiplier.

With the word fixed, call a grid point bad for a visible comparison when the magnitude of its value at $p=0$, bias included, is at most $srV$. The probe-dependent part is bounded by $srV$. On a line parallel to that comparison's chosen axis at most one grid point is bad, since $MV/2\gt 2srV$. Thus a fraction at most $1/(B+1)$ is bad per comparison. Their union misses a point. This uses no bound on offsets, weights or relative precision. At the surviving point every first maximum has a fixed winning slot on the **whole** smaller box. Ties within identical restricted forms cause no difficulty.

Replace each first maximum by that single input. The comparison count cannot grow and the maximum depth drops by at least one if positive. Any longest chain of remaining maxima could previously have been preceded by a first maximum, even if some paths skipped it. Initial empty comparison lists work too. Composing the positive envelope with the affine price substitution changes just its slope and intercept maps. Subtract the constant matching offset from it. In the direct comparison, affine substitution and subtraction of a constant preserve convexity of the added function. Error stays at most one, and all price substitutions take integer probes to integers. Repeat $d$ times.

## Terminal tests

For the square, the remaining network is affine. Evaluate on a single edge at $-5,0,5$ with other prices zero. The support of the square has second difference five. Any convex addition preserves at least this much by midpoint convexity, whereas the three errors can change it by at most four. This uses the convex-addition test of [the folded polygon argument](../deep-summand/depth.md), here with no supplied polygon.

For the complete graph, absorb the remaining affine function into the positive envelope. Set all prices to zero except those on the first $q$ vertices. Every matching on these vertices extends to a perfect matching of the $2q$ vertices. For example, duplicate selected edges among the copies and join unmatched vertices to their copies. The projection has many completions. With $j$ selected pairs among the first $q$, assign distinct copies to the $q-2j$ unmatched vertices and pair the remaining $2j$ copies arbitrarily. This gives

```math
 \frac{q!}{(2j)!}\frac{(2j)!}{2^j j!}=\frac{q!}{2^j j!}
```

distinct perfect matchings, each with its own unique continuation through the chosen words and one class. All are tied under the projected prices. Thus the remaining envelope $A$ approximates the support of $P$, the hull of **all** matchings on $q$ vertices, to error one on radius $2T$.

Write $`A(p)=\max_{y\in Y} (c(y)+v(y)\cdot p)`$ where $Y$ retains the $b$ inequalities. For every matching vector $x$ choose an optimizer $y$ at $Tz$ with $`z_i=2x_i-1`$. The same $x$ maximizes at all $`Tz\pm T\mathbf e_i`$, including ties. Comparing the active affine function at the center with the upper bound at the two probes gives

```math
 |v_i(y)-x_i|\le 2/T,\qquad c(y)\ge -1-2D.
```

Indeed the value at the center is at least $Tz\cdot x-1$, while the two probe values are at most their respective scores on $x$ plus one. Subtract, and use the coordinate bounds at the center to estimate the intercept.

Define a projected polyhedron $K$ on variables $u$ by requiring a witness $y\in Y$ with

```math
 c(y)\ge -1-2D,\qquad 0\le u_i\le v_i(y)+2/T \quad(1\le i\le D).
```

This uses $b+2D+1$ inequalities and contains every matching vector, hence all of $P$. For nonnegative real $p$ of maximum coordinate one, set $`a_i=\lceil T p_i\rceil`$. Every witness satisfies

```math
 \begin{aligned}
 T p\cdot u
 &\le a\cdot u\le a\cdot v(y)+2D\\[0pt]
 &\le h_P(a)+2+4D\le T h_P(p)+2+5D .
 \end{aligned}
```

Here $`\sum_i a_i\le TD`$ and every point of $P$ has coordinates at most one. Single-edge matchings imply $`h_P(p)\ge1`$. Thus $K$ is bounded and contained in $(1+1/(2q))P$ by the choice of $T$. To see sufficiency of these tests, deleting edges makes $P$ downward closed in the nonnegative orthant. Its support on a signed vector equals its support on the positive part, which only increases the test against nonnegative $u$. Apply separation. This proves the cost claim by [Rothvoß, §4, Theorem 16 and Corollary 17](https://arxiv.org/pdf/1311.2369#page=20), using [Braun and Pokutta, Theorem 3.1](https://arxiv.org/pdf/1403.6710#page=11). This application is to an outer approximation of the **nonperfect** matching hull. A scaled perfect matching hull would violate the degree equations.

## Transfer and cost

On complete assignment or complete perfect matching, first restrict to the sparse graph and fixed pairs on unused vertices. Price every forbidden edge at $-(2E+1)W$, with probes of size at most $W$ on the graph and fixed pairs at zero. A forbidden edge loses strictly since all graph contributions together have magnitude at most $EW$. Thus radius $(2E+1)W$ suffices on the complete graph with no further depth cost. This restriction also works for the matching part of the mixed projections, by a unit mask forcing zero bits, prescribed unused exits, and no exits on the graph rows. Use the same large negative multiplier on the sum of forbidden indicators, counted once each. All probes are on matching indicators with their singles retained. Replacing products by XOR has no effect on these probes. The exposed full matching readings can be obtained on the triangular dictionary by the [face masks](fibers.md) with polynomial overhead.

With polynomial budgets in the complete order $N$, set $L$ just above the logarithm of the comparison budget, taking $L$ of order $\log N$. Take $d=\lfloor\log N/(2\log(7L+1))\rfloor$, and for the complete base take even $q$ of order $`(\log N)^2`$. Both expanded graphs fit for large $N$ since $`(7L+1)^d\le\sqrt N`$. The required depth is $\Omega(\log N/\log\log N)$ using only $`O((\log N)^2/\log\log N)`$ bits per price. The positive ordinary lift can have any polynomial size in the second test. Throughout, the original locality costs still apply. The price box concerns numerical scores, with no alteration to the physical loops.

The first conclusion is an adverse example against charging depth as if it were ordinary lift size. The second is a lower bound **requiring** a depth hypothesis on the negative term. Neither a polynomial inequality count for that term nor a uniform approximation on a smaller box supplies that hypothesis.

## Checks

[Grid.lean](Grid.lean) proves uniqueness of a word with small axes, simultaneous grid avoidance given thin bad sets, the scalar line separation and the slope estimate. Grid avoidance uses an injection that stores an additional independent letter in the axis of one bad comparison if every grid point is bad. All four declarations use only `propext`, `Classical.choice` and `Quot.sound`, with the [same command](rank.md#verification) on `Grid.lean`. It leaves the face, network and lift transfers as hand proofs.

Run `python3 -B programs/geometric-complexity/sprints/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/local-classes/grid.py`. The [tests](grid.py) cover $2500$ axis tables, of which $42$ would fail a demand for an axis strictly larger than half. Of $256$ explicit grids, $155$ work for three competing biased comparisons on an entire probe interval. All $81$ signed probes on the expanded square recover exactly the predicted winners. The $105$ perfect matchings on eight vertices have the predicted $24,12,3$ completions per matching of size $0,1,2$ on the first four. A twenty-piece envelope on four labels attains the slope error $2/T$ at all ten sign centers. It passes all $729$ ternary tests at scale $T$ and the nonnegative box-corner checks. These finite examples illustrate the constants. They do not certify the general lower bound.
