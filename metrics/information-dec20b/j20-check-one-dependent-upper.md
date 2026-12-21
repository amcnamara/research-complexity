# Uniform estimation from one-dependent noisy records

CHECK · `j20-check-one-dependent-upper` · 21 December 2026 UTC · start `7528cc993` · [parent](j20-rank-one-dependent-rate.md) `967e903be`, equations (2)–(12).

**Verdict.** The upper holds uniformly for stationary binary one-dependent sources of global real Hankel rank at most fixed $`r\ge3`$. Independent length $n$ records with known independent fair replacement probability $`1/100`$ suffice in number $`O_r(n^{4r-5}/\varepsilon^2)`$ for clean whole-word TV at most $`0\lt\varepsilon\lt1`$ with success at least $`2/3`$. Compilation is polynomial in $`n,1/\varepsilon`$ at fixed rank using [signed repair](../information-dec20/i20-rank-repair.md) `e5d5f17d9`. The [lower review](j20-check-mixing-records.md) `57baee4b7` gives matching horizon growth at sufficiently small fixed error, allowing different sources at different horizons.

I had seen the lower construction, source comparisons and the board description. Before opening the proof I suspected both endpoints would be needed even for defective modes. I tested whether rare branches spoil the determinant estimate and whether a signed candidate can pass. The latter can happen. Here are independent estimates in the parent's notation.

## Two projections remove branch denominators

Conditional future-word probabilities span dimension at most $r$ since integration against past cylinders is injective on their span and gives the Hankel columns. Append a sign to the left of a future test to see closure under conditioning its shift times a letter indicator. Omitting the letter makes the resulting conditional expectation constant by one-dependence. This gives (3) in an orthonormal basis starting with the constant, padded by zeros. Conditional expectation contracts the second moment, so $`\|D\|\le1`$. Products of the letter maps against initial coordinates give correlations of terminal and initial coordinates on the word event. Cauchy–Schwarz after summing absolute values over this partition gives (4), including zero rows or columns for positive length.

Write $`m=r-1`$. If $`\theta=1-\det(A)^2\ge1/2`$, including deficient rank, the sign bias costs at most one in mean square. Otherwise take $`e=m-\|A\|_F^2\le m\theta`$, since every squared singular value dominates the product. With next sign $Y$, set $`R_0=Y Z'-AZ`$. Orthogonality gives

```math
\mathbb E\|R_0\|^2=e,\qquad \mathbb E[Y R_0\mid\mathrm{past}]=-b A Z .
```

Here $`\mathbb E[Y Z' Z^{\mathsf T}]=A`$ and $`\mathbb E[Z'\mid\mathrm{past}]=0`$. Projection gives $`\mathbb E\|b A Z\|^2\le e`$. Adding the contraction defect bounded by $`\mathbb E(\|Z\|^2-\|AZ\|^2)=e`$ gives $`\mathbb E\|b Z\|^2\le2e`$. Now the shifted bias $`b'=u+h^{\mathsf T}Z'`$ has conditional mean $u$, so

```math
|u|\sqrt{m-e}\le\|b'AZ\|_{L^2}\le\|b'Z'\|_{L^2}+\|R_0\|_{L^2}\le(\sqrt2+1)\sqrt e.
```

Thus $`u^2\le12\theta`$. The trace of the centered block of $`D^{\mathsf T}D\le I`$ gives $`\|h\|^2\le e`$. Together these suffice for (5), without lower bounds on branch probabilities or a symmetric matrix.

For a complex dual test bounded by one, take its fair prefix averages $`g_i=g_{i-1}+z_iY_i`$. Under the true law write $`b_i`$ for the sign mean conditional on the finite prefix and $`v_i=z_i+b_i g_{i-1}`$. Completing the square gives

```math
\mathbb E_P[|g_i|^2\mid Y_{\lt i}]=|v_i|^2+(1-b_i^2)|g_{i-1}|^2,\qquad \mathbb E_P[X_i g_i\mid Y_{\lt i}]=X_{i-1}v_i .
```

The sum of the expected $`|v_i|^2`$ is at most $`1+nH\theta`$ by telescoping, since finite biases are projections of full biases. Testing the endpoint sum against this dual costs at most $`1+\sqrt{n(1+nH\theta)}`$ by Cauchy–Schwarz. This implies (6) even with arbitrary deterministic weights bounded by one. Products over runs determine the binary table by inversion. Each omitted sign inserts $C$, hence reversal holds also for signed tuples, where we require the endpoint test directly.

## Repeated poles and a signed adverse test

In a product of $`C+yD`$, split paths at visits to the constant coordinate. Between visits, removing the signs gives the coefficients of (7), with a second weight one for an unmarked singleton. With $D$ alone this gives the ordinary run series $`1/(1-K)`$. Multiplying the difference of the run series by both factors $`1-K`$ bounds the first $`2m+1`$ differences of return coefficients by $`(2m+2)^2\delta`$ from the short-word absolute error $`\delta`$. The adjugate gives numerator degree at most $`2m+1`$ over the joint denominator, whose coefficient norm is at most $`2^{2m}`$. Marking the changed interval in a telescoping product and multiplying by $`X_n`$ leaves exactly the prefix and suffix sign products in (9).

