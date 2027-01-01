# Factorially many actual correlation facets through every edge

**Candidate for [faces](../../../../../../OBLIGATIONS.md).** Let $`C_n`$ be the convex hull of the singles and distinct unordered pair products $`p(z)`$ of binary words, of dimension $`D=n(n+1)/2`$. For each prescribed edge $e$, and integers $`m\ge3`$, $`t\ge1`$, $`t+8m+3\le n`$, there are at least

```math
                         N=(m!)^t                                      \qquad (1)
```

distinct **facets of $`C_n`$ containing $e$**. Their traces on one common face are themselves distinct relative facets. That face is a join with $e$ and also lies in the earlier joining face at the prescribed edge. Each of these target facets remains a facet direction of $`R=C_n+Q`$ for every nonempty real polytope $Q$.

For $`m=\lfloor(n-3)/16\rfloor`$ and $`t=n-3-8m`$ this gives $`\log_2 N=\Omega(D\log D)`$ for all sufficiently large $n$. This order of the logarithm is sharp. For a binary polytope of full dimension $D$ choose $D$ affinely independent vertices of each facet. Their mean lies in its relative interior by positive coefficients and affine spanning. Distinct facets therefore have distinct sums of the chosen vertices, with at most $`(D+1)^D`$ possible sums. This counts actual facets even at a prescribed edge. A facet of a projection by itself would give only a face of the original body.

## Where the extra equalities come from

Work first on the base of the join, with at most $`n-2`$ bits. Use $m$ payload bits $`x_i`$, $t$ ordinary selector bits $`y_a`$, a switch $s$, and additional bits $`u_{ip}`$ at the following allowed positions, with all indices starting at one.

```math
             p\in P_i=\{1,2,3\}\cup
                   \big(\{i,i+1,i+2,i+3\}\cap [m]\big).
```

There are at most $`7m`$ additional bits. Treat missing entries as zero. Expose the base face $F$ where unused bits vanish and

```math
       s+\sum_a y_a=1,\qquad
       \sum_p u_{ip}=s\quad(1\le i\le m),\qquad
       \sum_i u_{ip}=s\quad(1\le p\le m).
```

The sum of squares of the residuals plus unused bits is nonnegative on binary words, is zero on the indicated words and is affine on the display after replacing bit squares by singles. Take its negative. In ordinary mode $a$ just $`y_a`$ is on among these mode coordinates. In auxiliary mode $`s=1`$ the matrix is a permutation matrix on the allowed positions. Each mode leaves the whole payload cube free.

Every triple of labels can occupy the first three positions in all six orders, with the remaining labels in increasing order. A remaining label $i$ then has position $`3+i-\#\{j\le i:j\text{ is in the triple}\}`$ in the allowed range. The positions of the remaining labels are fixed throughout the six choices.

## The price and its ties

Independently for each ordinary mode choose an order with position function $`\pi_a(i)`$. Read the position in the active mode by the linear form

```math
             d_i=\sum_a \pi_a(i)y_a+\sum_p p u_{ip}.
```

On $F$ consider the slack

```math
             H_\pi=\sum_i (2d_i-1)x_i-\left(\sum_i x_i\right)^2 .         \qquad (2)
```

All terms are available in the original display. The sum of the first $k$ positive odd numbers is $`k^2`$, and every other set of $k$ positions gives a larger sum. Hence (2) is nonnegative and vanishes in each mode on precisely the prefixes of its order, including empty and full. A singleton in second position has positive slack. Thus the zero face $`Z_\pi`$ is proper and the ordinary modes recover all $t$ orders.

## Codimension one in the full face

Take any affine function on the displayed coordinates vanishing on $`Z_\pi`$. Write its value on the base words as a multilinear quadratic in the raw bits. With mode vector $`v=(s,y,u)`$ and unused bits fixed, this has the form

```math
        f(v,x)=A(v)+\sum_i L_i(v)x_i+\sum_{i\lt j}c_{ij}x_ix_j ,
```

where each $`L_i`$ is affine and the symmetric off-diagonal coefficients $`c_{ij}`$ are independent of the mode. The empty prefix makes $A$ zero at each legal mode. Subtract the value immediately before adding $i$ from the value just after adding it. Since both prefixes are tight,

```math
                     L_i(v)+\sum_{j\text{ before }i}c_{ij}=0.             \qquad (3)
```

Take three distinct labels $`i,j,k`$. In the six auxiliary modes with these three first, sum (3) with the signs of their orders relative to $`(i,j,k)`$. Every coordinate of $v$ has zero alternating sum. Indeed, apart from constants, each is the indicator that one label has a given position, with one even and one odd completion. This kills $`L_i(v)`$. The predecessor terms are

| Order | Sign | Predecessor sum at $i$ |
|---|---|---|
| $ijk$ | $+1$ | $0$ |
| $ikj$ | $-1$ | $0$ |
| $jik$ | $-1$ | $`c_{ij}`$ |
| $jki$ | $+1$ | $`c_{ij}+c_{ik}`$ |
| $kij$ | $+1$ | $`c_{ik}`$ |
| $kji$ | $-1$ | $`c_{ij}+c_{ik}`$ |

