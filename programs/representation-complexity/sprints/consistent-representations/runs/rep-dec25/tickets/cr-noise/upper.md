# One chronological amplitude for slow vanishing noise

RANK · `cr-noise` · 26 December 2026 UTC · Candidate hand proof for fixed stationary processes. The phase comparison uses the earlier checked stationary-noise argument. The mixture and width deduction await independent review.

## Uniformity in the observation rate

Fix a stationary source over a finite alphabet of size $q$ and assume the full Hankel table $`[P(uv)]_{u,v}`$, indexed by finite words including the empty word, has finite real rank $r$. This includes every fixed finite-dimensional stationary instrument by factoring through its real space of Hermitian matrices. In particular dimension $D$ gives $`r\le D^2`$. Let $`P_{\tau,N}`$ be its length-$`N`$ law after replacing each symbol independently by a uniform one with probability $`0\lt\tau\le1`$.

For fixed source there are constants $C,B$ independent of $N$, $`\tau`$ and $`0\lt\delta\lt1`$ such that a single normalized **real scalar** amplitude in chronological order has whole-word TV at most $`\delta`$ from $`P_{\tau,N}`$ after squaring, with width

```math
 W\le C\left(\tau^{-1}\log(2N/\delta)\right)^B .
 \qquad (1)
```

No latent label or local index is discarded in the amplitude. Cores may depend on position, law, channel and horizon. No bound on computation or precision is claimed. In particular inverse-polylogarithmic noise or larger always permits polylogarithmic width at fixed positive tolerance. This quantifier is **per fixed law**, since constants can depend on a mixing length. A memoryless channel on the same alphabet with minimum entry $`w\gt0`$ works with $`\tau/q`$ replaced by $w$ below.

The [finite-dependence proof](../../../../../../../../metrics/information-dec20b/j20-rank-output-noise.md) at `a51ef6eb944dafb7571bd09e65479397359d436e` already gives this conclusion with an explicit exponent when skipping a fixed number of observations separates past and future. For general fixed stationary finite rank, the [exact hidden Markov simulation](../../../../../../../../metrics/information-dec20b/j20-rank-stationary-noise.md) at `33356a11e38031388524150f1228925573037241` and [independent check](../../../../../../../../metrics/information-dec20b/j20-check-stationary-noise.md) at `49385012028e1b064ff4faa53e7d2ffecc52b561` bound the number of classical states polynomially in $`1/\tau`$. Composing that state count directly with the [nonnegative cut construction](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md) would put the growing state count in the exponent. We retain the original rank and approximate the root of the **sum over phases**.

## Phase-wise bridge

We recall the finite-dimensional argument to specify precisely where the constants come from. The two-sided stationary extension has a remote future tail with at most $r$ atoms, using completed sigma fields. Across each cut the bilinear pairing of past and future functions has rank at most $r$, first on cylinder functions by the Hankel hypothesis, then on square-integrable functions by approximation and continuity of minors. If there were $`r+1`$ disjoint tail events of positive probability, approximate their indicators by finite cylinders in mean absolute error less than their respective masses divided by $`2(r+1)`$. Take the cut after these approximants. The original indicators are future tests. The pairing matrix is strictly row diagonally dominant, a contradiction. Successive splitting therefore stops with at most $r$ atoms covering the space modulo null sets.

Write $a$ for their count. The shift permutes the atoms. Block by a common period $p$ to fix each atom, and condition on a single atom. In the resulting stationary blocked law, rank at an aligned split stays at most $r$ because the atom indicator divided by its probability can be included in the future test. The blocked future tail is trivial. An event in it, extended by zero off the atom, belongs to the original future at all aligned cuts and these cuts are cofinal. Hence correlations of fixed cylinders separated by a growing number of blocks tend to zero. Indeed the orthogonal projections of a centered cylinder onto the decreasing future subspaces converge in mean square to zero by the nested projection identity.

