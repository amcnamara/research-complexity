# A smaller exponent for negative winners

**Candidate for faces.** On every wall, count a shadow of one negative lift and a shadow of its polar multiplier polytope. The key constraint is that **their extension dimensions sum to a prescribed number**. They cannot both attain the dimension giving the golden-ratio vertex bound. This improves the leading constant of the budget test even for arbitrary projections.

Let $`C_n`$ be the hull of the binary singles and pair products, $`D=n(n+1)/2`$, and let $`C_n+Q=R`$ hold for nonempty polytopes. Take one real polyhedral extension of $Q$ with $a$ inequalities. Allow arbitrary affine output, free equations, unbounded fibers, redundant rows and a new choice of both terms. Use binary logs. For each edge $e$, let $`W_e`$ be the hyperplane perpendicular to its direction, and $`U_e`$ the prices exposing exactly $e$. Write $`J_e`$ for the number of vertices of the orthogonal projection of $Q$ onto $`W_e`$ uniquely maximizing somewhere in $`U_e`$. Then

```math
 \log J_e\le \gamma a+\frac D2\log(1+a/D)+O(D),
 \qquad \gamma=\tfrac14\log(27/4)=0.6887218755\ldots .                \qquad (1)
```

The [earlier estimate](../count-prior/lifts.md) at `fd18fb0ad494b1e28d647c5bd72ee58fbcee4774` gives $`(\log\varphi)a+O(1)`$ by counting all lift vertices after a cap, with $`\varphi=(1+\sqrt5)/2`$ and $`\log\varphi=0.6942419136\ldots`$. Keep the better estimate at finite size. The gain in (1) comes from the output dimension. It holds for the **entire projected vertex set**, without an averaging hypothesis on the walls.

## Finite statement

Fix any affine image $P$ of the lift with bounded image and positive dimension $k$. For the application take $`P=\mathrm{proj}_{W_e} Q`$, so $`k\le D-1`$. At dimension zero there is just one winner. Reduce to a bounded extension with $`s\le a+1`$ facets and dimension $d$ as below. Put $`d'=s-d+k-1`$, $`r=k-1`$, and $`J=f_0(P)`$. For $`1\le h\lt s`$ put

```math
 V(s,h)=\binom{s-\lfloor(h+1)/2\rfloor}{s-h}
       +\binom{s-\lfloor(h+2)/2\rfloor}{s-h}.
```

Then

```math
 J\ \le\ \min\left\{ V(s,d),\ \frac1k\binom{d'}r V(s,d')\right\},
 \qquad
 J^4\ \le\ 16(27/4)^s(4/3)^r\left(\frac1k\binom{d'}r\right)^2 .       \qquad (2)
```

The first estimate is usually preferable for numerical checks. A known bounded extension needs no extra cap row. In particular (2) applies with the **same** bounded extension in all wall projections if we cap once for $Q$ itself.

### Constructing the second lift

