# The price of choosing coefficients linearly

There is a tempting way to try to remove the integrality hypothesis in the [degree conversion](integral.md). Make the output **list of coefficients** depend linearly on the input **function**. Then the value on the fixed integer target could be integral, even if the input expansion of that function used real numbers. Here are two exact costs for this approach and a necessary condition that allows random maps without any symmetry hypothesis.

## What is linear

Use the same $N$-label ordering model and let $`F=1-\sum_i s_i`$ be the deficit. Write $X$ for the tournaments with at least one directed triangle. Real triangle columns span all functions on $X$ extended by zero elsewhere, since every point indicator there is a refinement of any one of its triangles. In particular $F$ belongs to this space. A tournament with no directed triangle is transitive.

Consider a real-linear map $L$ on this space, with values in vectors indexed by legal triangle columns. Coordinates refer to the **merged list** before evaluating those columns. Require $`L(F)=Q`$ for a specified list $Q$ proving the deficit. Demand no correctness at any other function. Define its cost by

```math
A(L)=\max_W \|L(W)\|_1 , \qquad (17)
```

where $W$ runs over all triangle columns at arbitrary degree. A random map may instead use $`\max_W\mathbb E\|L(W)\|_1`$, with the same random map applied to all summands. Coefficients at the target may be required to be integers. The input lists need not be integer.

In [the anchored construction](anchor.md) the **evaluated function** is linear for a fixed anchor. Its representation by legal triangles in (3) uses a cover of each supplied occurrence. There is no requirement that expanding a point mass through two different triangle sources give the same vector of literal coefficients. This distinction is essential to the tests below.

## Exact price of a fixed promise

For $`P\subseteq X`$ containing some winnerless tournament, let $`R(P)`$ be the minimum real triangle mass representing $F$ on $P$ alone. Suppose $L$ reads only $P$, meaning $`L(\delta_x)=0`$ for every $`x\notin P`$ in $X$. Then

```math
\min_{L:\ L(F)=Q,\ L\ {\rm reads\ only}\ P} A(L)
=\frac{\|Q\|_1}{R(P)} . \qquad (18)
```

Indeed feed a cheapest list on $P$ through $L$ and use the triangle inequality. For the reverse direction take a real functional $y$ supported on $P$ with $`|y(W)|\le1`$ on all columns and $`y(F)=R(P)`$. This is finite linear programming duality for the absolute-coefficient objective. Split the coefficients into positive and negative parts, one equation per point. Point columns give primal feasibility and bounded dual entries, and $`R(P)\ge1`$. Now take $`L(f)=y(f)Q/R(P)`$. The same lower bound holds for expected cost with $Q$ fixed, or with $`\mathbb E\|Q\|_1`$ in the numerator for a random target list.

For $P=X$ and $Q$ a cheapest integer deficit proof, (18) is exactly the integer-to-real mass ratio for deficits. The two deficit optima differ from their respective full optima by at most polynomial factors in either direction, by (7) and appending $N$ stars. So finding such a map with subleading overhead in the squared-logarithm exponent would itself settle the leading comparison. The upper construction in (18) assumes the desired integer proof in advance. It imposes integrality only at $F$.

For the promise $`P_3`$ of a leading strongly connected component of size at most three, intersected with $X$,

```math
R(P_3)=2\binom N3 .
```

For each oriented triangle $T$ choose a vertex of it and require this vertex to beat all labels outside the triangle. Call the resulting column $`W_T`$. Tournament components are totally ordered by their edges, since edges both ways between components would join them. A nonsingleton leading component of size at most three is a triangle. Its guard succeeds and no lower triangle guard can succeed. If there is a winner all guards fail. Thus summing the guards proves the upper bound. For the lower bound take one test point $`x_T`$ with $T$ above a transitive tail. Each has exactly one triangle, and any column can hit at most one of the test points. All their target values are one.

## Exact price of keeping the source triangle

Suppose each term of $Q$ contains just one directed triangle. Impose the following condition on $L$. For every oriented triangle $T$ and **every** refinement $W$ of $T$, every nonzero coordinate of $`L(W)`$ has $T$ as its unique triangle. This includes a column refining two different triangles, as the same function can be presented under either source. Write $`Q_T`$ for the part of $Q$ assigned to $T$. Then

```math
\min_L A(L)=\max_T\|Q_T\|_1 . \qquad (19)
```

Every $`\delta_x`$ with two different triangles must map to zero. On a tournament with unique triangle $T$, $`W_T`$ agrees with $F$. To see this, each vertex of a nonsingleton strongly connected component lies on some directed triangle. Within the component fix a vertex $v$ and partition the others into those beaten by $v$ and those beating it. Both parts are nonempty. Some edge must point from the first to the second for $v$ to reach the second. Hence on a tournament with one triangle the leading component is a singleton or that very triangle.

