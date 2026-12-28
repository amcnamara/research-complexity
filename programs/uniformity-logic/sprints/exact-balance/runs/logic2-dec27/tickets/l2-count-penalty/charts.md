# How many letters can a damaged square system carry?

COUNT · candidate · [graph accounting](penalty.md) · [Lean](Charts.lean) · [tests and budgets](charts.py)

Fix the data before the letter count of [(5)](penalty.md#labels-and-letter-cost). The permutations $`H,V`$ may fail to commute. Let $S$ consist of all corners and all cells with no vote. Write $`s=|S|`$. For loss $`\delta\ge1`$ we have $`s\le3\delta`$. All other cells certify commutation and the whole rule at their own sites. Let $`b=\ell(q)`$ for the fixed alphabet. We prove

* for the [six-direction rule](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/ruler.md), the log number of possible letter arrays is at most $`19000b\sqrt{ms}`$,
* for the original rule, the leading rate at any bounded loss is at most the entropy of the **digit fields alone**, with an effective bound for all losses given below.

Local injectivity is needed because counting words on a patch with identifications as though they occupied that many different cells can underestimate the total.

## Charts of the completed permutations

Use ordinary graph distance in the moves $`H^{\pm1},V^{\pm1}`$, with infinite distance across components. At a centre $x$ write
$`f(i,j)=H^i V^j x`$ for integer coordinates. If the square $`[-R,R]^2`$ in these coordinates misses $S$, all internal horizontal and vertical adjacencies are correct. Horizontal steps hold by definition. For vertical steps start at column zero and propagate each vertical equality right by commutation, or left by commutation and cancellation of $H$. Hence **every** path of length at most $R$ from $x$ stays in this image. Conversely a centre at distance greater than $2R$ from $S$ has the entire chart disjoint from $S$, since the displayed words have length at most $2R$.

For the first implication, every centre at distance at most $R$ must have a normal word reaching $S$ with both absolute exponents at most $R$. Each such word is bijective, so

```math
 |\{x:\mathrm{dist}(x,S)\le R\}|\le (2R+1)^2 s .
 \qquad (8)
```

[Becker and Mosheiff, Definition 4.1 and Lemma 4.20](https://arxiv.org/pdf/1811.00578v1#page=33) already reduce short words to sorted words when a whole box passes their equations. In the free abelian case [their tests](https://arxiv.org/pdf/1811.00578v1#page=17) include all signs of the commutators. That lemma would also suffice for the order in (8) by enlarging $S$ by a constant factor. Indeed every signed unit square travels round a translate of the forward square. For each of the finitely many orientations its starting point is a fixed word in the moves applied to the lower-left site of the square, taking the path along the sides. Failure implies a forward failure at that site. The direct proof above uses only the forward test and keeps the displayed constant.

[Charts.lean](Charts.lean) proves the vertical propagation and the short-route implication assuming bijective step laws and commutation away from the bad set. It uses `propext`, `Classical.choice` and `Quot.sound` under Lean 4.19.

Within a nonsingular chart the column flag $X$ is constant vertically and the row flag $Y$ horizontally. They cannot both occur since their intersection is a corner. There is at most one marked line. Indeed for two successive $X$ columns the intervening segment, from the first through the column just before the second, has exactly one sign zero in every row. It is narrower than the number of rows, yet each column can contain at most one zero since there are no vertical cuts. The other case is symmetric. A square of side at least $R$ can therefore be taken entirely free of marked lines in the chart of side $2R+1$.

Suppose two distinct coordinates in $`[-L,L]^2`$ have the same cell, where $`R\ge L`$. Their difference $`(u,v)`$ is a period of the entire chart wherever defined. Indeed both copies can be moved in parallel by each common step or inverse step. The domain of pairs separated by that vector is a rectangle and is connected. In particular the unmarked square just obtained has this period, with $`0\lt\max(|u|,|v|)\le2L`$. We exclude such periods next. This use of repeated windows is related to the [earlier finite-patch argument](https://github.com/amcnamara/research-complexity/blob/1681f30f11ca4f9f62b4b98cf95a82a740d6252d/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/windows.md). That argument uses a different auxiliary tile set and excludes short accepting histories. We charge actual corners to $S$ even at accepting sizes.

## Two finite period estimates

**Changed rule.** Use $R=8L$. Recall [the block alignment and descent](https://github.com/amcnamara/research-complexity/blob/3f61503bfbae6904c4962ea1b731b5d1e732ebdd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-canonical/ruler.md#every-uncut-plane-has-no-nonzero-period). We spell out the finite version. In each of the six displacements, two equal colours with only ignored colours in between must themselves be ignored. This follows by propagating their signals. Every step between sites of the square stays inside on its unit moves, since coordinates change monotonically along that particular step.

Represent the three colours by the nonzero vectors modulo two. In a two-by-two block an equal pair must have colour the parity of its displacement. There is exactly one repeated pair. A triple or two disjoint pairs violate the parity condition. The two other positions have distinct colours whose sum is that displacement. Their position parities plus their colours give one common offset $o$. The colour at every position $z$ of the block except parity $o$ equals $`(z\bmod 2)+o`$. This offset is unique. Adjacent blocks agree. For a shared column the vertical parity colour is $`(0,1)`$. With none or one of that colour present, the shared cells determine the offset. With two, different orders of the two other colours on the outer columns would give equal active colours at displacement $`(2,1)`$. The horizontal case uses $`(1,2)`$. This proves agreement throughout any rectangle with both sides at least two.

If a square of side $W$ has a period of maximum norm $D$ with $`W\ge4D`$ and $`D>0`$, the overlap contains a two-by-two block. The period preserves the offset, so both components are even. Restrict to the positions of parity $o$ and divide the coordinate differences by two. In each doubled step the inserted site has precisely the ignored colour. Thus the same six endpoint constraints hold on the restriction. It contains a square of side at least $`\lfloor W/2\rfloor`$ with period of norm $D/2$. Iteration contradicts integrality. This proves injectivity on $`[-L,L]^2`$ without assuming a plane extension.

**Original rule.** Use $`R=64L\,3^{2L}`$. In an unmarked square of side $W=R$ the multiplier is constant across each row and the horizontal carries match. If $v=0$ take a width of $`|u|`$ starting at the left. The rightmost outgoing carry equals the first incoming one by the period and the next column. Summing the multiplier equation makes the successive positive digit sums double or divide by three exactly. None can repeat, though there are only $`6|u|`$ possible sums.

Otherwise reverse the period if necessary to have $`v>0`$. Choose the same interval of length $`W-|u|`$ in each row so its translate by $u$ stays inside. Let $`D_j`$ be its digit sum in row $j$, starting at zero. The sums $`D_0,D_v`$ differ by at most $`12|u|`$ by cancellation of the overlapping intervals. Each vertical step satisfies
$`q_j D_{j+1}=p_j D_j+e_j`$ with $`|e_j|\le3`$ by telescoping carries. Thus for $`P=\prod_{j\lt v}p_j`$ and $`Q=\prod_{j\lt v}q_j`$,

```math
 |QD_v-PD_0|\le v3^v,\qquad
 W-|u|\le D_0\le(v+12|u|)3^v.
```

Each error uses at most $v-1$ other factors, each at most three. The second inequality uses $`|P-Q|\ge1`$ since these are powers of two and three with positive total exponent. This contradicts the chosen width. The argument is the finite-error form of [the compiler's multiplier test](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#why-a-corner-exists-before-balance-is-used).

## Information on one square

Take any axis-parallel $L$ by $L$ subsquare inside such an injective patch. There is at most one marked line. Split at the entering cut, into at most two rectangles. No comparisons strictly inside a rectangle cross a cut. The following are upper bounds on possibilities, dropping any extra tests from outside.

1. There are at most $2L+1$ flag patterns. On each rectangle the signs are monotone along both axes after reversing one axis. Each of the two threshold sets is recorded by a monotone path using at most the sum of the two side lengths in bits. Together the flags and signs cost at most $10L$ bits.
2. Give the first time row and both outer columns of each rectangle, and the common tag in every row of each rectangle. The one-sided transition rule determines all remaining tape symbols and head bits from the preceding row. Every required neighbour for an interior update lies in the rectangle. The cost is at most $8bL$ bits, also for thin pieces.
3. For the changed auxiliary rule supply the band of width two along the sides of each rectangle, at most $16bL$ bits. In increasing column order, then increasing row order, every interior site has all six predecessors earlier. Their first three signals determine at most one colour, since any two proposed colours are distinguished by the direction ignoring the third. All copied signals and both stored indices follow. The right carry is then the next first carry, using the supplied band as necessary. This argument needs no boundary values at the actual cuts.
4. For the original auxiliary rule set $`L=k^2`$ and partition the patch into $k$ by $k$ squares. Discard at most one row or one column of blocks touched by the marked line, at most $`k^3`$ sites. Every other block restricts to an allowed digit record with new cuts at its boundaries. This uses the freedom of terminal carries and the last multiplier. Use $192$ possibilities at each discarded site.

Thus the log number of patterns is at most

```math
 64bL \quad\text{for the changed rule},\qquad
 k^2\log_2 A_k+(64b+8)k^3 \quad\text{for the original}.
 \qquad (9)
```

Here $`A_k`$ is exactly [CLOCK's digit count](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#counting-the-free-fields). The product alphabet has no extra unspecified entries on a passing cell.

## From patches to the whole array

Use the projection bound of [Shearer's lemma, Madiman and Tetali, Proposition I](https://arxiv.org/pdf/0901.0044#page=1). When each point of a set is covered at least $d$ times by an indexed list of patches, the log number of restrictions to the set is at most the sum of the log pattern bounds divided by $d$. Indeed use the uniform distribution on distinct restrictions, order the sites, and expand each patch's entropy by the chain rule on the sites in the set. Conditioning on all earlier sites can only decrease each summand. This proves the bound even for repeated patches.

For each site at distance greater than $2R$ from $S$, take **all** $`L^2`$ patches of side $L$ containing the origin of its chart. They have distinct lower-left anchors by injectivity. Each is determined as a list of cells by its anchor and the nonnegative normal words with exponents below $L$. Retain each anchor once over all sites of interest. Every such site remains covered at least $`L^2`$ times. The chosen sets of coordinates depend only on the fixed permutation and exception data.

For the changed rule first charge the sites within distance 16 separately at $`1089bs`$ bits by (8). For $`L=1,2,4,\ldots`$ cover the layer of distances strictly greater than $16L$ and at most $32L$ with $`R=8L`$. Infinite distances are impossible on a nonempty component, since otherwise the chart there would inject arbitrarily large squares. Each anchor used is within distance $34L$ of $S$, giving at most $`\min(m,4761sL^2)`$ distinct anchors by (8). Applying (9) to these layers and multiplying their restriction counts gives

```math
 F(n,\delta)\ \le\ 1089bs+64b\sum_{L=1,2,4,\ldots}\min(m/L,4761sL)
 \ \le\ 19000 b\sqrt{ms}.
 \qquad (10)
```

Here we mean that the right side can be used as the letter bound for each fixed $`m,s`$. Split the sum at $`\sqrt{m/(4761s)}`$. Both geometric tails together are at most $`4\cdot69\sqrt{ms}`$. Use $`s\le m`$, with the empty array handled separately. Since $`s\le3\delta`$ and $`\delta\ge1`$, a sufficient penalty from [(6)](penalty.md#labels-and-letter-cost) is

```math
 h_{\rm can}=4+6U+32\ell(n)+40000 bU .
 \qquad (11)
```

For the original rule use just one scale $`L=k^2`$ and $`R=64L\,3^{2L}`$. Charge the sites within $2R$ by (8) and use at most $m$ anchors for the rest. Put

```math
 B_k=\frac{\ell(A_k)+(64b+8)k}{k^2}.
```

This gives a letter bound $`m B_k+3\delta(4R+1)^2 b`$. Use $`2cm\le n+3\delta`$ in (3) and $`\delta\ge1`$. We obtain a second sufficient original penalty

```math
 h_{\rm orig}=4+6U+32\ell(n)
   +\left\lceil B_k\frac{n+3}{2c}\right\rceil
   +3(4R+1)^2 b .
 \qquad (12)
```

One can always take its minimum with (2). Take $`k=\max(1,\lfloor\sqrt{\ell(n)/16}\rfloor)`$. Then $`R^2=O((\log n)^2 n^{(\log_2 3)/4})=o(n)`$. The [area entropy limit (4)](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/mass.md#an-explicit-lower-bound-without-the-transfer-matrix) gives $`\gamma=\lim_k k^{-2}\log_2 A_k`$, with $`1/5\le\gamma\le2`$. Hence (12) has ratio to $n$ tending to $`\gamma/(2c)`$. Conversely at $`n=2cw^2+2`$ for accepted $w$ the [unit-loss bound (7)](penalty.md#what-loss-one-means) forces at least this limiting ratio. For every machine with unbounded accepted times, the least penalty as a function of all even orders thus has **limsup ratio exactly** $`\gamma/(2c)`$. This need not be its pointwise ratio at every order.

All schedules are effective. Even direct enumeration of $`192^{k^2}`$ candidate arrays for the small $`A_k`$ takes polynomial unary bit time, with $`O(\log(n+2))`$ bits per array and polynomial work in that bit length per check. The remaining integer operations in (11)–(12) take polynomial time in $`\log(n+2)`$ for fixed alphabet. The large constants are upper bounds. These schedules contain no advice about the entropy limit.

## Finite tests

[charts.py](charts.py) checks (8) and propagation on every permutation pair through five points at three radii. It checks the actual layers and anchors of a twisted seam, the geometric sum at 480 parameter pairs, all 12 possible two-by-two phases and the 24 admissible overlaps in each orientation. It also computes the three penalty formulas on size controls using the [transfer implementation](https://github.com/amcnamara/research-complexity/blob/5effaeeb320312b3b11237d596c534cdbcafc388/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock-mass/count.py) only at the small side $k$. The finite tests do not certify the whole entropy argument.