Restrict to the affine hull and take a complement to the kernel of all inequality rows. This kernel is lineality, which maps to zero since the image is bounded. In that slice pick a preimage per image vertex. Bound the sum of the nonnegative slacks by one more than the largest chosen sum. All image vertices remain, and the slice is now bounded since the linear part of the slack map is injective. This is the cap from [the prior comparison](../count-prior/lifts.md#derivation).

Work in the resulting affine hull. Delete redundant inequalities. Translate an interior point of this polytope and its output to zero, and normalize each row to right side one. Identify the output span with $`\mathbb R^k`$. Thus $`P=T Z`$ with $`T:\mathbb R^d\to\mathbb R^k`$ onto and

```math
 Z=\{x:A^\top x\le\mathbf 1\},\qquad A\in\mathbb R^{d\times s}.
```

Boundedness places zero in the interior of the convex hull of the columns of $A$. Otherwise separation gives a nonzero recession direction. In particular $A$ is onto, and there is $`z\gt0`$ coordinatewise with $`Az=0`$ and $`\mathbf 1^\top z=1`$. For the latter, mix a small positive amount of the uniform column average with a point of the hull on the opposite ray to get zero.

For the polar $`P^\circ=\{w:h_P(w)\le1\}`$, a lift is

```math
 Y=\{(\lambda,w):\lambda\ge0,\quad A\lambda=T^\top w,\quad
                    \mathbf 1^\top\lambda=1\}.                      \qquad (3)
```

Indeed $`Z^\circ`$ is the convex hull of the columns of $A$ by polarity, and $`w\in P^\circ`$ exactly when $`T^\top w\in Z^\circ`$. The simplex bounds $`\lambda`$, and injectivity of $`T^\top`$ bounds $w$. The map giving the two equations has rank $`d+1`$. To obtain right sides $`(v,t)`$, take $`A\lambda_0=v`$, set $w=0$, and add $`(t-\mathbf1^\top\lambda_0)z`$ to $`\lambda_0`$. Strict feasibility at $`(z,0)`$ leaves the whole equation space as affine hull. Hence

```math
 d'=\dim Y=s+k-d-1,\qquad d+d'=s+r.                                 \qquad (4)
```

This coupling would be lost by choosing an extension dimension independently for each of $P$ and its polar.

### Counting the two images

Use [Dewez, Gillis and Glineur, Lemma 3.1](https://orbi.umons.ac.be/bitstream/20.500.12907/42335/1/53_A_geometric_lower_bound_on_the_extension_complexity_of_polytopes_based_on_the_f-vector.pdf#page=7) ([journal](https://doi.org/10.1016/j.dam.2020.09.028)) on both projections. A vertex of $P$ uses a vertex of $Z$. A facet of $`P^\circ`$ uses an $r$-face of $Y$ with $r$-dimensional image in that facet. To see the second claim, start with its full preimage. While the dimension exceeds $r$, move along a nonzero direction in the kernel of the projection inside the current affine hull. Every fiber touches the relative boundary by boundedness, so finitely many facets of this face cover its image. At least one has image of dimension $r$. Descend with that facet. Distinct original facets cannot use the same resulting face since their intersection has smaller dimension. Thus

```math
 J=f_{k-1}(P^\circ)\le f_r(Y),\qquad J\le f_0(Z).
```

By [McMullen's upper bound theorem](https://doi.org/10.1112/S0025579300002850) the dual cyclic comparator in dimension $h$ with $s$ facets gives the maximum face counts. Its vertex count is $`V(s,h)`$ by [Burton, v2, Theorem 2.3](https://arxiv.org/pdf/1004.2605v2#page=9). This expression is nondecreasing in $s$ by complementing lower indices. Each vertex of the simple comparator meets $`\binom hr`$ faces of dimension $r$, each containing at least $`r+1=k`$ vertices. This gives the first part of (2), including if fewer than $s$ rows give facets of $Y$. In dimension one use the two endpoints directly. Only the comparator needs simplicity.

Complement lower indices in $`V(s,h)`$. Each term $`\binom pq`$ satisfies $`2p+h\le2s`$, $`2q\le h`$. From the binomial expansion at $`1/2`$,

```math
 \binom pq\le (3/2)^p\,2^q,\qquad
 V(s,h)^2\le4(3/2)^{2s}(4/3)^h.
```

Multiply the squared primal and polar estimates and use (4). The common factor per row is $`(3/2)^4(4/3)=27/4`$, proving (2). This is strictly below $`\varphi^4=3\varphi+2`$. To deduce (1), use $`J_e\le J`$ and $`\log \binom{d'}r\le D\log(1+a/D)+O(D)`$. For example, bound the binomial by the sum through $D$ with upper index $`s+D`$, using $`(1+x)^{s+D}x^{-D}`$ at $`x=D/(s+D)`$.

## Consequence on one correlation wall

Take the positive hypothesis from [the wall estimate, (1)–(2)](../../reports/2026-12-30-060827-wall-cost.md#positive-inequality-cost) at `729aa48d4576ab3ba5e43497f0b6244b46152ebc`. For a single extension of $R$ with $b$ inequalities, suppose at some $e$ each witnessing edge cone is covered by at most $`2^u`$ active basis cones pulled back to prices. In particular $u=0$ for a simple bounded extension with its facet description. The [incidence proof](../merged-fan/incidence.md) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa` uses the [larger face count](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e` in the cited estimate.

On $`U_e`$ a unique projected winner lifts in $Q$ to a point or a whole segment parallel to $e$. Adding $e$ gives one edge of $R$. Its closed price cone lies in the closed target wall. Such cones cover by density and closure, since distinct projected vertices tie only on proper hyperplanes in $`W_e`$. Hence all ties are retained and there are at most $`2^u J_e`$ pieces. Apply the wall estimate to obtain

```math
 b\ge\Omega\left(D^2\,2^{-2(u+\log J_e)/D}\right)
 \ge\Omega\left(\frac{D^2}{1+a/D}\,2^{-2(\gamma a+u)/D}\right).       \qquad (5)
```

Equivalently, when $`a=O(D\log D)`$ and $`u=O(D)`$ the following budget tests hold.

| Negative inequalities allowed | Positive consequence |
|---|---|
| $`a=O(D)`$ | $`b=\Omega(D^2)`$ |
| $`a\le (4\gamma)^{-1}D\log D+O(D\log\log D)`$ | $`b\ge D^{3/2}/(\log D)^{O(1)}`$ |
| $`a\le (2\log\varphi)^{-1}D\log D+O(D)`$ | $`b=\Omega(D^{2-\gamma/\log\varphi}/\log D)`$, exponent $`1.007951\ldots`$ before the log |
| $`a\le (2\gamma)^{-1}D\log D-(1/\gamma+\epsilon)D\log\log D`$ for fixed $`\epsilon\gt0`$ | $`b=\Omega(D(\log D)^{1+2\gamma\epsilon})`$ |

The stretch coefficient increases from $`0.360105\ldots`$ to $`0.362991\ldots`$. The leading coefficient permitting a gain over $`D\log D`$ increases from $`0.720210\ldots`$ to $`0.725982\ldots`$ with the indicated lower-order allowance. These are sufficient thresholds, without a converse. Extra $`u=O(D\log\log D)`$ still permits the stretch conclusion at its displayed scale. The estimates count inequalities only. No inexpensive deletion of a common addition, comparison-gate charge, or bound for arbitrary positive basis multiplicity follows.

**Attribution and verification.** [Goucha, Gouveia and Silva, v2, Corollary 2.7](https://arxiv.org/pdf/1610.09868v2#page=6) give the golden-ratio asymptotic for vertex counting. Dewez, Gillis and Glineur already use polarity in Lemmas 3.13–3.14. Their displayed optimizations allow separate dimensions. The step here is imposing (4) on the two counts for the same lift. For example at $k=2$ this gives $`\log J\le\gamma s+O(\log s)`$ for any polygon shadow. These are deductions with priority and independent review open. [Balance.lean](Balance.lean) checks the equation-space dimension given surjectivity and a normalized null combination, the binomial estimate and the product of the two squared bounds. Convex geometry, face incidence, the cited theorems and asymptotic consequences remain hand arguments.
