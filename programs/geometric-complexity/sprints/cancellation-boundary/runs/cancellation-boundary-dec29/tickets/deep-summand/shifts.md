# Two exposing normals of the same cut face

Consider [FACE's shifted partitions](../face-transfer/directions.md) at be060ebd61fe5310eb9156d82b0eb2715928a859. One polynomial lift below survives the internal penalties **including the integer perturbations used there**, for every shift at once. This works even through repeated contractions and deletions retaining at least three labels. For each partition there is a second, small integral normal exposing exactly the same face of cuts and exposing a **point** on that very lift. Each behavior holds on a relatively open set of exposing normals. Thus selecting a generic normal to avoid finitely many prescribed ties does not by itself select the behavior. A separate dimension test below removes arbitrary sums of sufficiently low-dimensional additions, irrespective of their edge counts.

## A triple with a large shadow

Write $`U_N`$ for the hull of the zero-one cut distances on $N\ge3$ labels. Put $`M=2^p`$ and define $T$ as the convex hull of zero and all permutations of

```math
(1,x,1-x^2),\qquad x=i/(2M),\qquad i=0,\ldots,M.
```

Every triple is nonnegative, has coordinates at most one, satisfies the three triangle inequalities, and has perimeter at most $9/4$. For the generators this follows from $`0\le x\le1/2`$ and $`2+x-x^2\le9/4`$. The triples $`(0,a,a)`$ for $0\le a\le1$ and their permutations are present by convexity and the index zero.

For integral $0\le j\le M$ test the three prices $`(4Mj,4M^2,4M^2)`$. The smallest coordinate $x$ goes to the smallest price, allowing all ties. Maximizing over indices gives

```math
8M^2+\max_{0\le i\le M}(2ji-i^2)=8M^2+j^2 .
```

In this formula $i$ ranges over integers. The optimum is unique in the index at those samples. The permutation is free on equal prices or equal entries. All maximizing points are the convex hull of the winning generators, including zero when it ties. The same three prices apply to actual cut coordinates. Cuts with the first edge uncut and both others cut win until the three prices coincide, when all three two-edge patterns tie. The changing distances are in the retained score space.

Let $`K_N`$ require membership in $T$ on every coordinate triple of distinct labels, with one shared variable per unordered edge. Use six independent copies of the normalized polygon lift in [depth.md](depth.md) per triple, scaled by nonnegative masses summing to at most one. The missing mass goes to zero. The three local entries before permutation are mass, half the scaled first output and mass minus one quarter of the scaled second output. The two scaled starting inequalities already imply nonnegative mass. This gives at most

```math
\binom N3\big(6(2p+2)+1\big)
```

inequalities, $`O(N^3p)`$ variables, equations and nonzeros, constant-bit coefficients and $`O(N^3p\log(2Np))`$ sparse bits. Nested loops over triples, permutations and fold levels print the lift in polynomial bit time. No circuit upper bound on the intersection is used.

Every deletion down to $t\ge3$ labels projects onto $`K_t`$. Every partition into $t$ classes has a zero-internal face projecting onto exactly $`K_t`$ by keeping one representative per class. Indeed zero internal distance forces equality of the corresponding rows by the triangles. Conversely any smaller array extends by duplicating rows and columns. Repeated labels give just the permitted degenerate triples. This proves the deletion assertion as well. In particular the projection onto any three labels is exactly $T$. The same operations on $`U_N`$ give $`U_t`$. These claims are simultaneous for **all** partitions, with no prime hypothesis.

For a prescribed retained triple one can spend just $`O(N^3+p)`$ inequalities. Impose the box, triangles and perimeter cap on every triple and the polygon condition only on the prescribed three labels. Keep them in separate classes as the chosen representatives throughout. The same duplication proof works. Taking $`p\ge N^3`$ then forces nearly linear depth even in the total inequality budget. The symmetric version allows the retained triple to be chosen last, and $p=N$ already gives nearly linear depth in the label count with polynomial lift size.

## The normals that retain depth

Let $I$ sum all internal distances, $D$ be the space of arrays constant on each pair of distinct classes and zero within classes, and $`v\in D^\perp`$. In the score

```math
u=v-LI,\qquad L\gt\|v\|_1 ,
```

replace every endpoint by its class representative in a feasible array $X$, obtaining $`\bar X\in D`$. Each entry changes by at most $I(X)$ by the triangle inequalities. For different classes the two endpoint-to-representative distances occur in disjoint classes. For a single class the change is just the original internal distance. Thus $`u(X)\le(\|v\|_1-L)I(X)`$, with equality at zero internal loss. This works on cuts and on $`K_N`$. It includes the explicit dominant multipliers of FACE. For a list of $l$ directions outside $D$ the finite hyperplane avoidance there still works inside this open set, with $`O(N^2\log(2+N^2 l))`$ bits per entry by the integer polynomial perturbation in that proof.

For the representative projection $\pi$ and any $A\ge0$ we even have

```math
h_{K_N}(Au+\pi^\top w)=h_{K_t}(w).
```

Every array projects into $`K_t`$ and every projected array has a zero-loss extension. At $A\gt0$ the winners are just the zero-loss lifts of winning arrays. Repeat as desired, choosing the next operation after seeing the current lift. Consequently every retained triple forces [the interval bound (2)](depth.md#accounting-for-one-network) on either supplied term after this common addition. Any other restricted summands contribute convex functions. For unit absolute error on the restricted support use three times the displayed prices, of radius $`12M^2`$. A translated line on the original inputs additionally pays for the pulled normals, at most the sum of their scaled sup norms for coordinate selectors. There is no approximation-through-differentiation step.

For the shifts on $`N=t(k+1)`$ this covers $`t^k`$ choices. With $t=3$ there are exponentially many in $N$. With $t$ growing and $k$ fixed, a linear number of labels survives. Arbitrary auxiliary coordinates independent of the original scores would not have this property. The whole construction lives in cut coordinates. To place it in the original mixed face, first use the [inverse of the cut map](../face-transfer/directions.md#a-family-of-disjoint-direction-spaces), then $J$ from [the mixed transfer](register.md#every-normal-at-a-counted-price). A single is the corresponding edge from the reference label. A pair is half the sum of the two singles minus half their mutual edge. This adds $`O(N^2)`$ signed copies or constant-bit arithmetic operations and $`O(N^2\log(2N))`$ sparse bits. The forward cut map on scores uses its transpose, with at most a linear factor in the sup norm per such map. The initial mixed exposure does not move the addition. These transfers are structural and assume the stated face identification.

## The normals that erase depth

Here each of $t\ge3$ classes must have at least two labels. Select $`p_i,m_i`$ in class $i$. Assign each extra label in class $i$ to $`p_i`$. Write $W$ for the sum of the within-sign distances on the selected labels, $C$ for all $`t^2`$ cross-sign distances, $`J_0`$ for the sum on $`p_i m_i`$ and $E$ for the sum from extras to their assigned labels. Use the integral score

```math
2(W-C)-J_0-2E .\qquad (5)
```

All entries have magnitude at most three. On a cut represented by bits $x$,

```math
W-C=-\left(\sum_i x_{p_i}-\sum_i x_{m_i}\right)^2 .
```

This follows by expansion since there are equally many signs. Hence (5) attains zero precisely on cuts constant in each class. It exposes the same target face as the internal penalty.

The following proof applies to **any** feasible polytope of nonnegative distances satisfying the triangle inequalities and perimeter cap $P\gt0$ on all triples, provided it contains this witness. On selected labels put $P/3$ within each sign and $P/6$ across signs, duplicating the assigned rows for extras. For $`K_N`$ use $P=9/4$. The constant triple $`(3/4,3/4,3/4)`$ is the average of permutations at $x=1/2$. The mixed triple $`(3/4,3/8,3/8)`$ is the sum of weights $3/8$ on each of $`(1,1,0),(1,0,1)`$ and $1/4$ on zero. Degeneracies are permitted. The same witness criterion holds for the usual metric polytope with $P=2$.

Sum all triangle inequalities bounding a within-sign distance by a two-edge path through an opposite label. Give an inequality weight $\alpha$ when the intermediate label has the index of one of the endpoints and $\beta$ otherwise, where

```math
\alpha=\frac{3}{4(t-1)},\qquad \beta=\frac{1/2-\alpha}{t-2}.
```

Both are positive. A within edge has coefficient $`2\alpha+(t-2)\beta=1/2+\alpha`$. Across signs the matching indices have coefficient $`2(t-1)\alpha=3/2`$ on the other side, and all others $`2(\alpha+(t-2)\beta)=1`$. Thus

```math
W-C-J_0/2-E\ \le\ (1/2-\alpha)W-E\ \le\ (1/2-\alpha)t(t-1)P/3 .
```

The last step sums the perimeter bounds inside each sign, counting each edge $t-2$ times. The witness attains both inequalities. Equality forces $E=0$ and every triangle used to be tight. For each opposite label the pairwise sums of its distances to the first sign are the fixed within-sign distances. These sums determine the list uniquely when $t\ge3$, by adding two sums sharing one index and subtracting the third. Thus all cross columns agree. Reversing the signs also makes all rows agree. Each within distance must be twice the resulting common entry. The perimeter total fixes the scale, and zero distances fix all extras. This proves uniqueness of the maximizing point even before projection.

The winning vertex stays unique on a neighborhood because the polytope has finitely many vertices. Within $`D^\perp`$ the same neighborhood can be shrunk to retain the exact cut face. Thus (5) too can be perturbed to avoid a finite list outside $D$. The two open sets prove different outcomes with the same surviving target and selector.

## Removing sums of low-dimensional terms in one step

Now use FACE's particular labels $`(\ell,x)`$, $`0\le\ell\le k`$, $`x\in\mathbb Z/t`$, $t$ prime, grouped by $`x+a_\ell`$ with $`a_0=0`$. Write $`D_a`$ for the corresponding repeated arrays. A real subspace $V$ of dimension $s\ge1$ meets at most

```math
(t-1)t^{s-1}
```

of the $`t^k`$ spaces nontrivially. To see this, choose one nonzero witness in each nontrivial intersection. Each has a nonconstant row at level zero, since all rows repeat such rows and a constant row must vanish by the diagonal. Fix a single real linear combination of the level-zero rows giving a nonconstant function on the reference columns for every witness. The excluded coefficients form a finite union of proper subspaces.

For a witness the combined row on level $\ell$ is $`f(x+a_\ell)`$ for the same nonconstant $f$. Some nonzero discrete Fourier coefficient is nonzero by invertibility of the Fourier matrix. For any fixed frequency $`r\in\{1,\ldots,t-1\}`$, take this coefficient on each level using the convention $`\sum_x f(x)\zeta^{-rx}`$, $`\zeta=\exp(2\pi\mathrm i/t)`$. This is a linear image of the complexification of $V$ of dimension at most $s$. After dividing by the nonzero first coordinate, the image vectors are

```math
(1,\zeta^{ra_1},\ldots,\zeta^{ra_k}) .
```

They lie in an affine space of dimension at most $s-1$. Some at most $s-1$ coordinate positions distinguish all points there by a pivot minor of its direction basis. Each has at most $t$ values. Primality makes the displayed vectors identify the shifts. Summing over frequencies proves the bound. For $s=1$ the pairwise disjointness in FACE gives the stronger one.

Consequently for a Minkowski sum of terms of positive affine dimensions $`s_i`$ in the current coordinates, if

```math
\sum_i (t-1)t^{s_i-1}\lt t^k ,
```

choose one shift whose space misses every direction span except at zero. Point terms cost nothing. A dominant internal penalty with a generic transverse perturbation then exposes a point of every term at once, by avoiding their finitely many edge directions. No bound on the edge count or maximum depth of any term is needed. In particular with fixed prime $t$ and growing $k$, polynomially many terms of dimensions at most $`(1-\epsilon)k`$ for fixed $\epsilon\gt0$ disappear. On this same normal the triple example survives. With $t$ unbounded the same inequality also retains large cut faces. This is a condition on an actual Minkowski decomposition of the current output. Projecting an intersection of constraints for small triples does not give such a sum.

## Replays and comparison

Run `python3 -B triangles.py` here. It checks 388 triple generators and 129 prices including ties, exact combined coefficients and equality ranks for $`3\le t\le8`$, all 4608 cut and shift choices for $t=3,k=2$ and rational span intersections in dimensions one to three for $t=3,k=3$. These tests check the identities and small cases. The higher-dimensional arguments and Fourier count are human proofs.

Zero-distance duplication is standard, for example [Deza, Grishukhin and Laurent, p. 164, equation (2.7) and following text](https://korandi.org/docs/misc/setsgraphsnumbers/setsgraphsnumbers11.pdf#page=8). [Laurent, Graphic vertices of the metric polytope, §3 before Theorem 3.4](https://pure.uvt.nl/ws/portalfiles/portal/1215595/Metric.pdf#page=11) discusses the complete bipartite metric ray used here. [Aboulker et al., Observation 5](https://arxiv.org/pdf/1806.00541#page=2) use graph minors for correlation. The comparison here fits the deep polygon to all triples and a balanced exposing score to the **same** partition as the retaining score. The index checks included “metric polytope triangle cut inequality”, “metric polytope”, “hypermetric cone” and citations and references for DOI 10.1016/0012-365X(94)00091-V and arXiv 1806.00541. The CS slice had four citing records and no outgoing references for the Laurent paper. See [snapshot limitations](depth.md#comparison-and-replay). No priority conclusion.
