# What the summand theorem buys for spanning trees

This comparison addresses [priority](../../../../../../OBLIGATIONS.md) for [the construction](../subtour-neighborhoods/complement.md) at `f283e8b56e1950407da8c43ba0f7e3945b88b754`, blob `3faf2a0a376c1099df613f97174abed9de8737d6`. It carries no independent verdict.

Take the complete graph on $`N\ge3`$ vertices with edge set $E$ of size $`m=\binom N2`$. Let $P$ be the spanning-tree polytope and let $`R=\Pi_m`$ permute the levels $`1,\ldots,m`$ on the same edges. A summand $Q$ with $`P+Q=R`$ is **unique**, since its support function has to be $`h_R-h_P`$. Equivalently, it is the set of translations $q$ with $`q+P\subseteq R`$. Indeed the latter condition is $`u\cdot q\le h_R(u)-h_P(u)`$ for all $u$. All three images are polytopes. Real lifts may have unbounded fibers and equations are free.

**Finding.** Unit scale and the positive budget have direct precedents. The negative budget in the pinned note also follows by a short application of classical matroid intersection and LP duality once one introduces a marked copy of the edges at each cardinality. This deduction gives $`(m-1)(a+4m+1)`$ inequalities from any $a$-inequality lift of $P$. I did not locate that application stated in the sources below.

## Exact prior implications