In this conditional law let $K$ be the closed convex hull of conditional clean future rows after all positive finite block pasts, $`\pi`$ the unconditional future row, $T$ the update forgetting one block and $`\preceq`$ the order of the cone over $K$. Coordinates are the probabilities of finite future block prefixes. The rows have dimension at most $r$ in linear span, and finitely many word coordinates separate that span. Thus $K$ is compact and $`\pi`$ is relatively interior, since at each past length it is a strictly positive barycenter of all reached rows. Every supporting functional at $`\pi`$ is consequently constant. By cylinder mixing $`T^n x\to\pi`$ on a finite affine basis of reached rows, uniformly on $K$ by bounded affine coordinates. Choose one fixed $n$ large enough on every atom that

```math
 \tfrac12\pi\preceq T^n x\preceq\tfrac32\pi,\qquad x\in K.
```

Indeed both $`\pi\pm2(T^n x-\pi)`$ then belong to $K$. Let $`g=pn`$. Observing any string $y$ of $g$ noisy symbols yields an unnormalized update $`F_y`$ from $K$ satisfying

```math
 c\pi\preceq F_y x\preceq\tfrac32\pi,\qquad
 c=\tfrac12(\tau/q)^g.
 \qquad (2)
```

Each clean word update is in the cone, summing to $`T^n x`$, and its channel coefficient lies in $`[(\tau/q)^g,1]`$. This argument fixes $g$ **before** choosing a noise level.

Use a cut at a multiple of $g$ with at least $g$ remaining sites. Write the word as $uyv$ with $y$ length $g$. In atom $i$ let $`P_i`$ be the noisy law, $`\mu_i(u)`$ its prefix marginal and $`\nu_i(v)`$ its suffix marginal after the bridge. These are positive. The clean predictive row given the noisy prefix within the atom belongs to $K$ by convex mixing. Test (2) with the probability of $v$ after noise, a nonnegative functional on the cone. Final partial blocks may be marginalized. By blocked stationarity this yields

```math
 c\le\frac{P_i(uyv)}{\mu_i(u)\nu_i(v)}\le 3/2 .
 \qquad (3)
```

Each matrix $`[P_i(uyv)]_{u,yv}`$ has ordinary rank at most $r$, since observation channels on either side act locally. The ratio in (3) need not be bounded below for the unconditional process. For example choose a fair initial phase in a deterministic alternating sequence. With flip probability $`1/8`$ take a ten-bit prefix typical of one phase and a ten-bit suffix typical of the other, separated by two unobserved bits. The joint probability divided by the two marginals is $`4ab/(a+b)^2`$ for $`a=(7/8)^{10}, b=(1/8)^{10}`$, below $`1.5\cdot10^{-8}`$. It tends to zero with increasing segment lengths even at fixed noise.

## A single root matrix for the mixed law

Let $`w_i`$ be the phase probabilities, $`\mu=\sum_i w_i\mu_i`$, $`b_i(u)=w_i\mu_i(u)/\mu(u)`$. Set $`\theta=\delta^2/(16aN)`$. At each prefix drop the terms with $`b_i(u)\lt\theta`$ from $`P_{\tau,N}=\sum_i w_i P_i`$, obtaining a subprobability table $F$. Its missing mass is at most $`a\theta`$, hence its root differs from the original root by at most $`\delta/(4\sqrt N)`$ in Frobenius norm. This deletion is just for approximating this cut.

Round each surviving $`b_i`$ down to the nearest power of two $`d_i`$, with zero for dropped terms. Group prefixes by the tuple of rounded values. There are at most $`(2+\lceil\log_2(1/\theta)\rceil)^a`$ groups. At least one term survives in each. Within a group let $`\nu_*=\sum_i d_i\nu_i`$, of mass at most one. From $`d_i\le b_i\lt 2d_i`$ on surviving terms and (3),

```math
 c\le Y_{u,yv}=\frac{F(uyv)}{\mu(u)\nu_*(v)}\le3.
 \qquad (4)
```

