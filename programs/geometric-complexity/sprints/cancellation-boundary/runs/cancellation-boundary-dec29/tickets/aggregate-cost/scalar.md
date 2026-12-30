# What the scalar pair actually pays

Let $`K_0`$ be the mixed two-port hull, $`K`$ the same labels with the **one** sum $`T=\sum_i x_i y_i`$ appended, and $`K_3`$ the three-port hull. Here $`y_i`$ denotes the third designated row's own exit. A scalar pair for $K$ means two fixed rational formulations with nonempty bounded projections satisfying $`K+Q=R`$ as in [the program control](../../../../../../CONTROL.md) at `992bb80a75c7a56a9dd0028b4c80212d6e4aaed1`. Equations and projection maps are free only in the **inequality** count.

**Finding.** Every positive side $R$ needs at least $`\dim K+n`$ inequalities, one higher as an absolute floor than the same calculation gives for $`K_0`$. Exactly zero extra inequalities are necessary on a projected matching control with linearly many independent missing products, even in comparison with the optimum over all common summands. There is no deduction here that the two minima agree, or differ strictly, on the full mixed problem. None of the physical measurement prices occurs in the definition of that minimum.

## Changes of coordinates and common addition

Put $`n=11m/2`$, $`q=9m/2`$ matching rows. Retain all displayed old coordinates, including redundant rows if desired. For the scalar XOR sum $C$ and the selected meridian order $d$ of [the contact comparison](result.md),

```math
C=\sum_i(x_i+y_i)-2T,\qquad d=1+120C .
```

Each replacement of the last coordinate is invertible affine given the unchanged scores. The [fixed-order self-linking version](paired.md) similarly gives one affine coordinate $L$ with nonzero coefficient on $T$. If $`F(z)=Az+c`$ and $`K+Q=R`$, then

```math
F(K)+AQ=F(R),\qquad h_{F(K)}(a)=h_K(A^{\mathsf T}a)+a\cdot c .
```

Thus reversible coordinate changes leave the optimum inequality count unchanged. Keep the offset on just one side and transpose the price. Rank-deficient maps give the forward comparison and keep the entire maximizing preimage for each pulled-back direction. The identity on all old coordinates plus one row of $m$ unit coefficients sends $`K_3`$ to $K$. Applied to **supplied** formulations it costs zero new inequalities, $`m-1`$ additions per side and $`O(m\log m)`$ extra indexed bits. Conversely forgetting the last coordinate sends $K$ to $`K_0`$. In particular the three minimum total counts are weakly increasing in the order $`K_0,K,K_3`$. This is a projection comparison only.

The old interface has $`\Theta(m^2)`$ entries. Its full sparse identity map uses $`O(m^2\log m)`$ bits. Use an extra variable and an equation per output row if needed to avoid expanding a dense composition. The changes for $C,d$ use $`O(m)`$ additional scalar wires and bounded coefficients. The direct contact order $`1+240T`$ uses just a constant number. The fixed-order self-linking chart uses $`O(\log m)`$ coefficient bits. With signed integer prices and threshold of at most $w$ bits, subtract the offset and clear the known common denominators positively. These substitutions need at most $`w+O(\log m)`$ bits per new coefficient and threshold, using exact fractions for readings. Arbitrary unrelated rational changes have to pay for their actual nonzeros and denominators. A dense recoding need not be cheap. No such recoding enlarges the affine span of the old coordinates.

For any common polytope $Z$ the identity also gives $`K+(Q+Z)=R+Z`$. With $z$ inequalities for $Z$ and common dimension $a$, direct products use $`2z`$ extra inequalities in total, two copies of its printed description and $`2a`$ scalar additions with their indices. In a given direction the exposed face of a sum is exactly the sum of the exposed faces. Every maximizing decomposition has both components maximizing. Label scores with a common translated copy get the same additive constant, so the [four-corner test](locality.md) persists on those labels. An arbitrary lift of $R$ need not supply labeled decompositions at all. Preserving a support difference alone does not require reporting any winning label, homology class, marking, or cover multiplicity.

## Two lower bounds that do apply without a label decoder

**Dimension.** In the reduced chart there are $m$ bits, $`\binom q2`$ matching coordinates, $qm$ exits and $`2m`$ old products. There are $q$ independent row equations. Eliminate one designated non-own exit per row. Then

```math
d_0=\dim K_0=3m+\binom q2+q(m-1),\qquad \dim K=d_0+1 .
```

To see exactness start at zero bits and all the eliminated exits chosen. Single bit flips and alternative single exits give their own independent columns. A single matching edge in place of the eliminated exits at its endpoints gives its coordinate. Turning on one bit and choosing its own designated exit at one of its first two ports then adds just its product beyond the previous span. Doing this at one third port adds the final direction. All matchings used here have at most one edge. Internal prefix and redundant coordinates are affine in this chart by the [row identities](../fixed-markings/comparisons.md) at `724d6dc8157a18dbc7419ae2527d718059b5e66e`. In particular at least one new independent output is needed for a fixed affine readout. It can already be present as a linear combination in an auxiliary space.

