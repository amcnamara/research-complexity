# Permutation orders for almost every pair of groups

BITS · [Signed work](../../../../../../OBLIGATIONS.md) · [Reflection bound](reflection.md) · Author candidate

## Statement for review

Let $`C_n`$ be the convex hull of the singles and all unordered pair products of $n$ binary labels, $`D=n(n+1)/2`$. Fix $`0\lt\gamma\le1`$. A single deterministic acyclic circuit of signed real affine gates with biases and physical binary maxima approximates the scalar support of $`C_n`$, possibly plus any convex function, to absolute error one on all integer prices of infinity norm at most $`\lfloor n^\gamma\rfloor`$. Allow unrestricted reuse, depth, bypass wires and redesign. Then its number $`G_n`$ of physical binary maxima satisfies

```math
\liminf_{n\to\infty}\frac{G_n}{n^2\log_2 n}\ \ge\ \frac{\gamma}{2}. \qquad (1)
```

Thus even **radius $n$** gives leading constant $`1/2`$. The same probes force at least $`(1/2-o(1))n^2\log_2 n`$ inequalities in every ordinary real lift of $`C_n+Q`$ for any nonempty polytope $Q$, with equations free. This lift conclusion uses exact Minkowski addition. Both claims concern size. Neither excludes polynomial size.

**Idea.** For one pair of groups the first selects one label and the second supplies a prefix of an order chosen by that label. Encode a different order for every label and every later group, simultaneously. A few extra binary coordinates allow each group to play either role on different maximizers of the *same* price. In particular no summation of separate circuit executions is involved.

## Parameters and coordinates

Take integers $`k\ge2`$, $`h\ge1`$ and a positive multiple $r$ of 16. Set $`m=hr`$. Use $`k(m+4r)\le n`$ bits and price any others at zero. In each group $i$ take

* $m$ data bits $`x_{ia}`$ with count $`a_i`$,
* $r$ code bits $`z_i`$,
* three disjoint banks of $r$ bits each, with mean values $`s_i,p_i,u_i`$ marking the selector, payload and an auxiliary constant, respectively.

Fix $m$ distinct balanced binary words $`v_a`$ of length $r$ at pairwise Hamming distance at least $`r/4`$. We require parameters for which these exist. Indeed take words of length $`l=r/2`$ and append their complements. Greedily keeping words at distance at least $`l/4`$ before appending gives at least $`2^l/(3^{l/4}(4/3)^l)`$ words. Each deleted ball has at most the denominator by weighting terms of the binomial expansion of $`(1+1/3)^l`$. This suffices for the asymptotic choice below. Put $`c_a=2v_a-\mathbf 1`$, so that for binary $z$

```math
c_a\cdot z=r/2-\mathrm{dist}(v_a,z).
```

Independently for every $`i\lt j`$ and every $a$ choose a permutation of the $m$ positions in group $j$. Write $`\rho_{iajb}`$ for the rank of position $b$ in that order. Use each such rank in exactly one cross coefficient. Define

```math
\begin{aligned}
S&=\sum_i s_i,\quad T=\sum_i p_i,\quad L=32hm,\quad P=128m^3,\\[0pt]
F&=\sum_i \big(a_i^2-ma_i+mp_i a_i\big)
-\sum_{i\lt j}\sum_{a,b}(2\rho_{iajb}-1)x_{ia}x_{jb},\\[0pt]
B&=L\sum_{i,a} x_{ia}\big(c_a\cdot z_i-(7r/16)s_i\big)
-2Lm\sum_i (u_i-s_i)|z_i|,\\[0pt]
J&=P\left[\sum_i u_i^2+2\sum_i(s_i^2+p_i^2)-S^2-T^2-\sum_{i\ge j}s_i p_j\right] .
\end{aligned} \qquad (2)
```

Here $`|z_i|`$ counts ones. Expand $`3(F+B+J)`$ into singles and unordered pairs, replacing the square of each bit by the bit. This defines one integral price $`w_\rho`$ with no unpriced constant.

**Accounting.** Before the factor three the single and pair entries from each squared count in $J$ have net magnitude at most $`2P/r^2=256mh^2`$. Within each bank the net sign is positive. The selector-payload cross entries are $`-P/r^2`$ when present. Terms of $B$ on data-code, data-selector and code-bank pairs have magnitudes $L$, $`7L/16`$ and $`2Lm/r`$ respectively. In $F$ the magnitudes on data singles, within-group pairs, data-payload and cross-group pairs are $`m-1,2,h`$ and at most $`2m-1`$. These types do not overlap across $`F,B,J`$. All are integral. Ordered reflections $`2w_\rho-w_{\rho'}`$ change only the last type, to magnitude at most $`4m`$. Thus every actual test has radius at most $`768mh^2`$. These are ordinary $D$-coordinate prices with $`O(\log n)`$ bits per coordinate. The chart consists of constants and one affine term per rank, with $`O(D)`$ entries and no new maxima. No coefficient or arithmetic precision inside the proposed circuit is charged.

## All maximizers at a center

Divide by three throughout this step. Each bank mean separately has a strictly convex quadratic with positive square coefficient $P$ when all other variables are fixed. A maximizing mean must therefore be zero or one. Keeping every other bit fixed, changing $`u_i`$ from zero to one gains at least $`P-2Lmr=64m^3`$. Thus all $`u_i=1`$. At $`s_i=0`$ each active code bit loses at least $`2Lm-Lm\gt 0`$ from $B$, so $`z_i=0`$.

At these endpoints put

```math
A=(S-1)^2+(T-1)^2+\sum_{i\ge j}s_i p_j.
```

