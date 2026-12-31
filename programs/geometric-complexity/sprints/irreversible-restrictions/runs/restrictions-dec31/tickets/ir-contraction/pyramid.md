# A negative body that cannot be partly removed

**Author obstruction for [faces](../../../../../../OBLIGATIONS.md).** A pyramid can be the **entire** negative term of a cheap pair whenever a cheap pair exists. Any removal of a common Minkowski summand then leaves a homothetic copy or a point. In the first case both terms can be made expensive even with arbitrary additional summands. The point case requires an ordinary lift of the target. Below is the local construction, with all costs. The next step is to realize these pairs as actual children of one larger pair.

## A polygon whose cost survives arbitrary additions

Write $`\mathrm{xc}(X)`$ for the least number of inequalities in a real polyhedral lift projecting affinely onto $X$. Equations are free. For any integer $`H\ge 4`$ there is a polygon $`T\subset[-1,1]^2`$ containing zero with

```math
 H\le \mathrm{xc}(T)\le H+1,\qquad
 \mathrm{xc}(T+L)\ge H\quad\text{for every nonempty planar polytope }L.       \qquad (1)
```

Indeed for a planar zonotope $Z$ put $`d(Z)=\min_L\mathrm{xc}(Z+L)`$. An integer minimum is attained. Start with a point and add segments in pairwise nonparallel directions, one at a time. The minimum is nondecreasing and increases by at most two per step, by carrying along the previous minimizing addition and paying for an interval. It is unbounded. Every segment direction gives a parallel edge on each of two supporting lines in every sum once the zonotope has dimension two. The exposed face of a sum is the sum of the exposed faces, since support deficits are nonnegative and add. An $s$-row lift has at most $`2^s`$ distinct nonempty exposed faces, so can project onto at most that many vertices.

For this last count pull back each entire vertex face, with no boundedness assumption on fibers. Its tight rows determine it. Within it, average one strict witness per remaining row, or use any point if none remain. If a feasible point satisfying the recorded equalities had smaller objective, moving this average slightly away from that point would improve the optimum. Take the first zonotope at which $`d(Z)\ge H`$ and let $T$ be a minimizing sum, translated and rescaled. This proves (1). The same lower bound holds for every positive multiple of $T$ plus an arbitrary polytope. There is no bit or construction time bound.

## The starting data

Let $`C_m`$ display every binary word by its singles and all distinct pair products and take their convex hull in $`D_m=m(m+1)/2`$ dimensions. Start with any pair $`Q,\ R=C_m+Q`$ having lifts of costs $a,b$. Fix a nonempty exposed face $F$ of $`C_m`$, possibly the whole body. Suppose a linear map $P$ sends $F$ onto $`C_n`$ for $`n\ge3`$, **sending every vertex to a displayed word**. Repetitions are allowed. This includes ordinary fixes and the product and register completions of the [brief](../../../../SPRINT.md). All three display every retained pair. For an affine copy of $`C_n`$, every surjection onto $`C_n`$ is one-to-one there and has this vertex property.

Let $`W=\mathrm{span}(F-F)`$, choose $`c_0\in F`$ with $`P c_0=0`$ and put $`D=F-c_0\subset W`$. Write $u$ for the linear functional on $W$ reading the sum of the singles after $P$. It takes the values $`0,\ldots,n`$ on vertices. Put $`E=\ker(u|_W)`$, $`g=2\dim E`$. We will construct $`N\subset W`$ and an injection $`J:\mathbb R^2\to E`$ with

```math
 N=\mathrm{conv}\big((A^-+JT)\cup B^-\big),\qquad
 F+N=\mathrm{conv}\big((A^++JT)\cup B^+\big).                     \qquad (2)
```

The four polytopes independent of the polygon variable have the following total row bounds. The displayed $T$ is charged separately on each side.

