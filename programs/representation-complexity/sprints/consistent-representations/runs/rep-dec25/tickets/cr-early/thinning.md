# What transfers to quantitative group testing with independent misses?

MIX · cr-early · structural application of the partition test · hand derivation, review and priority open

The noisy Z-channel in [Li, Sangwan, Li and Mazumdar, version 2, ``2.2–2.3, equation (3)](https://arxiv.org/pdf/2601.11797v2#page=5) uses an unknown binary support of size $k$ among $n$ items. Each binary row returns **one count**. Each included positive contributes independently with known probability $`0\lt\theta\lt1`$ (their $`1-p`$), independently across tests. Count rows of a fixed-length nonadaptive matrix, with independent design randomness available to the decoder. This is a different experiment from [the oscillator](acquisition.md). Neither a complementary count nor time variation is free here.

## Decision and scope

Take $`k=5\cdot2^b`$, $`n=k^2`$ and $`d=2k`$ for $b$ tending to infinity. Normalize the support by $k$ to a probability vector. Its nonzero masses meet the sprint site cap exactly. Give the decoder one balanced partition and demand simultaneous additive error $`0\lt\varepsilon\le1/20`$ fixed over all unions, with probability at least $`2/3`$ for every support and every such partition fixed independently of the coins given the support. Allow arbitrary decoding and unlimited storage. Define

```math
 v=1+k(1-\theta)/\theta,\qquad
 L=\ln(1+k/v)\asymp\min\{\ln(1+k),-\ln(1-\theta)\}.
```

The comparison follows since $`k/v`$ is between half and all of $`\min(k,\theta/(1-\theta))`$. The orders below are uniform even if $\theta$ varies with $k$.

| Test design | Partition before design | Partition after testing |
|---|---|---|
| Any binary nonadaptive matrix | $`\Theta_\varepsilon(k/L)`$ | $`\Theta_\varepsilon(k\ln k/L)`$ |
| Independent fair entries as in the paper's default | $`\Theta_\varepsilon(k\ln k/L)`$ | $`\Theta_\varepsilon(k\ln k/L)`$ |

Thus fixed positive detection and miss probabilities give a logarithmic timing separation **only when the design can use the partition**. With the default design the distribution of the matrix conditional on each given partition is unchanged. Any extra early coins correlated with the matrix can be resampled from their conditional law given matrix and partition at decoding, since no outcomes entered the design. This argument assumes the full matrix and outcomes are available. It also applies to a partition depending on the support.

The blind cost here matches **exact support recovery with vanishing error**. The latter uses the paper's loss, without any partition. In fact for $`k\to\infty`$ and $`k\le n^{1-\delta}`$ for fixed $`\delta\gt0`$, the exact recovery order is $`\Theta_\delta(k\ln(n/k)/L)`$. The upper bound uses the default matrix and maximum likelihood. The lower bound allows every nonadaptive binary design independent of the support, including designs with rows of small or zero occupancy. The [version 2 Theorem 3](https://arxiv.org/pdf/2601.11797v2#page=7) converse has a reciprocal occupancy premise, used on [page 17 at step (b)](https://arxiv.org/pdf/2601.11797v2#page=17). This is a removal of that premise in the stated regime and a comparison with a weaker output demand. It does not establish priority over subsequent work or a polynomial-time likelihood decoder.

## A row bound without a lower occupancy assumption

Condition on the design. Let $S$ count the included positives and $`Y\mid S\sim\mathrm{Bin}(S,\theta)`$. For any prior with $`\mu=\mathbb E S`$ and $`\mathrm{Var}(S)\le\mu`$,

```math
 I(S;Y)\le\min\{\ln(1+k),-\ln(1-\theta)+\theta\}\le C L. \qquad (1)
```

The first term counts outcomes. If $`\mu=0`$ the result is immediate. Otherwise compare to a Poisson variable of mean $`\theta\mu`$. Expected relative entropy to this reference dominates information. Insert the Poisson distribution of mean $`\theta S`$ inside the log ratio. The two Poisson log densities differ by an affine function of the count for $`S\gt0`$, so averaging at fixed $S$ uses only its thinned mean. For zero occupancy evaluate directly at zero. The resulting upper bound is

```math
 \mathbb E D\left(\mathrm{Bin}(S,\theta)\,\Vert\,\mathrm{Pois}(\theta S)\right)
 +\theta\,\mathbb E[S\ln(S/\mu)-S+\mu].
```

The second term is bounded by $`\theta\,\mathrm{Var}(S)/\mu`$ using $`\ln x\le x-1`$ and continuity at zero. The first is at most $`-\ln(1-\theta)`$ by the density ratio bound of [Dümbgen and Wellner, Theorem 1](https://arxiv.org/pdf/1910.03444v4#page=2), applied to $S$ equal Bernoulli probabilities.

For completeness the needed KL case also follows by integration. With $`S=s\gt0`$ fixed write $`f(x)=\ln(1-x/s)`$. The log ratio at count $y$ is
$`s\theta+(s-y)\ln(1-\theta)+\sum_{i=0}^{y-1} f(i)`$.
The piecewise linear extension of the sum is concave, so its expectation is bounded by its value at $`z=s\theta`$. This equals $`\int_0^z f(\lfloor x\rfloor)dx`$, at most $`\int_0^z f(\max(0,x-1))dx\le\int_0^z f(x)dx-f(z)`$ by monotonicity and shifting the integration interval. The integral of $f$ cancels $`s\theta+(s-z)\ln(1-\theta)`$, leaving the stated bound.

For a uniform $k$-subset, $S$ is hypergeometric with variance at most its mean by nonpositive covariances. The same variance inequality holds when one independently chosen positive lies in each of $k$ disjoint blocks. Given the support and design, rows are independent. Thus by entropy subadditivity $m$ rows convey at most $`C m L`$ nats about the support for either prior. Fano's inequality for the uniform support gives the claimed exact recovery lower bound. The argument does not assert this variance condition for a posterior selected by adaptive tests.

## One hidden partition already requires this information

Use $k$ blocks of $k$ sites with one uniform positive among $`2^b`$ addresses per block, independently. For a fixed bit column place its two halves in the two cells of that block's pair and fill each to $`k/2`$ with unused sites. Answer lists for this partition depend only on the column. Maximum discrepancy on a union is exactly normalized Hamming distance between columns. On success the closest column has at most $`2\varepsilon k`$ errors. Thus the expected fractional error is at most $`1/3+2\varepsilon\lt1/2`$. Conditional entropy per bit and concavity give information at least $`k(\ln 2-H_2(1/3+2\varepsilon))`$ nats, with $`H_2`$ binary entropy in nats. This sums over independent columns when the matrix and observed record are blind, even though only **one** column is requested. This is the [support test](controls.md#three-disclosure-times-one-success-event) with one positive per block. It forces $`\Omega(k\ln k/L)`$ rows by (1). If the design knows the partition, fix one column ahead of time. The same argument for just that column forces $`\Omega(k/L)`$ rows.

## What one random row separates

For a known partition use independent fair choices of entire cells in each row. Compare integer histograms $x,x'$ of total $k$ over $`2k`$ cells. For exact recovery instead use individual items with the paper's fair design and binary vectors of weight $k$. In either case write $`w=x-x'`$, let $s$ count its nonzero coordinates, and put $`r=\sum_j w_j^2\ge s`$. For a row $A$, its occupancies differ by $`D=A w`$, a sum of independent fair signs times $`w_j/2`$ since the total difference is zero. Let $\rho$ be the affinity of the two joint laws of the row and its count, that is, the expectation over the row of the sum of square roots of products of count probabilities. For distinct vectors,

```math
 -\ln\rho\ge c\min\{1,r/v\},\qquad
 -\ln\rho\ge c'\ln(1+s/v). \qquad (2)
```

**Mean separation.** Conditional means differ by $`\theta D`$, variances are at most $`k\theta(1-\theta)`$. Center at the midpoint of the means. Write the difference of probabilities as the product of the sum and difference of square roots. Cauchy–Schwarz gives
$`(\theta D)^2\le 2(1-\rho_A)(4k\theta(1-\theta)+(\theta D)^2)`$
for conditional affinity $`\rho_A`$. The second moment of $D$ is $`r/4`$ and its fourth moment is at most $`3(r/4)^2`$ by expanding signs. With probability at least $`1/12`$ we have $`D^2\ge r/8`$ by Paley–Zygmund. This proves the first bound by averaging and $`-\ln\rho\ge1-\rho`$. It implies the second for bounded $`s/v`$.

**Anti-concentration.** The atom probability of $D$ is at most $`C/\sqrt s`$. Flip signs to use positive weights. Equal sums form an antichain, so a uniformly permuted maximal chain hits at most one such subset. Summing the hit probabilities bounds the number by the central binomial coefficient. Since $D$ is integer, $`\Pr(|D|\le t)\le C(1+t)/\sqrt s`$. For $`D\ne0`$ split the count at the midpoint of the conditional means. Cauchy–Schwarz on each side and Chebyshev for the opposite tail give $`\rho_A\le4\sqrt v/|D|`$. Taking $`t=(sv)^{1/4}`$ yields $`\rho\le C(v/s)^{1/4}`$ when $`s\ge v`$. Taking logs for large ratios completes (2).

## Combining rows

Under the true vector, the chance that a specified rival has at least as great likelihood is at most $`\rho^m`$ by Markov on the square root likelihood ratio. This includes the random design. Maximum likelihood is over the finite candidate set and ties may be settled arbitrarily.

* **Exact support.** For $h$ exchanges, $`s=2h`$. There are at most $`n^{2h}`$ choices and $`\ln(1+h/v)\ge(h/k)L`$ by concavity. Thus $`C k\ln n/L`$ tests make the sum of error probabilities vanish uniformly on supports. With $`k\le n^{1-\delta}`$ this has the claimed order. Using the support for answers works for any partition.
* **Early histogram.** Only rivals with $`\sum_j|w_j|\gt2\varepsilon k`$ can cause failure. Then $`r\ge 4\varepsilon^2 k^2/s\ge2\varepsilon^2 k`$. For $`z=k/v\le1`$ the first inequality in (2) gives exponent at least $`c_\varepsilon L`$ per row. The total histogram count is at most $`2^{3k}`$. For $`z\gt1`$ and $`s\ge k/\sqrt z`$ the second bound gives exponent at least $`c' L/2`$ because $`(1+\sqrt z)^2\ge1+z`$. For smaller $s$ the first bound gives a constant exponent depending only on tolerance. The log number at a given $s$ is at most $`C s\ln(e\,2k/s)`$ by choosing the affected cells and distributing at most $k$ units on them. This is at most $`C' k(1+\ln z)/\sqrt z\le C'' k/L`$. In all cases $`C_\varepsilon k/L`$ rows suffice with vanishing failure, summing over at most $`2k`$ possible $s$ and using $`k/L\to\infty`$. Report the inferred histogram divided by $k$.

These are joint guarantees. A few sparse differences with large coefficients require the first inequality in (2), even when the typical collision exponent is much larger. The early upper bound changes the default design to one with dependent columns inside each cell. It still uses binary masks and the exact same thinned count per test. For $`\theta=1/k`$ this channel agrees with a single calibrated pool on the flat support. In the calibrated experiment two complementary counts can simulate one such test and two separate tests can simulate both counts, with independent detections. That restricted input class has a different blind price from the whole simplex in [the control](controls.md#calibrated-direct-observations-on-the-same-sites).

## Provenance

This comparison was developed after searching for the relevant channel, without a SYNTH transfer. It is retrospective evidence for the address-column mechanism. [Li et al., preprint v2](https://arxiv.org/abs/2601.11797v2), 20 April 2026, is the statement used. An [ISIT conference record](https://doi.org/10.1109/ISIT62367.2026.11653730) exists. I have not established identity of the two editions. The occupancy comparison is to v2 only. The density comparison is [Dümbgen and Wellner, v4](https://arxiv.org/abs/1910.03444v4), 13 June 2020, [published in Statistics & Probability Letters](https://doi.org/10.1016/j.spl.2020.108862). Both proofs here use elementary bounds in place of any external performance guarantee. The physical theorem and the group-testing calculation do not depend on one another's channel assumptions.

Run `python3 -B thinning.py` in this directory. [The replay](thinning.py) checks 670 row-size and detection cases for uniform-support information, 89,230 pairs of four-coordinate histograms across detection grids for both affinity bounds and sign moments, and 28 address layouts. It includes empty rows, concentration in few cells and detection probabilities from $`10^{-5}`$ to $0.999999$. Bounds in these numerical checks are finite controls only. The uniform asymptotic comparison is a hand proof.