Then $`J=P(k+2-A)`$. An invalid choice has $`A\ge1`$. Since every cross penalty is nonpositive, $`F\le m^2T`$. Also $`B\le Lmr S=32m^3 S`$. The integer counts obey $`S+T\le 2+A\le3A`$ on invalid choices, whence $`F+B\le96m^3 A\lt PA`$. These choices cannot reach even $`P(k+2)`$.

For $`A=0`$ there is just one selector $i$ and one payload $j$, with $`i\lt j`$. For $`q=a_i`$ selected labels the code contribution in group $i$ is

```math
L\left(qr/16-\sum_{a:x_{ia}=1}\mathrm{dist}(v_a,z_i)\right).
```

If $`q\ge2`$, each pair of selected words has distance at least $`r/4`$. Sum the triangle inequalities through $`z_i`$ over these pairs. Each individual distance occurs $`q-1`$ times, so the sum is at least $`qr/8`$. Thus $`B\le0`$ for $`q\ge2`$, and $`B=0`$ for $`q=0`$. In either case $`F+B\le m^2`$.

For $`q=1`$ with label $a$, the best code is exactly $`v_a`$, giving $`B=Lr/16=2m^2`$. The selector contributes $`1-m`$ in $F$. The payload contributes $`a_j^2`$, but pays at least $`a_j^2`$ on cross pairs with the selector since the first $`a_j`$ odd integers have that sum. Equality holds precisely on a prefix of the chosen row, including length zero and length $m$. All other groups have $`a_g^2-ma_g\le0`$, and any additional nonempty group pays a strictly positive cross penalty to the selector. Hence the optimum above $`P(k+2)`$ is

```math
V=2m^2+1-m>m^2.
```

All ties, apart from free padded bits, are exactly the stated selector, code and prefix choices with the other data and other codes zero. In particular the support at every center is $`3(P(k+2)+V)`$.

## Separating two centers

Take any ordered pair of distinct arrays $`\rho,\rho'`$. Some row of $`\rho`$ has a prefix set absent at that length in $`\rho'`$, because nested prefix sets determine the order. Choose the winning binary word for this prefix and this pair of groups. At $`w_{\rho'}`$ its score drops by at least six, since replacing the smallest odd ranks costs at least two before tripling. Evaluating the very same word at $`2w_\rho-w_{\rho'}`$ shows the support there exceeds the common center value by at least six. This is strictly greater than the four units that endpoint and midpoint errors can hide. It also witnesses different exposed faces.

Write $`M=\binom{k}{2}m`$. We have $`(m!)^M`$ centers in the rank chart of dimension $`d=Mm`$, with $`R=m`$ in [the reflection lemma](reflection.md). That proof treats arbitrary real biases, repeated gates and all lower-dimensional restrictions. It uses no optimization witness from the circuit. With $`G=O(n^2\log n)`$ it gives

```math
G\ge M\log_2(m!)-O(n^2\log\log(4n)). \qquad (3)
```

Larger budgets already suffice. For each fixed $`\gamma`$ take $`h=\lceil\log_2 n\rceil`$, $`r=16\lfloor n^\gamma/(16\cdot768h^3)\rfloor`$ and $`k=\lfloor n/((h+4)r)\rfloor`$ for sufficiently large $n$. Then $`r/\log n\to\infty`$, the code exists, $`k\to\infty`$, $`km/n\to1`$, $`768mh^2\le n^\gamma`$ and $`\log m/\log n\to\gamma`$. Thus $`d/n^2\to1/2`$. Integral comparison gives $`\log_2(m!)=m\log_2 m-O(m)`$, proving (1). Polynomially many independently priced simultaneous copies satisfy the same leading bound per copy by taking the product of the centers, as in [the single split](reflection.md#single-split-at-quadratic-radius). The logarithmic overhead per dimension still uses $`\log\log(4n)`$ up to a constant depending on the polynomial.

**Exact positive lift.** For $`\gamma=1`$ the distinct faces survive adding any $Q$. If two sum faces agree, add any maximizer of $Q$ at the first price to each maximizer of $`C_n`$ there. Equality at the second price requires both terms to maximize there. Reverse the prices for the other inclusion. An affine lift of the sum pulls distinct nonempty exposed faces back to distinct nonempty faces, since every point has a preimage. In a polyhedron with $b$ inequalities a nonempty exposed face is determined by the subset tight at a relative interior point, even with free equations and unbounded fibers. Indeed all those inequalities are tight on the face, and any feasible point satisfying them can be reflected a sufficiently small distance through that relative interior point while maintaining feasibility. Extremality of the objective forces that point into the face. Thus $`2^b\ge(m!)^M`$. This consequence uses no reflection count for circuits.

## Limits and attribution

This combines the [earlier ordered prefixes](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` with the [finite-price question](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/grid.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3`. The change is that group roles vary **inside a single tied face**, reusing almost every data pair for a separate rank. The comparison cost uses the new [reflection estimate](reflection.md). A separate price for each split, even if each split can expose many orders, would not justify multiplying their counts. The result changes a leading constant and precision regime. It stays at order $`D\log D`$ and does not price the use of a fixed physical maximum across different restrictions beyond that scale. No independent verdict or priority claim.

**Concurrent work.** The [launch report](../../reports/2026-12-30-045327-startup.md) at `a87172cab578d9420cabbd9796f929329804ba3e` already gives the same grouping count, exact positive-lift consequence and all-real leading constant. Credit these once. Its binary count penalties describe a fixed face. Its proof does not require restricting its exposing and testing prices to the integer box of radius $n$. Here the extra conclusions are the bounded coefficients of the actual center and reflection prices and the finite absolute-error work bound. For the same reason its cardinality and sorting control still applies to the pattern of data ties here. In particular this pattern alone cannot supply a superlinear factor over the counting scale.
