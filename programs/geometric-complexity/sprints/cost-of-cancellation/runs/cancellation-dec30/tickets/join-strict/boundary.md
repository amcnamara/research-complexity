# When few comparisons are strict on the whole tie surface

**A second argument, independent of the cycle test.** Use the graph model and the directional and codimension inequalities (2)–(3) in [the first note](rays.md). Let $Y$ be a nonempty polytope of dimension $d$, in its affine hull. Write

```math
K=\{(v,t):t+h_Y(v)\le0\},\quad
\Sigma=\partial K,\quad \phi(v,t)=\max(0,t+h_Y(v)),\quad D=d+1.
```

**Boundary theorem.** If a homogeneous signed graph $A$ computes $`\phi+h_Q`$ for any polytope $Q$ on these prices, and $`s_A(w)\le d`$ at every $`w\in\Sigma`$, then $G(Y)=d$. The conclusion is about the ordinary support of $Y$ even though the hypothesis allows an addition.

In particular, put $`\eta(Y)=1`$ if $`G(Y)\gt d`$ and zero otherwise. For arbitrary nonempty polytopes $P,B$ and each $`C\in\{S,G,S^+,G^+\}`$,

```math
 C(J(P,Y\times B))\ge d+\eta(Y)+C(J(P,B)).                         \qquad (5)
```

To see this, restrict to the prices $(v,t)$ of the factor and the offset. The target becomes $`\phi`$ with at most a projected addition. If $`\eta(Y)=1`$, take the boundary witness with at least $d+1$ strict tests, which exists by the theorem. This can be done with a **unique** maximizing vertex of $Y$ by density on $`\Sigma`$ and openness of the strict signs already obtained. The exposed face of the original join is a copy of $J(P,B)$, since the modes still tie. Use (2) with all price directions. When $`\eta(Y)=0`$ simply expose a vertex of $Y$ at a mode tie and use (3).

For any list of independent factors $`Y_i`$ of ordinary costs $`G(Y_i)\le\dim Y_i+1`$ this gives

```math
\begin{aligned}
 C\big(J(P,\textstyle\prod_i Y_i)\big)
 &\ge C(P)+1+\sum_i G(Y_i).
\end{aligned}                                                       \qquad (6)
```

The final one comes from the pyramid over $P$. Separate evaluation gives equality for $C=S,G$. In fact $`S^+(Y_i)=G(Y_i)`$ here. The last section proves this by restricting a minimal graph in pivot coordinates. For two products of such factors, apply (5) on both sides. All four join costs equal one plus the sum of the ordinary physical costs. For a general $P$ the positive lower bound in (6) need not come with an upper construction from an optimizer for $`P+Q_P`$.

## Pivot coordinates on the boundary

The pyramid with support $`\phi`$ has full dimension $D$. The normalized comparison form in [the first note](rays.md) therefore has $D$ raw rows that increase the span in order. Mark their tests as pivots. Use their raw readings $`x_i`$ as linear coordinates in pivot order. Write $`z_i`$ for the actual signed differences at these pivots. Between consecutive pivots all raw readings involve only earlier $`x_i`$. Thus

```math
 z_i=x_i+g_i(x_1,\ldots,x_{i-1}).
```