**A cube summand.** For every nonempty polytope $Z$ in $`\mathbb R^a`$, a formulation projecting onto $`[0,1]^a+Z`$ needs at least $`2a`$ inequalities. This follows from [Grande, Padrol and Sanyal, v2, Lemma 2.3](https://arxiv.org/pdf/1601.02416v2#page=4). The positive and negative last-coordinate faces are disjoint facets. Each contains a translate of the full remaining cube and, after dropping the fixed coordinate, is the sum of that cube and the projection of the corresponding face of $Z$. Induct from dimension zero. This argument permits arbitrary common addition, even when the whole polytope is no longer a combinatorial cube.

For clarity the same proof works with unbounded auxiliary polyhedra. A proper nonempty exposed face in the output lifts to a proper face. A face is specified by making all inequalities tight that are tight throughout it. Indeed at a relative interior point all others have strict slack, so any feasible point satisfying those equalities can be extended a little past the relative interior point on their line, forcing membership by faciality. With two disjoint faces, if either lift uses at least two tight inequalities, changing those to equations saves at least two on that side. Otherwise both lifts are cut by single, distinct inequalities. On either equality cut the opposite inequality is strictly slack and can be dropped. A violating point after dropping it would give a point of equality by interpolation with a feasible one, contradicting disjointness. This gives the minimum of the two face lower bounds plus two. A chain of proper faces similarly costs at least one per strict step, giving the codimension bound of their Corollary 2.2.


**Apply both bounds.** In each of $`K_0,K`$ there is an exposed $n$-cube. Forbid all matching edges, allow each matching row exactly two fixed non-own exits, and keep all bits free. For a center any two exits suffice. The restrictions set nonnegative coordinates to zero, the products vanish and all $`m+q`$ choices are independent. The chart has an affine inverse taking one exit per row and all bits.

For either hull $P$, expose this face $F$ with a relative interior choice of normal. More precisely let $U$ be the direction space of $F$. The exposing normals contain an open subset in $`U^\perp`$ by strict inequalities at the other vertices. Avoid all tie hyperplanes between vertices of $Q$ whose difference is outside $U$. There are only finitely many proper hyperplanes in this exclusion. The exposed face of $Q$ then has direction space contained in $U$. Thus the exposed face of $`P+Q`$ has dimension $n$ and is affinely a sum of the cube and another polytope. This choice is for the lower bound. No generator has to find a normal. The cube bound and a flag of faces from there to the whole sum give

```math
\mathrm{xc}(P+Q)\ \ge\ 2n+\dim(P+Q)-n\ \ge\ \dim P+n .
```

This lower bound charges the positive side alone for every common summand, in any affine realization. It applies even to a decoder allowed to ignore all the labels. The difference of one in the two final right-hand sides is **not** a difference of one between optima.

## A matching comparison with exact equality of optima

With the **full** perfect matching dictionary, the directed entries at each pair agree. Their product is already the edge indicator, and $T$ is a sum of old coordinates. No additional observation is required.

For the adverse comparison use [the matching blocks](../one-host/width.md#controls-on-the-inference) at `72672db19733b944bb43bec42e64cf3a491e0fdf`. Take $`1\le b\le\lfloor n/6\rfloor`$ disjoint copies of $`K_{3,3}`$ with edge $`(1,2)`$ deleted, forcing remaining rows into fixed pairs. Forbid every unlisted edge. Observe just the first two diagonal indicators $x,y$ in each block. The four permutations give all four binary pairs exactly once, with third diagonal $`z=xy`$. Append the single sum of the third diagonals. The old projection is a $`2b`$-cube. The four-corner test gives error $`b/4`$ for the best old affine price. In the direction $`2\sum z-\sum(x+y)`$ there are $`2^b`$ tied winning matchings. Missing even one independent pair in the local-price model prevents keeping exactly that set.

Both scalar pairs have minimum total inequality count **exactly** $`4b`$. For either, project the positive side to the old coordinates. It has the $`2b`$-cube as a summand, giving the lower bound above. For the upper bound take one simplex of four nonnegative masses summing to one per block, projecting to the averages of the diagonal indicators, and use a point for the negative side. The new projection appends the sum of the masses at $`(1,1)`$. One fixed lift for both has $`4b`$ inequalities and $b$ sum equations, $`O(b)`$ bounded entries and $`O(b\log(2b))`$ indexed bits. There is no additional inequality, just the sum row. Even retaining all third diagonals gives the same count.

In any signed direction the winning masses are precisely those supported on the full set of tied local winners in each factor, with no restriction at all in a block with zero price. All joint winning matchings are their Cartesian product. The statement includes all classes of each winner without a class-uniqueness assumption. [The earlier matching analysis](../face-reuse/matching.md) at `882a2f33b414a4359b5254fdd5df9b17afd9e7df` already uses these four masses and tests reuse after a common addition. Here we compare the **minima over all pairs** and the cost of appending the aggregate.

[prices.py](prices.py) checks the triangular rank witnesses through $m=12$, isolates each third XOR against the full dictionary there and tests $125$ signed matching directions. They realize all $15$ possible nonempty local winning sets and also test both endpoints of a common segment, including a tied segment. The geometric hardware and label lower bounds play no role in the proof of the scalar minima.
