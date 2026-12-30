# A vanishing fraction of exceptions can defeat cubic size

Fix $n$ nonroot labels and let $P$ be the spanning-tree polytope on the $n+1$ vertices. Put $`M=\binom n2`$ and $m=M+n$. With any integer $`g\ge1`$ there is an invariant positive output $X$ of an identity $P+H=X$ and one system of [type (1)](descent.md#the-coefficient-hypothesis) with

```math
 |J|=2Mg,\qquad e=O(m\log m),\qquad r=m,\qquad \mathrm{xc}(X)\ge Mg .                                \qquad (9)
```

Here $r$ is the real rank of the displayed exceptional contribution, $e$ the number of unrestricted slots, and $`\mathrm{xc}`$ counts all inequalities in an ordinary real lift, allowing equations and unbounded fibers. Thus for $`\log n\ll g\ll n`$ in the sense $`\log n=o(g)`$ and $g=o(n)$, the relative exception count tends to zero while the **total** cost is subcubic. For example take $`g=\lceil(\log_2 n)^2\rceil`$. The total cost is within a factor $2+o(1)$ of the ordinary minimum for the **fixed output**. No unused copies or artificially split inequalities are needed to dilute the exceptional fraction.

## The completion and the added term

First take the edge permutahedron $`\Pi_m`$ with consecutive levels starting at one. There is a polytope $Q$ with $`P+Q=\Pi_m`$. This unit-scale statement is known, see [Hertrich and Loho, v4, section 4.3, p. 15](https://arxiv.org/pdf/2411.03006v4#page=15) ([journal](https://doi.org/10.1137/25M180130X)) and [the local comparison](../tree-complement-prior/prior.md) at `69e3e4755566f687a0ae33787ba15346a7a86cd0`.

For clarity, let $f(S)$ be the sum of the largest $`|S|`$ levels minus the forest rank of the edge set $S$. The increment on adding an edge is $`m-|S|`$ minus zero or one. This decreases weakly as the set grows, so $f$ is submodular. Take $Q$ defined by $`q(S)\le f(S)`$ and equality on the full set. Successive increments along any linear order give a feasible vector, since deleting earlier elements only increases the increments. It attains all ordered prefix bounds. Upper and lower bounds on each coordinate follow from singletons and complements. Express any price by nonnegative coefficients on decreasing prefixes and a signed constant. The prefix optima of $P$ are the forest ranks by greedy extension, and those of $`\Pi_m`$ are the largest-level sums. This proves the identity for every price, including ties.

Write $s$ for the unit-entry vector on the root star, zero elsewhere, and $`e_a`$ for the coordinate vector of a nonroot edge $a$. Add

```math
 Z=\sum_{a}\mathrm{conv}\{j e_a+j^2s:0\le j\lt2^g,\ j\in\mathbb Z\}
```

to both sides, giving $`X=\Pi_m+Z`$ and $H=Q+Z$. The same height direction $s$ is used in all polygons, with no enlargement of the edge display. The sum is invariant under all nonroot relabelings. For [the nested permutahedron stages](cliques.md#the-three-tests) every polygon can always take its last point, since both scalar prices are nonnegative. Thus this is also a test of (7) on the permutahedron with an extra summand. In that application the extra summand is $Z$.

## A common lift and all row coefficients

Take a product of a sorting lift of $`\Pi_m`$ and one identical polygon lift for each nonroot edge. Sum their outputs. In a sorting network with the [Ajtai–Komlós–Szemerédi size bound](https://doi.org/10.1007/BF02579338), [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) ([journal](https://doi.org/10.1007/s10107-014-0757-1)) gives two inequalities per comparator. Count all of them as unrestricted, regardless of any incidental symmetry. Write $p$ for the permutahedral component of a chosen column. The entire exceptional term is $`F(w,x)=h_{\Pi_m}(w)-w\cdot p`$. It has a nonnegative decomposition by those inequalities using one fixed preimage for $p$ and dual multipliers at each price.

The polygon lift is [the consecutive parabola construction](../path-overlap/chain.md#one-comparison-per-fold) at `31334b76b48a81bc975402d7b1da71891239b2e1`. Compare [Bogomolov, Fiorini, Maksimenko and Pashkovich, v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3) ([journal](https://doi.org/10.1007/s00454-015-9682-1)). Start at $(u,v)=(0,0)$. For $`i=1,\ldots,g`$, put $`d_i=2^i-1`$, require $`0\le t_i\le d_i-2u`$ and replace the pair by

```math
 (u+t_i,\ v+d_i t_i).
```

The two endpoint maps keep or reflect an old index $j$ to $`d_i-j`$ on the parabola. Both are affine on the old polygon and the width is at least one. Interpolation and convexity give precisely the new polygon. Output $`u e_a+v s`$ after the last step. This costs $2g$ inequalities per edge.

Here are explicit equivariant coefficients. Start with scalar prices $`X_0=w_a`$ and $`Y=w\cdot s`$. Proceed backwards from step $g$ to one. If the current horizontal price is $`x_0`$, let $`c=x_0+d_iY`$ and $`p_+=\max(0,c)`$. Give the lower and upper slacks the coefficients $`\max(0,-c)`$ and $`p_+`$, then replace $`x_0`$ by $`x_0-2p_+`$. Indeed the step contributes $`d_i p_+`$ to support and

```math
 p_+(d_i-2u)-c t_i=\max(0,-c)t_i+p_+(d_i-2u-t_i)
```

to the difference from that support. This preserves the full interval at a zero comparison. The coefficient of a good slot depends only on its step, side and these two prices. Relabeling the edges permutes the slots exactly. Each output column has one decomposition and one preimage throughout, with no requirement that other decompositions agree. This proves (1). The two factors are paid once in the printed positive system. Sparse equations, variables and wiring use $`O(m\log m+Mg)`$ entries with $`O(g+\log m)`$ bits per integer or location for the positive formulation. The network bound is used for existence.

The exceptional rank is at most $m$, since the permutahedron has affine dimension $m-1$. Every one of its vertices occurs among the permutahedral parts of the chosen output columns. Use an interior price of its order cone avoiding the finitely many polygon ties. Each component of any decomposition of the maximizing point must itself maximize. Differences of the resulting slack columns span the $m-1$ dimensional space of linear price functions with zero-sum coefficient vector. One slack column is outside this space since the support of a nonsingleton bounded polytope is nonlinear. This proves $r=m$. The sorted component itself requires at least $`\log_2(m!)`$ inequalities by its vertex count. In particular the real rank and the unrestricted slot budget have different orders in this presentation.

## The good slots reflect actual output cost

Given any tuple of integers $`j_a`$ in the displayed ranges, use $`w\cdot s=-1`$ and $`w_a=2j_a`$. In polygon $a$ the score at $i$ is $`j_a^2-(i-j_a)^2`$, uniquely maximized at $`j_a`$. These are strict choices, so perturb slightly to make all edge prices distinct, preserving every polygon winner. The full sum now has a unique maximizing vertex. Distinct tuples give distinct vertices. Otherwise a fixed decomposition of the common output would maximize in every polygon for both prices. There are at least $`2^{Mg}`$ vertices. A lift with $b$ inequalities has at most $`2^b`$ faces by their tight sets, and each vertex pulls back to its own nonempty face even with unbounded fibers. This proves the last assertion in (9).

These vertex and rank arguments concern the specified output. The [all-price descent](descent.md) precludes a fixed number of bad slots at subcubic cost on this target. The [stronger test](cliques.md) gives $`r=\Omega(n^2/(T+1))`$ for any subcubic presentation here, using $`\Pi_m`$ as the tested summand and the nested rows above. In particular simply reclassifying the good slots cannot make the exceptional rank linear.

## Repricing after deletion

Removing $Z$ yields the actual sorting lift at $`O(m\log m)`$ positive inequalities, all allowed to be asymmetric. A negative formulation for the same $Q$ is given at $2m(m-1)$ inequalities by [the signed-path candidate](../tree-complement-prior/paths.md) at `69e3e4755566f687a0ae33787ba15346a7a86cd0`, if that separate result is used. For $Q+Z$ add the $2Mg$ polygon inequalities. The positive claims here use only the unit identity. Removing also $Q$ returns the ordinary tree target. Its [symmetric rooted formulation](../tree-complement-prior/comparison.md#price-both-images) at `0f74170b8941992ed65a4c3bd5fb8d93adcb806f` costs $2(n+1)m$ with zero negative cost. The old fraction of equivariant slots is not a property of these new lifts.

[Exact replay](addition.py) checks the rank increments and winner sums on the four-vertex complete graph, all fold slack identities on a small integer grid, and the simultaneous exposures of $`4^6`$ distinct vertices with four nonroot labels. These finite checks are separate from the asymptotic arguments.