The coordinate map $`x\mapsto z`$ is a positively homogeneous piecewise-linear homeomorphism, with inverse obtained by successive subtraction. There are finitely many linear pieces. This is the pivot change of [the earlier surplus argument](../full-reading/surplus.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c`.

The image of $`\Sigma`$ is contained in the coordinate hyperplanes, since $D$ strict pivots exceed the allowance there. A dense subset of $`\Sigma`$ has **exactly one** zero pivot. Indeed $`\Sigma`$ is a union of $d$-dimensional facets of the cone, and the preimage of any intersection of two distinct coordinate hyperplanes has dimension at most $D-2$ by the piecewise-linear inverse. Thus on that dense subset all nonpivot tests are tied. By continuity they vanish throughout $`\Sigma`$.

## A triangular map cannot select an arbitrary set of orthants

Let $K'$ be the image of $K$ in $z$ coordinates. Every open orthant avoids the boundary, so by connectedness belongs wholly to the interior or wholly to the exterior. Since $K$ is full dimensional and closed convex, $K'$ is the union of the closed orthants of the interior choices. We claim those choices are a **product** of allowed signs for each index.

In the linear coordinates $x$, project $K$ to each prefix of length $i$. Its image by the prefix triangular homeomorphism is precisely the union of the projected closed orthants. The projected cone is closed by this description, and is closed under addition. If the sign $`\sigma\in\{-1,1\}`$ occurs at coordinate $i$, that union contains the ray $`\sigma e_i`$ in the prefix. Its inverse there is the same ray by triangularity and homogeneity. Add any nonnegative multiple of this ray to any point of the projected cone. The first $i-1$ pivot values are unchanged and $`z_i`$ moves by the signed amount. Consequently **every** feasible open prefix of length $i-1$ can be extended by **each** occurring sign. Induct on $i$ to obtain the claim.

Let $I$ be the indices where both signs occur, and $H$ the remaining indices. Orient the latter so the sole sign is negative. Reversing a pivot's slots only changes the sign of its raw coordinate and adds linear corrections from earlier rows, by $`x_+=x+(-x)_+`$. Recompute the raw readings after this change. Each raw row changes by at most a sign and a linear combination of earlier rows, so the pivot indices do not change. The signed comparison coordinates undergo precisely the chosen sign flips, and in the new basis each pivot again has coefficient one on its own raw coordinate. Then

```math
 K'=\{z:z_j\le0\ (j\in H)\}.
```

The last pivot belongs to $H$. Otherwise the original cone contains both last coordinate rays. In fact $K$ is pointed, since membership of $(v,t)$ and $(-v,-t)$ forces zero width of $Y$ in direction $v$, hence $v=t=0$.

## Remove the comparisons invisible on the boundary

Every nonpivot test, expressed in pivot coordinates, is a sum of one-variable homogeneous two-slope terms of **earlier** $`z_i`$ and a linear combination of earlier nonpivot positive parts. This follows by eliminating $`x_i`$ in favor of the pivot value minus earlier hinge terms. On $`\partial K'`$ every nonpivot vanishes, so the sum of the one-variable terms vanishes there. Test it on coordinate rays.

* Both rays for a free coordinate $`i\in I`$ lie on the boundary. Its two slopes vanish.
* For $`|H|\ge2`$, every negative fixed ray also lies on the boundary. The remaining nonpivot dependence uses only $`(z_j)_+`$ for fixed indices $`j\in H`$, by induction.
* For $`|H|=1`$, the only fixed index is last. Nonpivots before it vanish globally. Later ones can depend only on the last pivot, with possibly different slopes on its two sides.

In particular, whenever every pivot is strict and exactly one fixed pivot is positive, the full graph is locally linear. In that open sign region each nonpivot is a constant multiple of the sole positive fixed value, possibly zero. Substitution in the original order gives linearity, including at identically zero tests.

Inside $K$ one can omit every nonpivot contribution to **pivot** computations and every positive part of a fixed pivot. In the single-fixed case even a later nonpivot cannot affect an earlier pivot. In the multiple-fixed case all nonpivots vanish on $K$. Define $`\lambda_i`$ on the entire price space by this omission, retaining the independent raw readings and signed coefficients,

```math
 \lambda_i=x_i+\sum_{a\lt i,\ a\in I} b_{ia}(\lambda_a)_+.
```

This is another triangular homeomorphism. It agrees with the pivot map on $K$, so by bijectivity

```math
 K=\{(v,t):\lambda_j(v,t)\le0\ (j\in H)\}.                         \qquad (7)
```

## The price of changing the offset

A free sign pattern $`\sigma`$ gives each fixed $`\lambda_j`$ a linear form $`L_j^\sigma`$ by substitution. All patterns occur at a point of $`\Sigma`$ with $`\lambda_j=0`$ and all other fixed values strictly negative, by the triangular inverse. The row $`L_j^\sigma`$ has coefficient one on $`x_j`$ and uses no later raw coordinate. Locally $K$ is its nonpositive halfspace. Thus it supports a facet and

```math
 L_j^\sigma(v,t)=c_j^\sigma(t+y_j^\sigma\cdot v),\qquad
 c_j^\sigma\gt0,\quad y_j^\sigma\text{ a vertex of }Y.
```

Indeed $K$ is the intersection of the halfspaces for all vertices, and its relatively open facet patch must lie on one of their hyperplanes. The orientation is fixed by the interior.

We claim $`c_j^\sigma`$ is independent of the pattern. Compare two patterns differing at one free pivot $i$. If their forms agree there is nothing to prove. Otherwise $`i\lt j`$ and the two forms differ by a multiple of the common linear preactivation of $i$ after earlier substitutions. They cannot be proportional because both have coefficient one on $`x_j`$. In particular they correspond to **distinct vertices**.

Use the inverse map in (7) to take the price $w$ with $`\lambda_i=\lambda_j=0`$, all remaining free signs as prescribed and all other fixed values strictly negative. It belongs to both closed facet patches. Both vertices maximize at its $v$. For every positive increase of $t$ alone these same two vertices still tie, now strictly beating the zero mode. Therefore $`\phi+h_Q`$ cannot be locally linear at any of the increased prices. For instance the two distinct maximizing vectors remain distinct after adding any one common maximizer of $Q$.

If the two coefficients $`c_j^\sigma`$ differed, the common preactivation of $i$ would have nonzero $t$ slope. At a small positive increase of $t$ the **actual** pivot $i$ would then be strict. Up to this pivot all fixed predecessors remain negative and all earlier free signs persist, so its preactivation is the same linear form as in the omitted graph. All pivots except $i,j$ remain strict by continuity. Pivot $j$ must become positive since the new point is outside $K$ and every other fixed pivot remains negative. This is precisely the locally linear region established above, a contradiction. Flipping one sign at a time proves the claim. This is where a test using only the shape of $K$ could miss the different normalizations of its facets.

Denote the common coefficient for index $j$ by $`c_j`$. Along any vertical line $`\lambda_j`$ is continuous and piecewise linear with all piece slopes equal to $`c_j`$, including on sign boundaries by using closed pieces. It follows from (7) that

```math
 h_Y(v)=\max_{j\in H}\lambda_j(v,0)/c_j .
```

This representation uses $`|I|`$ free pivot hinges and $`|H|-1`$ final maxima, in total $D-1=d$. The raw dimension bound proves equality. This completes the boundary theorem. It is a structural implication about a given graph. There is no claim of a uniform procedure to find that graph.

## The dimension case under common addition

Suppose $`S^+(Y)=d`$. After homogenization in dimension $d$, the $d$ pivots are simultaneously strict on a dense open set. Thus every other comparison vanishes identically. In pivot raw coordinates all $`2^d`$ strict sign patterns occur, and on each resulting open cone $`h_Y+h_R`$ is linear. Both summands are linear there by convexity. In particular $`h_Y`$ is linear on every closed cone by continuity. In pivot coordinates the inverse map is linear on each closed orthant. The pullback of $`h_Y`$ is therefore linear on each such orthant. Its values are obtained by summing the contributions on its signed coordinate rays. Each one-variable term is linear plus a multiple of the positive part, already available for that pivot. This realizes $`h_Y`$ with $d$ maxima. The dimension-zero case is immediate. Thus $`S^+(Y)=d`$ implies $G(Y)=d$, as used in (6).

The boundary proof charges at most one extra test for an indivisible factor. It gives no equality assertion when both modes carry unresolved surpluses of two or more. In particular, it cannot turn a count of restrictions into their sum without the independent factor coordinates or an additional argument.