For a numerator degree $a$, fix the exponent $l$ of the smallest-modulus pole parameter and the $`2m-3`$ internal exponents numbered 3 through $`2m-1`$. Let $W$ be the length left after subtracting these exponents and $a$ from $n$. Sum over $`s=0,\ldots,W`$. On the first $s$ sites take prefix length $i$ and exponent $`s-i`$ for parameter 2. On the last $`W-s`$ sites take suffix length $j$ and exponent $`W-s-j`$ for parameter $`2m`$. These choices enumerate the coefficient once. The tests use disjoint fair signs so the absolute moments multiply. Put $`\tau=1-|\lambda_1|`$ and $`L=\min(n,1/\tau)`$, taking $`L=n`$ when necessary. Each determinant defect is at most $`2m\tau`$. The two tests therefore cost $`O_r(n^2/L)`$, the sum over $l$ costs at most $L$, and the internal exponents and $s$ have at most $`(2n)^{2m-2}`$ choices. This yields (2) with the stated constant, without any separation of complex roots.

A concrete adverse tuple has $`D(a,b,c)=3(b,c,-a)/4`$. The centered block is defective with two zero eigenvalues. The sole nonzero return coefficient is $`k_3=-27/64`$. At horizon five the all-positive word has density $`-17/64`$. Yet every density at level $i$ has modulus at most $`2^i`$ by contraction of $C$ and $D$. Thus every disk test has $`V\le63\sqrt2\lt3B\sqrt{30}`$. This candidate passes on grids divisible by four. It illustrates why a positive-part conversion and a separate fit estimate matter.

## Uniform fitting and paid deployment

* The real and imaginary accumulator in (11) has fixed width. Opposite terminal signs and one unit dummy produce mass one and absolute sum $`1+2V`$. The repair scalar at tolerance one accepts whenever $`V\le3BR`$ and forces $`V\le7BR`$ upon acceptance. At zero argument this controls all prefix norms. Truncating both coordinates of a disk point toward zero changes the endpoint norm by at most $`7BR\sqrt2\,t(t+1)/(8n^2)\le3BR`$. Thus the signed tuple qualifies at both ends.
* Shrinking and rounding as in (12) leaves a contraction within $`\gamma=2r/M`$. Replacing determinant columns one at a time costs at most $`m\gamma`$ by Hadamard, hence $`R\le2\widehat R`$ since $`2mn\gamma\le1`$. Each perturbation costs at most $`r^2\gamma`$ after summing letters and incident indices, with true segments bounded by (4). Summing nonempty perturbation sets costs at most $`2nr^2\gamma\le s/(4(n+1))`$ for the parent's mesh tolerance $`s=\varepsilon/(12C_r n^{2m})`$. Thus every endpoint changes by at most $`s/4`$ in absolute first moment and the rounded tuple passes.
* Separated windows of length $`2m+1`$ are jointly independent by splitting before the last window repeatedly. Known noise inversion costs at most $`(100/99)^{2m+1}`$ in absolute norm. Fixed table size and Chebyshev give accuracy $s$ with constant success from $`O_r(s^{-2})`$ windows, using order $n$ per record. For shorter horizons fit the whole record. The best passing grid fit then has short error at most $`3s`$ and full absolute error at most $`\varepsilon/4`$ by the endpoint split.
* A signed table within half absolute error $`\beta\le\varepsilon/8`$ has negative mass at most $`\beta`$. The repair theorem at tolerance $`\varepsilon/4`$ gives TV at most $`2\beta+\varepsilon/4\le\varepsilon/2`$. Round each stochastic row down on a dyadic mesh of step at most $`\varepsilon/(2K(n+1))`$ for maximum row size $K$, adding the deficit to a largest entry. Summing row TV at the initial choice and each emission spends at most the remaining half. Grid size, rational bit sizes, number of disk tests and fixed-width repair work are polynomial for fixed $r$. The deployed sampler uses $`O_r((n/\varepsilon)^{(r-1)/2})`$ persistent labels with external position, or up to a factor $`n+1`$ more if stored. It is a horizon-specific sampler.

## Comparison and coverage

[Borodin, Diaconis and Fulman, Theorem 7.1](https://arxiv.org/pdf/0904.3740#page=24) give determinantal structure and [Pitman and You, Theorem 2.1](https://arxiv.org/pdf/2105.08255v1#page=4) relate partial sums to runs. Neither step alone controls accumulation in whole-word absolute norm. [Fanizza et al., Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=11) prices a conditioning parameter. Here stationarity and exact one-dependence yield an estimate uniform down to singularity. Compared with [general signed reconstruction](j20-rank-signed-reconstruction.md), pooling saves one record power and the endpoint split saves two more. Priority is unresolved. This review supplies no varying-rank bound or matching dependence on accuracy.

Run `python3.13 -B metrics/information-dec20b/j20-check-one-dependent-upper.py` for 1,016 exact positive-history tests using adjacent products of independent signs, including deterministic and near-degenerate inputs, and the signed countercontrol. The [Lean file](j20-check-one-dependent-upper.lean) checks the real square, alignment, telescope and residual scalar inference with trust zero and standard axioms. Parent checks replayed on 1,024 split examples, 18 energy cases and six absolute-sum tests, plus five Lean lemmas. The Hilbert-space, coefficient, sampling and complexity arguments are hand proofs using the existing repair theorem. The full fitting grid was not run.