Thus $`c_{ik}-c_{ij}=0`$. All incident coefficients agree at every label. Symmetry on the complete graph gives one common value $c$. The off-diagonal payload coefficient of (2) is $-2$, so $`f+(c/2)H_\pi`$ is affine in $x$ in every legal mode. It vanishes at the entire chain there. Consecutive differences are the coordinate unit vectors, so the affine restriction is identically zero. This holds in every mode and hence on all of $F$.

Consequently the space of affine readings on $F$ vanishing on $`Z_\pi`$ is one dimensional, spanned by (2). This space has dimension $`\dim F-\dim Z_\pi`$ by affine linear algebra. Thus $`Z_\pi`$ is a facet of $F$. In particular no unknown dimension of the mode display or independence of its quadratic coordinates has been assumed.

## Extension at the prescribed edge

Use the [published edge normalization](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md) as in [the earlier MICRO note](../cv-micro/shallow.md#the-family-of-prices) at `818a7b2b4290e21e407b4fead4c8ea82230b19ee`. For completeness, permutations and complements put the endpoints at $`(1,0,a),(0,1,b)`$ on bits $`(s_1,s_2,z)`$ if there are at least two differing bits. For a single differing bit $j$, first replace each other bit by its XOR with bit $j$. This is an affine automorphism of the display. The product of two replaced bits is $`x_i x_l+x_j-x_i x_j-x_l x_j`$ and their individual products with $`x_j`$ are $`x_j-x_i x_j`$. The transformation is involutive on a spanning set. Use the linear part on common summands, so translations occur only once in the sum.

With $`d_H`$ denoting Hamming distance, the linear part of

```math
             -s_1s_2-s_1d_H(z,a)-s_2d_H(z,b)
```

is a joining price $`w_0`$ with winning words precisely the two endpoints and all words on the base $`s_1=s_2=0`$. These form the join of $e$ and $`C_{n-2}`$ because the endpoint directions from any base point are independent modulo the base direction space by the two leading singles. An affine score on the base extends to value zero on both endpoints using $`1-s_1-s_2`$ for the constant and $`p(z)-s_1p(a)-s_2p(b)`$ for the base coordinates.

Thus $`F'=e*F`$ is a face of the joining face $`C_0=C_n^{w_0}`$ and $`Z'_\pi=e*Z_\pi`$ is a relative facet of $`F'`$. Here the star denotes the join. For any nested polytope faces $`Z'\subset F'\subseteq P`$ with $Z'$ a facet of $F'$, some facet of $P$ cuts $F'$ exactly in $Z'$. Indeed $Z'$ is the intersection of the facets of $P$ containing it. At least one omits part of $F'$, and its intersection cannot lie strictly between a facet and the whole face. Apply this first in $`C_0`$ and then in $`C_n`$. Every choice of extensions retains $e$, and different traces give distinct facets. This proves (1).

If $u$ exposes such a facet of $`C_n`$, then $`R^u=C_n^u+Q^u`$ contains its translate and lies in a proper hyperplane, so it is a facet. Similarly, at $`w_0+\epsilon u`$ for sufficiently small $`\epsilon\gt0`$ the target tie is the corresponding relative facet of $`C_0`$. Such prices can be arbitrarily near $`w_0`$ on the closed edge wall. An ambient facet normal itself need not be near $`w_0`$. For the positive joining face $`R_0=R^{w_0}`$ the refined face may have higher codimension. One can take a facet of $`R_0`$ above it that still cuts the same target facet. Indeed addition gives the full preimage of the refined face on $`C_0\times Q^{w_0}`$ as the product of the two exposed faces. If every containing facet retained the entire target factor, intersecting their product preimages would do so too. A proper containing target face must be the stated relative facet. This last assertion uses only the sum identity with all ties.

## Comparison

The [precedent on one projected height](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/count-prior/prior.md#exactly-where-independence-enters) at `73f31f4dfa139370a07ddc454445ca644e714b5d` already gives the orders and the odd coefficients. Its projection forgets the individual payload products. For just the ordinary modes in the unprojected face, arbitrary $`c_{ij}`$ could be canceled in (3) by choosing $`L_i`$ independently per selector. The additional legal permutation modes and the six-term relation force the single common value. That is the step used here to pass from the projected count to actual facets. Compare also the [weighted facet family](../cv-translate/weighted.md) at `c726b73d0f77bfc00c22ff65771cd740a21dffe6`.

The prefix equality itself is classical. See [Xu, Adams and Gupte v2, Theorem 5.1 and Corollary 5.3](https://arxiv.org/pdf/2012.06394v2#page=18), and [Castillo and Ferroni v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) for a binary construction on a different hull. [Pashkovich v3, p. 3](https://arxiv.org/pdf/0912.3446v3#page=3) counts prefix faces of the cardinality indicating polytope. The present argument is self-contained. It concerns the prescribed full binary moment hull at each edge and is pending independent review. Priority remains open.
