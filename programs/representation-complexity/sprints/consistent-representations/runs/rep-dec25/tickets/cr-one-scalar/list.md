# Sharp list comparison at fixed positive error

RANK · `cr-one-scalar` · candidate hand proof · 26 December 2026 UTC

Take the [assigned survival sequence](response.md#scales-and-test), all fixed finite-alphabet stationary finite-dimensional quantum instruments, and a fixed list size $M$ of real chronological scalar trains. Charge the largest width over the cuts of each **same** term. Allow arbitrary polylogarithmic widths, including constants and exponents depending on the source, no local discarded coordinates and one normalization for the whole list. Precision and the choice of matrices before the word are free. Put

```math
 c_M=\mathbb E(1-\chi_M^2/M)_+=\frac{(M/2)^{M/2}e^{-M/2}}{\Gamma(1+M/2)}.
 \qquad (1)
```

For each of the following two restrictions separately, $c_M$ is the **sharp uniform asymptotic TV guarantee**. Every source admits a sequence with limsup at most $c_M$. For every $`\delta\lt c_M`$ one fixed source forces liminf above $`\delta`$ for every such sequence.

1. Use [the segment and Clifford construction](../cr-thinning/segments.md#removing-the-cluster-flags) on the supplied instrument, including a real linear terminal readout on each of polylogarithmically many lexicographic intervals. On the [hard family](windows.md#a-fixed-stationary-instrument) use the direct implementation with block size one, segments of $`\lceil B_0\log\log N\rceil`$ occupied sites and the other choices in [the test](segments.md#a-restriction-on-an-entire-family-of-readouts). The lower bound extends to arbitrary readouts passing the rank test there. It does not cover changing to a different source presentation that bypasses this test.
2. Redesign all amplitudes freely, requiring only the following **additional likelihood condition** on the output law. On positive target words $`R=Q/P`$ has $`\limsup_N\|R\|_{L^k(P)}\le C k^2`$ at every fixed positive integer $k$ for one finite $C$. The lower bound also applies under [the alternative growing-order condition](tails.md#a-necessary-tail-for-the-small-tv-in-the-question).

In both cases the least list size giving TV at most $`1/100`$ for every fixed instrument for all sufficiently large horizons is **3,183**, or 12 bits for the external label. The upper bound applies to the full ticket model allowing a list. The lower bound for a single scalar at this error still needs one of the stated restrictions.

## One draw meets both requirements

Let $P$ denote the target. The [previous construction](../cr-thinning/segments.md) at `99a02dc8820dca3b13242080d56408595ba9483e` gives a real vector of polylogarithmic width including terminal space with normalized norm law $B$ satisfying, simultaneously for all words,

```math
 B(w)\le (1+o(1))P(w),\qquad \mathrm{TV}(B,P)=o(1).
```

Indeed each relative Choi error is $`O(N^{-3})`$, there are at most $`2N`$ substitutions, and the discarded masks, whose mass tends to zero, contribute zero. The common normalization changes the upper factor by $`1+o(1)`$. This step is an input to the result here.

Use [the lexicographic construction](../cr-thinning/segments.md#one-normalization-and-the-price-of-a-scalar) with $`K=\lceil\log N\rceil`$ intervals at cumulative $B$-mass thresholds. Their masses $`q_i`$ obey $`\max q_i\le 1/K+\max_w B(w)=o(1)`$ by the mask bound $`\max_w P(w)\le (1-r_N)^N`$. Use independent standard real Gaussian rows divided by $`\sqrt M`$, with $M$ rows per interval. Let $Y$ be the unnormalized sum of squares, $`S=\sum Y`$ and $`A=\sum |Y-B|/2`$. At each word of positive $B$ the multiplier $`Y/B`$ has law $`\chi_M^2/M`$. At zero it contributes nothing. Thus

```math
 \mathbb E S=1,\qquad \mathbb E A=c_M,\qquad
 \mathrm{Var}(S)+\mathrm{Var}(A)\le \frac{5}{2M}\sum_i q_i^2=o(1).
```

Use Cauchy–Schwarz on covariances within each interval, the second moment $`2/M`$ of the centered multiplier, and independence across intervals. Also, eventually $`B\le2P`$, so

```math
 \mathbb E_{\rm rows}\mathbb E_P\exp(Y/(8P))
 \le (1-1/(2M))^{-M/2}\le\sqrt2.
```

This is the Gaussian integral and Bernoulli's inequality. Chebyshev gives $`S=1+o(1)`$ and $`A=c_M+o(1)`$ with probability tending to one, for instance at tolerance $`(\max q_i)^{1/4}`$. Markov gives that the inner exponential expectation is at most four with probability bounded away from zero. Fix a draw meeting all three bounds. Then $`Q=Y/S`$ has

```math
 \mathrm{TV}(Q,P)\le A+|S-1|/2+\mathrm{TV}(B,P)\le c_M+o(1),
 \qquad \mathbb E_P\exp(R/16)\le4 .
```

This implies the second restriction by the exponential series. Independent rows here describe a proof of existence. In the train a constant-width comparison tests each interval, and the sum of the restricted trains for one row costs $`O(K)`$ times the vector width at every cut. All rows and intervals are fixed before observation. No local randomness remains, no observed symbol is removed and the interval index is computed from the word itself.

## Lower and threshold

On [the ten-letter source](windows.md) in dimension $`2(d+1)`$ for fixed $`d\gt M`$, $`d\ge4`$, the respective lower bounds [for the segment readouts](segments.md#the-more-general-test) and [for redesigned amplitudes](tails.md#the-borderline-of-the-moment-argument) are $`c_{M,d}=\mathbb E(1-Z_{M,d})_+`$. To compare constants use a standard Gaussian in dimension $d$, with independent length and uniform direction. Write $`U=\chi_d^2/d`$ from its squared length. Then $`U Z_{M,d}`$ has law $`\chi_M^2/M`$ and

```math
 0\le c_M-c_{M,d}\le\mathbb E Z_{M,d}\,\mathbb E|1-U|\le\sqrt{2/d}
```

by convexity and the unit Lipschitz constant. This proves the asserted quantifiers without choosing $d$ to grow with $N$.

Integrate the gamma density to check (1). For $`a=M/2`$, the integrand on $`0\le x\le a`$ is $`(1-x/a)x^{a-1}e^{-x}/\Gamma(a)`$, the derivative of $`x^a e^{-x}/\Gamma(a+1)`$. The constants are nonincreasing by Jensen applied to all leave-one-out averages of independent Gaussian squares. The [rational test](threshold.py) gives

```math
 0.01000110\lt c_{3182}\lt0.01000130,\qquad
 0.00999950\lt c_{3183}\lt0.00999975 .
```

One may fix $`d=10^{16}`$ for the first lower bound to exceed $`1/100`$ even after the coupling error. Padding by zero terms handles all smaller counts. This dimension only witnesses a uniform statement. For the one-scalar obstruction $`d=4`$ suffices. Run `python3.13 -B threshold.py`. It bounds $e$ by the series through order 16 with remainder at most $`2/17!`$, and $`\pi`$ by the alternating series in $`16\arctan(1/5)-4\arctan(1/239)`$ (the tangent addition formula gives the identity). It tests the squares of (1) by the integer and half-integer gamma recurrences. The printed floats are diagnostic.

## How much nonlinear redesign is ruled out

In the first restriction a polynomial readout of degree $L$ of the whole terminal register becomes a polynomial of degree at most $L$ **in each segment separately** after fixing the exterior. This follows by expanding the product of the Clifford maps before applying the readout. With $q$ local real coordinates per segment, all those polynomials have features given by the $`\binom{q+L}q`$ monomials of degree at most $L$ per segment. This includes arbitrary coefficients changing with the exterior and any gate polynomials of the same individual degree. The [multilinear test](segments.md#a-restriction-on-an-entire-family-of-readouts) therefore still applies if

```math
 M (L+1)^{q(T+2)}\log(2+L)=o(\log\log N)
```

for fixed $q$ and its fixed $T$, since each monomial exponent is at most $L$. In particular this permits a positive power of $`\log\log N`$ in the degree. This is a lower test on the resulting functions even if evaluating the polynomial directly would exceed the available bond. An arbitrary word-dependent division by the unknown norm, a selection using uncharged internal labels, or a new scalar with higher tested ranks is outside this argument. The full unrestricted small-TV decision remains open.