* [Postnikov, Reiner and Williams, v2, Proposition 3.2](https://arxiv.org/pdf/math/0609184v2#page=10) ([2008 article](https://doi.org/10.4171/DM/248)) characterize generalized permutohedra by the braid fan and summands of usual permutohedra. One still has to specify the levels. [Hertrich and Loho, 28 May 2026 v4, section 4.3, pp. 15–16](https://arxiv.org/pdf/2411.03006v4#page=15) ([journal](https://doi.org/10.1137/25M180130X)) explicitly allow scale one for matroid bases. Theorem 4.7 uses a hard summand, and the paragraph following it leaves the cost of the other summand open.
* [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([2015 article](https://doi.org/10.1007/s10107-014-0757-1)) supplies two inequalities per comparator in a sorting network, hence $`O(m\log m)`$ for $R$. Subtracting a set inside this lift would require witnesses in the fibers. Projection does not automatically commute with that operation. [Sadraddini and Tedrake, Theorems 1–2 and Corollary 1](https://arxiv.org/pdf/1903.05214v1#page=4) ([2019 article](https://doi.org/10.1109/CDC40024.2019.9029363)) give a sufficient affine certificate for containment of affine images, with extra hypotheses for necessity. In particular, the projection dropping internal comparator variables has no left inverse on the full variable space. Invoking the corollary would require another argument.
* [Aprile, 15 December 2026 v1, Theorem 1](https://arxiv.org/pdf/2612.23855v1#page=1) bounds the independence polytope of a regular matroid with $m$ elements and rank $r$ by $`O(rm)`$. Maximum cardinality cuts out the bases for free. In the graphic case the order $`O(Nm)`$ for $P$ is classical. This result supplies an input to the deduction below. Its output polytope does not represent $Q$.
* [Kolman, Koreček and Tiwary, v1, Corollary 1.5](https://arxiv.org/pdf/2612.21167v1#page=5) allow **some** pair of uniformly constructed rational lifts for efficiently evaluable support, under polynomial dimension and a given vertex encoding bound. [Black et al., Hexagon v1, Corollary 1.4](https://hexagonmath.org/pdf/2612.00451v1#page=5) likewise allow a choice of difference under their homogeneous integral slope and encoding conditions. Even an efficient evaluation of $`h_Q`$ used in these results would give a virtual representation of $Q$. An ordinary lift of this particular $Q$ is a different output.

## A deduction using two matroids

Write $`r(S)`$ for the size of a spanning forest of $`(V,S)`$, including isolated vertices in the graph, and $`f(k)=k(2m+1-k)/2`$. Greedy prefix sums give $`h_P(\mathbf1_S)=r(S)`$, $`h_R(\mathbf1_S)=f(|S|)`$. The latter subset bounds and the total describe $R$, by writing any price as a constant vector plus a nonnegative sum of sorted prefix indicators. Consequently the translation test for $Q$ is exactly

```math
q(E)=f(m)-(N-1),\qquad q(S)+r(S)\le f(|S|)\quad(\varnothing\ne S\subsetneq E).
```

Fix $`1\le k\lt m`$. Give each edge a marked and a plain copy, with coordinates $y$ and $z$. Intersect these two independent set polytopes.

1. The graphic matroid on marked copies, with all plain copies free. Its marked coordinates are exactly $`0\le y\le p`$ for some $`p\in P`$. A forest extends to a tree. Conversely decompose $p$ as a convex combination of trees and delete edges fractionally to reach $y$. Explicitly, in each tree retain an edge with probability $`y_e/p_e`$ when $`p_e\gt0`$. This is only a convex combination argument.
2. The partition matroid allowing one copy per edge, truncated at $k$. Its conditions are nonnegativity, $`y+z\le\mathbf1`$ and $`(y+z)(E)\le k`$. For integrality, the totals per edge form a cube cut by the integer cardinality bound, with binary vertices. Split each selected edge between its two copies in the prescribed proportions.

By [Edmonds' theorem as stated in Schrijver, Corollary 41.12b, (41.45)](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-41%3AMatIntersection.pdf#page=15), the intersection is the common independent set polytope. Take its face $`(y+z)(E)=k`$. The upper bounds on $z$ from the first polytope already follow from the second. This proves integrality **after projection to the two copies**. There is no integrality premise on a supplied tree lift. Taking $`x=y+z`$ recovers the projected test in the pinned note.

```math
\max\{q\cdot(y+z)+y(E):p\in P,\ 0\le y\le p,\ z\ge0,\ y+z\le\mathbf1,\ (y+z)(E)=k\}
=\max_{|S|=k}\big(q(S)+r(S)\big).
```

For each selected set, marking a largest forest attains the bonus. The objective has a **plus** sign. This face is nonempty even with no marks. Its lifted description costs $`a+4m`$. By [Conforti, Kaibel, Walter and Weltge, v2, Proposition 1](https://arxiv.org/pdf/1502.02817v2#page=3) ([2015 article](https://doi.org/10.1016/j.orl.2015.06.011)), one upper support test costs at most one extra inequality. Use the price $`(q+\mathbf1,q)`$ on the two copies, free dual multipliers for equations, and right side $`f(k)`$. The optimum is finite, even with unbounded auxiliary fibers. Intersect the $`m-1`$ tests with separate multipliers on **one** $q$ and impose the total. This proves the count. Dropping the redundant lower bound on $x$ alone saves the same $m$ per test in the pinned proof. The extra information here is exactness of the fractional test for arbitrary $q$.

## Scale and ties

On the triangle the strict order $`1,2,3`$ gives tree $`(1,1,0)`$. For a putative summand in $`\lambda R`$, $`\lambda\ge0`$, the required point is $`(3\lambda-1,2\lambda-1,\lambda)`$. Adding tree $`(1,0,1)`$ would give last coordinate $`\lambda+1`$ and first coordinate $`3\lambda`$, violating the top-two bound $`5\lambda`$ whenever $`\lambda\lt1`$. A larger scale adds $`(\lambda-1)R`$ to the complement. Removing it has a cost of its own.

At unit scale the negative vertices are permutations of $`(2,1,1)`$. At price $`(1,1,0)`$, $`(3,2,1)`$ and $`(1,2,1)`$ are valid positive and negative winners. Their difference $`(2,0,0)`$ is outside $P$. The whole-face assertion is $`F_R=F_P+F_Q`$ at the same price. A positive winner decomposes into winners because both component deficits are nonnegative. Arbitrarily pairing tied outputs for subtraction would lose this condition.
