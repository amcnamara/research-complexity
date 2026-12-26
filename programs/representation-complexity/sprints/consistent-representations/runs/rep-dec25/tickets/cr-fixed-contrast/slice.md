# A rank loss inside the finite pairing

COINS · `rep-dec25/cr-fixed-contrast` · [simulation](../../../../../../OBLIGATIONS.md) · 26 December 2026 UTC · candidate adverse test

The [exact conversion (19)](pairing.md#an-exact-real-pairing) at `2b79aaa040d262ea0588748aacb0068efee40896` uses logarithmically many truncated powers together. The following full binary sources force $`2^{\Omega(\log^2 n)}`$ edges **on every tree** for a separate nonnegative summand of (19). This applies even after all marks are summed out. Thus changing the rank calculation in (20) alone cannot make that construction polynomial.

The source has immediate polynomial squares. The obstruction concerns the displayed decomposition with its separate summands. It leaves open a change of decomposition or recombination before compiling.

## One common source

Use an integer $b$ tending to infinity and $`n=2^{2b-1}`$. The threshold of [the pairing](pairing.md#truncation-with-complex-exponents) is exactly $`K=2b`$. In a complete tree on $n$ bits take one complete subtree of height $b$ with $`2^b`$ leaves. All exterior internal tables have entry one with trivial bond. The other leaf tables are one and maintain scope. Write $`u=2^{b-1}`$. On the $u$ leaves in each half of the active block put a bounded-degree bipartite multigraph. Take $`d=4096`$ perfect matchings across the halves, requiring that any two opposite sets of at least $`u/4`$ vertices have at least $`du/32`$ edges between them. The [permutation tail estimate](packed.md#forcing-separated-bit-pairs) at `1e77a5fbd16fa726bb6acefba8a6f4a3b032faae` gives this because the mean is at least $`du/16`$ and $`d/128\gt\ln 4`$. Use $`E=du`$ edge occurrences and $`S=\sum_{ij}\sigma_i\sigma_j`$, with $`\sigma_i=(-1)^{x_i}`$ and each occurrence counted.

Give each occurrence $e$ a distinct Walsh character $`f_e`$ with its first frequency bit one on a uniform binary label of dimension the next power of two at least $2E$. There are enough choices. The signs are orthonormal with mean zero and can all be set simultaneously to either sign by choosing label zero or the first basis vector. Let a leaf deterministically choose the label giving its spin on all channels. Use uniform laws on hidden edges between active internal vertices. These averages can be implemented by constant divisions at nonroot internal tables.

For each active internal vertex $v$ let $`I_v`$ be the edge occurrences with at least one endpoint below it. Put $`q_v=|I_v|`$, which depends only on the level by regularity. Away from the block root each such edge has exactly one relevant child label $`j_e`$. With outgoing label $i$, define

```math
T_v=\frac{1}{q_v}\sum_{e\in I_v}f_e(i)f_e(j_e).
```

At the block root use $`T_v=E^{-1}\sum_e f_e(l) f_e(r)`$ on the two child labels. Use the positive local entries $`1+\delta(1+T_v)/2`$ before any constant divisions, with $`\delta=2^{-32}`$. Both extrema $`T_v=\pm1`$ occur, so the normalization in [the power construction](power.md#normalize-and-introduce-marks) gives exactly $`H_v=(1+T_v)/2`$. All hidden bond sizes are $`O(\sqrt n)`$ and every active internal table has fixed ratio $`1+\delta`$. Inactive vertices have $`H_v=0`$. The extracted scale $L$ is one by the uniform edge conventions.

Write $V$ for the active internal sites and $`P_e`$ for the internal path between the endpoints of $e$, of size $`2b-1=K-1`$. By character orthogonality the normalized source with marks is

```math
Z(y,x)=\prod_{v\in V}(1+y_v/2)+
\sum_{e=ij}\sigma_i\sigma_j
\prod_{v\in P_e}\frac{y_v}{2q_v}\,
\prod_{v\in V\setminus P_e}(1+y_v/2). \qquad (21)
```

Indeed a term using a character must propagate to the block root since its outgoing mean is zero. The root picks one edge and forces the same character down both paths. After uniform substitution the result has form $`a+cS`$ with $`c\gt0`$ independent of the edge by symmetry of the complete tree and the level counts. Here $`a-cE\gt0`$ by evaluating at opposite constant spins on the two halves. Use the constant square $`a-cE`$ and the squares $`c(1+\sigma_i\sigma_j)^2/2`$ to get cheap exact squares on any tree. All these amplitudes are sums of at most two products of singletons.

## What a truncation reads

For any complex $`0\lt |p|\le1`$, the evaluated truncation has form

```math
A_p=\alpha_p+\beta_p S,\qquad \alpha_p\beta_p\ne0. \qquad (22)
```

To prove this, expand the fractional power about the spin-independent first product in (21). Each spin occurrence inserts the whole path, including the block root. Two such occurrences share that root, hence already give a connected component of degree at least $`2(K-1)`$. They are discarded. With a single occurrence, all additional marks on the path or adjacent to the path are forbidden because it has degree $`K-1`$. Therefore the constant $`\alpha_p`$ is the truncation of the first product to power $p$. The slope for edge $e$ is

```math
p\prod_{v\in P_e}\frac{\delta}{2q_v}
\ \cdot\space
A_p^{\rm out}(e),
```

where the final factor is the same truncation for the background product on vertices outside the closed neighborhood of $`P_e`$. The remaining graph and all weights are isomorphic for every pair of endpoints in opposite halves. This proves the common slope. The background factors, on the full set or the remaining set, are nonzero. In either case set the omitted site functions to zero. Multiply its two truncations of exponents $`p,-p`$. By [the balanced coefficient estimate (17)](pairing.md#truncation-with-complex-exponents) and the component threshold, the product is within $`1/2`$ of one. To see this directly, bound the sum of absolute nonconstant coefficients after substitution by

```math
\sum_{q\ge1}\left((n-1)\sum_{j\ge K}10^{j-1}2^{-22j}\right)^q\lt1/2
```

as in [the connected count](local.md#separate-coefficients-from-evaluation). This argument also covers complex $p$. It proves (22) with the specified fixed contrast.

## A separate large summand of the actual formula

Use $`h=128K`$ from the split quadrature. At the node obtained by rounding $`1/2`$ on the positive real axis, take all $h$ positive real dyadic entries for the first group. This is the direct grid choice in (18). The second group uses the negative reals and conjugate imaginary pairs. The node itself is positive real. Both products are real polynomials in $S$ with nonzero leading coefficients by (22) and conjugation. Thus in their real coordinate $i$, the two weighted entries $`a_i,b_i`$ have degrees $`h,3h`$, respectively.

Let $q$ be the largest degree among all nonzero real $`a_j`$ as polynomials in $S$. Then $`h\le q\le4h`$ and $`\lVert a\rVert^2`$ has degree $2q$ by positivity of the leading sum of squares. Since $Z$ has degree one, in the diagonal plus summand of [equation (19)](pairing.md#an-exact-real-pairing)

```math
(1+J R_{ii})(2a_i)^2
=4a_i^2\left(1+J\left((Z+\lVert a\rVert^2)b_i^2-2a_i b_i\right)\right)
```

the leading contribution is unique by degree. Its degree is $`s=8h+2q=\Theta(\log n)`$ and the leading coefficient is nonzero. The following argument shows that this ordinary polynomial degree still forces large matrix rank after evaluation on the Boolean cube.

## A cut on every candidate tree

Balance the $2u$ active spins by the same descent as in [the crossed-word proof](packed.md#a-common-distribution-and-many-crossed-words). Both colors have at least a third of the active spins. The half with more of the first color has at least $`u/3`$ of them, and the opposite half has at least $`u/3`$ of the second color. Thus there are $`\Omega(u)`$ crossing edges. Greedily keep one and discard every edge incident to either endpoint or a neighbor of it, losing at most $`2(d+1)d`$ occurrences per choice. This gives an induced crossing matching of length $`v=\Omega(u)`$ in the underlying simple graph. Pin the other spins to one. The score has become

```math
S=c_0+\sum_{j=1}^v(\ell_j X_j+r_j Y_j+w_j X_jY_j)
```

on opposite sides, where the positive $`w_j`$ are multiplicities.

Consider **any** polynomial in $S$ of degree $`s=\Theta(\log n)`$ and leading coefficient $`c_s\ne0`$. Change row and column bases independently to Boolean characters, which preserves matrix rank. In the slice indexed by $s$-element subsets on both sides, a term must supply $2s$ different spins. Only the highest power can do so, choosing $s$ distinct matched products. Thus this slice is diagonal with entries $`c_s s!\prod_{j\in U}w_j`$ for subsets $U$ of size $s$, in normalized Fourier coefficients. Its rank is

```math
\binom{v}{s}\ge(v/s)^s=2^{\Omega(\log^2 n)} .
```

Pinning did not increase rank. Any scalar smooth structured circuit on that tree needs at least the rank minus one in edges by the [cut argument](../cr-growing-bond/exchange.md#cuts-for-separately-redesigned-terms) at `bb504844f4f389c0259e0e1f80998c47338f0705`. This applies to the expanded list for this one nonnegative part, even allowing sharing, since one can retain just those final outputs and sum them. It also applies to the raw $`a_i`$. It gives no such bound on the combined sum, which simplifies to $Z$ up to its constant factor.

## Scope and checks

This identifies a tight loss for the particular quadrature, truncation threshold and separation of summands in (19). Direct square compilation of (21) avoids it. A useful replacement would have to avoid simultaneously realizing these high powers, for example by changing the pairing or combining its terms before compilation. This test does not address every possible pairing.

[The exact small test](slice.py) checks all 16 words on a complete four-leaf block with every bipartite edge, using uniform Walsh labels and a larger contrast for arithmetic visibility. It then checks every entry of the specified Fourier slices on six matched pairs, with unequal weights and linear perturbations. Degrees one through four give ranks 6, 15, 20 and 15. Run `python3 -B -Werror` on the file. The general power and cut arguments are hand proofs. The Lean coverage for the decomposition itself is specified in [the pairing record](pairing.md#verification-and-comparison).