| Term | Cost at most |
| --- | --- |
| $`A^-`$ | $`(n+2)a+g`$ |
| $`B^-`$ | $a$ |
| $`A^+`$ | $`(n+1)(b+na)+g+a+(n+1)`$ |
| $`B^+`$ | $b$ |

To use a convex hull of $r$ lifted pieces, assign nonnegative masses summing to one and homogenize the right sides, equations and affine outputs using these masses. Add the outputs. This costs at most the sum of the row counts plus $r$. At mass zero every feasible recession direction projects to zero because the original output is bounded. The zero vector is feasible there. Thus this gives exactly the hull including every tie, even for unbounded fibers. This is the usual [Balas formulation](https://arxiv.org/pdf/1711.00891#page=2). Minkowski addition uses a product lift with the sum of the outputs.

## Building the base from the Hamming layers

For each $`0\le j\le n`$ take $`L_j=\mathrm{conv}\{x\in\mathrm{vert}(D):u(x)=j\}`$. The negative squared distance of the Hamming weight from $j$ exposes this layer. Explicitly the nonconstant part of the score is

```math
 (2j-1)\sum_i (Px)_i-2\sum_{i\lt h}(Px)_{ih}.
```

The formula works precisely because every projected vertex displays a word. Pull back the price, first exposing $F$ and then its layer, and impose both optimal-value equations on both starting lifts. The faces on the positive side translate to $`L_j+Q_j`$ with the corresponding negative face $`Q_j`$. This follows by the sum identity at each exposure. Equations restrict to full preimages, so the costs are at most $b,a$.

Choose $`e\in W`$ with $`u(e)=1`$. Extend $`x\mapsto x-u(x)e`$ from $W$ to a linear map into $E$ on the full ambient space. Write $`K_j`$ for its image of $`Q_j`$. We have lifts of $`K_j`$ for $a$ and $`L_j+K_j`$ for $b$ by the same map and a translation by $`je`$. Separately, all of $`L_n`$ projects onto the all-ones word, so $`L_n-L_n\subset W\cap\ker P`$. Project $`Q_n`$ onto this latter subspace by a linear retraction to get $Z$. Projecting the corresponding positive term and restoring a translation gives $`L_n+Z`$ for $b$, and $Z$ costs at most $a$.

Use the base
```math
 K=\sum_{j=0}^n K_j+U,
```
where $U$ is a sufficiently large box in a basis of $E$, costing $g$ rows. Make $K$ contain a ball of arbitrarily prescribed radius in $E$. Then $`D+K`$ costs at most $`(n+1)(b+na)+(n+1)+g`$ rows. Take the hull over $j$ of the terms $`(L_j+K_j)+\sum_{i\ne j}K_i`$, then add the box **once**.

Choose the ball large enough that whenever $e$ is a maximizer against $K$, every maximizer on $D$ belongs to $`L_n`$, except at the zero price on $W$. To see this, write a price on $W$ as $`t u+v`$, $`v(e)=0`$. Winning against a ball of radius $r$ requires $`t\ge r\|v|_E\|`$ in the dual norm. For nonzero prices this gives $`t\gt0`$. Each vertex outside the top layer loses at least one in height. Taking $r$ larger than the diameter of the projected vertices $`x-u(x)e`$ makes the height deficit decisive. At the zero price the top layer still supplies a maximizer.

## Coupling the apex to the whole negative body

The image $`P(E)`$ is the hyperplane of zero total singles in the child space, since $`P(W)`$ is the full child space. Choose a price on this hyperplane exposing one vertex of $`PK`$. Its kernel contains a two-plane. Choose $J$ so that $`PJ`$ maps the plane of $T$ isomorphically onto that two-plane. The base $`PK+PJT`$ then has a face equal to a translate of $`PJT`$.

Set

```math
 N=\mathrm{conv}\big((K+JT)\cup\{e\}\big)+Z .
```

In (2) use $`A^-=K+Z`$, $`B^-=e+Z`$, $`A^+=F+K+Z`$ and $`B^+=c_0+L_n+e+Z`$. Indeed $`0\in T`$, so the ball argument applies whenever the apex wins against $`K+JT`$. At every such price the top layer supplies the full support value of $F$. Otherwise the base branch supplies the full sum. Equality of supports in every direction proves (2), and the costs follow from the layer constructions. In particular no ordinary formulation of $F$ or its top layer was assumed.

The child negative body $`Y=PN`$ is now a full-dimensional pyramid with base $`PK+PJT`$ and apex $`Pe`$. Its positive partner is $`C_n+Y`$. Projection annihilates the possibly nontrivial apex fiber $Z$. The base is exposed by the negative sum of the child singles. The polygon within the base is therefore a face of $Y$ by two successive exposures. Equivalently use the first price plus a sufficiently small positive multiple of the second, since there are finitely many vertices.

## What every endpoint costs

Suppose a replacement negative body $`Y'`$ has support linear on each full-dimensional normal cone of $Y$. This includes **every** summand left after subtracting a common polytope from both terms. For a summand the two convex supports add to a linear function on each cone, forcing both to be linear there.

For each vertex $v$ of $Y$ let $`v'`$ denote the new slope on its cone, a vertex of $`Y'`$, allowing coincidences. Across each edge $`[v,w]`$ the adjacent cones meet along a wall spanning $`(v-w)^\perp`$. Thus $`v'-w'=\lambda_{vw}(v-w)`$ with nonnegative coefficient by the winning side. Around every triangle the three coefficients agree by summing the differences. Each base edge and the two segments joining its endpoints to the apex make such a triangle. The base graph is connected, for instance by ascending a generic price to its unique maximizing vertex. It follows that all coefficients are equal. Since the cones cover all directions,

```math
 Y'=z+\lambda Y,\qquad \lambda\ge0.                                    \qquad (3)
```

This is the usual pyramid indecomposability argument, also valid for coarsenings of the normal fan. See [Wang and Yost, v4, Theorem 1.1(1)](https://arxiv.org/pdf/2102.10868v4#page=2). In an actual subtraction $`\lambda\le1`$ by applying the argument to the removed part.

If $`\lambda\gt0`$, then **for every additional polytope** $L$,

```math
 \mathrm{xc}(Y'+L)\ge H,\qquad \mathrm{xc}(C_n+Y'+L)\ge H.                 \qquad (4)
```

Indeed the same price exposing the polygon face on $Y$ exposes its translated scaled copy plus some face of the other summands. Project onto the polygon coordinates by any left inverse of $`PJ`$. Apply (1). Taking an exposed face by one equation and composing the output with a linear map is free in any lift. This works even for tiny positive scales and allows replacement of every inequality on **both** sides.

If $`\lambda=0`$ and the endpoint is the contracted pair itself, its cost is $`\mathrm{xc}(C_n)`$, at least $`(3/2)^n`$ by [Kaibel and Weltge, Theorem 1](https://arxiv.org/pdf/1307.3543v6#page=3), input [C1](../../../../../../LITERATURE.md#virtual-formulations). This lower bound for a point residual does not apply after supplying an arbitrary new common term in the same step. That operation can install a completely unrelated pair. In particular a small virtual formulation could be used again.

**Scope and prior work.** At `ab6cd2766ddd1128a836b1289ed1ae8088ce63b2` the [earlier pyramid](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/vary-selector/windows.md) is an added polytope removable in full. The [earlier polygon](../ir-lift/polygon.md) protects specified bodies on all short projections. The [minimum support argument](../../../../../simultaneous-failure/runs/failure-dec31/tickets/sf-normalize/normalization.md) excludes common removal at a selected minimum under its cost hypothesis. Here the target is split into exposed layers to make the entire projected negative term a pyramid while paying for its **positive** partner. Equations (3)–(4) apply to the modified bodies even away from a minimum. Their extra cost relative to the actual minimum must still be charged.