It follows coordinate by coordinate that $`L(W_T)=Q_T`$. For attainment define the output on coordinates belonging to $T$ to be $`f(x_T)Q_T`$. Any column can see at most one test point and its triangle must be the corresponding $T$. This map is even integral on integer-valued functions when $Q$ is integral. The lower bound only tested **degree $N$**, single-cycle guarded columns. Consequently this strategy must pay at least $`\|Q\|_1/(2\binom N3)`$, irrespective of the chosen $Q$.

## Allowing many sources and arbitrary random choices

For each realization and each output coordinate $j$, write $`\lambda_j(x)=L(\delta_x)_j`$. Call a coordinate small for threshold $`3\le t\le N`$ if $`\lambda_j`$ vanishes outside $`P_t`$, where $`P_t`$ allows a leading strongly connected component of size at most $t$. In particular it is small if **all input triangles whose refinements can contribute to that coordinate** together use at most $t$ distinct labels. Indeed any point mass refines every triangle present there. If it contributes, all vertices of a nonsingleton leading component therefore belong to those labels. The sets may differ between coordinates and between random draws.

Use the [integer extension over lower tournaments](../ge-primal-intervals/coherent.md) at `dcdc4ca1fafe2fe039e70e810c5df4e4d4a64441`, equations (1)–(5). Its triangle list $`G_t`$ equals $F$ on $`P_t`$. It uses degree $N$ single-cycle terms and mass at most $`3^t\binom Nt`$. Briefly, for a subset $S$ of at most $t$ labels take the two-copy deficit expansion in a fixed order and require the latest vertex of each triangle to beat every label outside $S$. Its value on a tournament with leading set $H$ depends only on $`S\cap H`$, by the deletion identity (3) in that proof. In the subset inversion for the full set all differences involving a label outside $H$ vanish. Truncating the inversion at $t$ retains all necessary differences when $`|H|\le t`$. A difference on a subset of size $r$ uses sublists of cost at most $`2^{|S|}`$ each. Combining their signed multiplicities by (5) there gives the stated bound.

Let $`A_*`$ be the maximum of $`\mathbb E\|L(W)\|_1`$ on just the terms of $`G_t`$. No independence of coordinates, choices or costs is needed. For each draw, the small part of $`L(F)`$ is the corresponding part of $`L(G_t)`$. Applying the triangle inequality before expectation gives

```math
\mathbb E\sum_{j\ {\rm small}} |L(F)_j|
\le A_*\,3^t\binom Nt . \qquad (20)
```

[Local.lean](Local.lean) verifies the coefficient inequality given agreement on the support of each selected coordinate.

By the [reviewed real lower bound](../ge-check-seven/review.md) at `15c281545b822697ed307b41e2dfbbfcd765b87c`, appending $N$ stars to each output proves that its mass before appending is at least $`2^{(1/4-o(1))(\log_2 N)^2}-N`$. Thus if $`A_*=2^{o((\log N)^2)}`$ and $`t\le(1/4-\epsilon)\log_2 N`$ for fixed $`0\lt\epsilon\lt1/4`$, the expected mass on small coordinates is a vanishing fraction of the mandatory output mass. In particular a map made entirely of these coordinates fails the cost test. This applies even if each coordinate reads a different family of tournaments with arbitrarily many triangles lower down. It does not forbid using larger leading components, nonlinear selection, or dependence on the input presentation. Equality of coefficient vectors on the full triangle span, including point masses, is a hypothesis even though the price is tested on much simpler columns.

## Exact controls

[Replay](locality.py) checks all tournaments from three through six labels. It checks the unique-triangle guard, the leading-component implication, and agreement of each truncated list for all smaller cutoffs from three. With $Q$ the direct balanced triangle expansion before adding stars, it checks the attaining maps in (18) for $`P_3`$ and (19) on the bare triangles, the guards, $Q$ and the truncated lists. Refinement can only delete test points in these constructions.

| Labels | Mass of $Q$ | Cost in (18) for $`P_3`$ | Cost in (19) |
|---|---|---|---|
| 3 | 2 | 1 | 1 |
| 4 | 8 | 1 | 1 |
| 5 | 22 | $`11/10`$ | 2 |
| 6 | 56 | $`7/5`$ | 7 |

At six labels the cutoff-three, four and five lists disagree with $F$ on 22,432, 14,072 and 5,120 tournaments respectively, all outside their promises. Thus their use in (20) relies on the support hypothesis. The numbers do not optimize $Q$.
