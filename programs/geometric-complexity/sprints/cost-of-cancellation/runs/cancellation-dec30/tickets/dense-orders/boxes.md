# The same price box, with or without the aggregate

Use the $`d=p^2`$ array prices and the switch of [the dense projection](result.md). Take a finite deterministic acyclic graph with arbitrary real affine gates, constants, skips and reuse. It can call fixed nonempty polytope supports at affine functions of prices and earlier outputs. The graph returns one scalar. Count $G$ physical binary maxima and $`b_j`$ inequalities for a real lift of the polytope at physical call $j$. A value reused at many destinations costs once. Evaluations at different arguments count separately even if the formulation is the same. There is no charge for a single **final subtracted** finite convex function of the input, which is unavailable to earlier gates.

Put $\varphi=(1+\sqrt5)/2$ and define

```math
N=G+\sum_j b_j,\qquad
W=G+(\log_2\varphi)\sum_j b_j .
```

Suppose this output after the final subtraction approximates the new support on the slice $`(a-z,1,\lambda_*)`$ for $(M,A,U)$. Equivalently use the full old price giving $A+(a-z)\cdot M$ and append the fixed $`\lambda_*`$. The same test applies to the folded observation with coefficient one. The old response on the slice with price zero on $U$ is affine. In the following continuous test it suffices to have absolute error $\epsilon\lt1/(8(d+1))$ on the closed maximum-norm boxes of radius $1/4$ about each rank array $z=\rho$. Then

```math
B_p\le 2^W\binom Nd,\qquad
W\ge d\log_2 p-O(d\log\log(4p)).
\qquad (1)
```

In particular this gives the physical binary maximum bound alone, or a positive lift bound of $`(1/\log_2\varphi-o(1))d\log_2 p`$ alone. The latter uses one call to $R$ and subtracts $`h_Q`$ for free. In (1) one may use the old masked or compressed hull as a primitive for $d+O(m)$ inequalities per evaluation. With $G=O(d)$ and just these primitives, at least order $\log p$ evaluations are necessary. This remains a charge per evaluated input, distinct from storage of one fixed description. Scaling all tested prices, including the old linear form price and aggregate price, by $16(d+1)$ permits unit error by dividing the returned value by that scale.

## Counting one polytope call

A support call with $b$ inequalities has a cover by at most $`\varphi^b`$ closed polyhedral regions, each specified by at most $b$ homogeneous linear comparisons on its input and carrying an affine formula for the correct value. These comparisons describe the regions for counting. Computing a region index is not assumed. We need a bound with **no multiplicative constant per call** when many small calls are allowed.

Start from the lift, restrict to its affine hull, discard constant constraints, and quotient out the common kernel of the remaining rows. Projection to a bounded polytope kills that kernel. In coordinates the lift is full dimensional, pointed, and has row matrix $C$ of rank $r\le b$. If $r=0$ one region works. Otherwise translate a strict interior point to zero, with positive right sides $s$. Move the right sides slightly outward and generically to $s'$. Every vertex has exactly $r$ independent active rows since concurrency of any $r+1$ equalities is avoided. Each nonsingular row basis infeasible at $s$ remains infeasible at $s'$ by finiteness and one strict violation. The recession cone is unchanged.

Every tested objective, with linear part $l$ in lift coordinates, remains bounded above on the new lift by the recession criterion. A maximizing vertex exists because a nonempty pointed optimal face has a vertex. At a new vertex with basis $I$ use the region

```math
C_I^{-\mathsf T} l\ge0 .
```

This is precisely its normal cone in objective coordinates. Necessity follows by moving a short distance decreasing any single active row while holding the others fixed. On this region the point $`C_I^{-1}s_I`$ at the **original** right sides is feasible and optimal by the nonnegative combination of active rows. Push that point to the original output space to evaluate the support. This proof does not perturb the returned value or need bounded fibers.

To count new vertices, take the convex hull of the rows $`C_i/s'_i`$ **without adjoining the origin**. Each vertex of the perturbed lift specifies the supporting equality at level one on this hull. Its $r$ independent tight rows are affinely independent. If the row hull has dimension $r-1$ the equality contains it all and determines at most one vertex. Smaller dimension is impossible by rank. Otherwise each vertex specifies a distinct facet, since its equality on $r$ independent rows determines the vertex. In dimension one there are at most two such facets and in this full-dimensional case $b\ge2$.