The rank of $Y$ within the group is at most $`ar`$, since the retained set is common and the denominator uses only row and column scalings. Rounding chooses a denominator. It does not replace the actual retained weights in the numerator.

Approximate $`\sqrt{x}`$ on $`[c,3]`$ to accuracy $`6e^{-2L\sqrt{c/3}}`$ by a polynomial of degree at most $L$. To recall the construction, set $`t=\sqrt{c/3}`$, $`z=(1-t)e^{i\varphi}/(1+t)`$ and $`x=3(1+t)^2 |1+z|^2/4`$. Truncate the binomial series of $`(1+z)^{1/2}`$ at degree $L$. Its positive-degree coefficients have absolute sum one, by the series of $`1-\sqrt{1-u}`$ as $`u\uparrow1`$. The tail has modulus at most $`|z|^{L+1}`$, both full and partial sums have magnitude at most two, and the full sum is bounded also by $`\sqrt{1+|z|}`$. The squared modulus of the truncation times $`\sqrt3(1+t)/2`$ is the desired polynomial, by pairing opposite Fourier modes. The error follows from $`(1+t)/2=1/(1+|z|)`$ and $`|z|\le e^{-2t}`$.

Use this polynomial entrywise in (4) with

```math
 L=\left\lceil\frac{\log(12\sqrt{Nq^g}/\delta)}{2\sqrt{c/3}}\right\rceil .
```

Multiply by $`\sqrt{\mu(u)\nu_*(v)}`$. Each group costs rank at most $`\binom{L+ar}{ar}`$ by expanding monomials in a row factor of $Y$. Sum over the disjoint row groups. The squared marginal scaling factors sum over the **whole** cut to at most $`q^g`$ because the groups partition the prefixes. Thus the total polynomial error is at most $`\delta/(2\sqrt N)`$. Including deleted mass, the entrywise root of the full noisy law has a Frobenius approximation within $`\delta/\sqrt N`$ of rank at most

```math
 R=(2+\lceil\log_2(1/\theta)\rceil)^a\binom{L+ar}{ar}.
 \qquad (5)
```

## One common witness

Obtain the same error at every other cut with rank at most $`q^g R`$. Move the previous aligned approximation up to $`g-1`$ sites to the right by reshaping its tensor. This preserves Frobenius error, and branching on the moved letters multiplies rank by at most $`q^g`$. For cuts with fewer than $g$ sites on either side, use the exact root with rank at most $`q^g`$.

The root aggregation uses the standard tensor-train error principle of [Oseledets, Theorem 2.2](https://doi.org/10.1137/090752286). Here is the nested projection argument used in the earlier finite-dependence proof. Let $`V_j`$ be the left column space of the approximant at cut $j$. Starting from the scalar space, let $`U_j`$ be the projection of $`V_j`$ onto $`U_{j-1}\otimes\mathbb R^q`$. Extend these spaces by all remaining coordinates. The extended $`U_j`$ are nested. The difference discarded at step $j$ is orthogonal to the extended $`V_j`$, because it is in the previous range and orthogonal to the projected space. Thus its share of the true root has squared norm at most $`\delta^2/N`$. These discarded pieces are mutually orthogonal. Projecting the unit root to the last range and normalizing gives an inner product of at least $`\sqrt{1-\delta^2}`$. Taking absolute values can only increase this overlap, so the squared law is within TV $`\delta`$ by Cauchy–Schwarz on the sum and difference of roots. Expanding nested orthonormal bases gives one chronological real amplitude of width $`q^g R`$. A singleton needs width one. This proves (1).

Run [phases.py](phases.py) via `python3.13 -B phases.py` with NumPy. On 32 noisy alternating and mixing chains the code checks bridge ranges, deletion, polynomial evaluation, projected spaces and final TV. It drops 704 small posterior entries in total. The opposite-phase ratio is checked with exact fractions. These finite diagnostics do not verify the tail decomposition or the existence assertion in general.