For $r\ge2$ use [McMullen's upper bound theorem](https://doi.org/10.1112/S0025579300002850), in the dual form of [Burton, Theorem 2.3](https://arxiv.org/pdf/1004.2605#page=9). For a full-dimensional row hull with at most $b$ vertices the bounds at $r=2k$ and $r=2k+1$ respectively are

```math
\binom{b-k}{k}+\binom{b-k-1}{k-1},
\qquad
2\binom{b-k-1}{k}.
```

Pascal induction gives $`\binom uv\le\varphi^{u+v-1}`$ for $u\ge1$ and $0\le v\le u$. At the two endpoints this is immediate. Interior terms have exponent drops one and two. Here $b\ge r+1$, so each top index is positive. The two bounds are at most $`\varphi^b`$ times $`\varphi^{-1}+\varphi^{-3}`$ and $`2\varphi^{-2}`$ respectively, both less than one. This proves the cover. Without McMullen, simply count at most $`2^b`$ bases. All bounds then hold with $W$ replaced by $N$.

For the whole graph choose one such region per call and one weak winner per binary maximum. Topological substitution gives at most $`2^W`$ closed regions of at most $N$ inequalities each, with affine graph output. Their union covers the input space. Overlaps on ties do not require a consistent external choice of witnesses.

## The continuous test

At $\rho$ let $v$ be the average of the empty array and the $d$ nonempty winning prefix arrays. Add $v\cdot(z-\rho)$ to the output after subtraction. For a displacement $u=z-\rho$ with $`\|u\|_\infty=1/4`$, the numbers $-M\cdot u$ over these winners have range at least $1/4$ by taking the two consecutive prefixes differing at a largest coordinate. Their maximum exceeds their average by at least $1/(4(d+1))$. Consequently the tilted value on the boundary strictly exceeds its central value even after the two errors.

Pick any covering region containing the center and intersect it with the box. On that intersection the tilted output is concave since the graph is affine there and the final correction convex. Some vertex has value at most the center value by convex decomposition of the center. This vertex is interior to the box, so it is fixed by $d$ independent tight **region** rows. Otherwise it could be moved in both signs of a common kernel direction. This works in lower-dimensional regions and avoids any generic slope hypothesis. Different boxes are disjoint, proving (1). For the asymptotic statement one can assume $`W\le d\log_2 p`$, whence $N=O(d\log p)$ and the binomial costs only $O(d\log\log(4p))$ bits.

## Integer-only prices, with a separate input

This part uses the [historical section lemma](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/slices.md) at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`, an author candidate. It is unnecessary for (1). Use integers

```math
J=4096d^4 p^2,\qquad T=32dpJ,\qquad R=(p+1)T.
```

For each integral $z$ in $`[0,R]^d`$ test $`(Ta-z,T,T\lambda_*)`$, or the corresponding full or folded prices. Every coefficient uses $O(\log m)$ bits. The new value is $T E(z/T)$ by homogeneity and the old value is zero up to a known affine offset. At absolute error one the conclusion is

```math
B_p\le 2^W\max_{0\le s\le d}\binom Ns .
\qquad (2)
```

This gives the same leading bound as (1). Here are the adaptations of the [grid argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) to unequal diagonal lengths and consecutive ranks.

For each $\rho$ use the cube $`T\rho+[J,2J]^d`$ inside the box. At a lattice point $x$ in this cube the excess $e(x)=TE(x/T)$ is zero and every nonempty competitor loses at least $J$. If $y$ is any point of the same parity in the same closed graph region within the grid, then

```math
2e((x+y)/2)\le\max(0,e(y)-J).
```

This follows competitor by competitor. The region's output after subtraction is concave, so the endpoint sum minus twice the midpoint value for $e$ is at most four. Thus $e(y)\le4$.

Apply the section lemma once to each region clipped to $`[0,R]^d`$ with $\alpha=J/R$. Its hypothesis holds since $`64d^3/\alpha=2048d^4p(p+1)\le J`$. The lattice points are covered by intersections with affine flats $F$ of dimensions $`s_F`$, with $`\sum_F(J+1)^{s_F}\le(J+1)^d`$. In a section containing $x$, every real point of that section is within maximum distance $J$ of a lattice point of the section congruent to $x$ modulo two.

At any such real point each nonempty ordered prefix slack, the sum of its prices minus $Tt(t+1)/2$ for length $t$, is therefore at least $-4-pJ\ge-2pJ$. At $x$ every slack is at most $2pJ$. Take a vertex minimizing their sum on the section. Adding $2pJ$ to each of the $d$ slacks makes them nonnegative with sum at most $4dpJ$. Each original slack has absolute value at most $4dpJ$. Consecutive differences, starting with slack zero, put every coordinate within $8dpJ=T/4$ of the prescribed rank times $T$. This identifies the whole order array and puts the vertex strictly inside the large box.

Each such vertex is determined in $F$ by $`s_F`$ independent tight region rows. A flat meets one small cube in at most $`(J+1)^{s_F}`$ grid points by projecting to independent coordinates. Thus one region covers at most $`(J+1)^d\max_{s\le d}\binom Ns`$ incidences of rank arrays and grid points in their small cubes. Divide by $`(J+1)^d`$ points per cube and sum over the graph regions. This proves (2) under the stated input. No accuracy between grid points or bound on slopes has been used.

The integer tests do not assert that reducing the **scaled** aggregate coefficient by one is enough to cause the full change. The unscaled one-unit comparison in [the construction](result.md) is a different test.
