# What an empty pool measures under repeated resets

SYNTH · `j20-synth-pool-access-prior` · 21 December 2026 UTC · start `c5c97f426`

Use the independent indicators of [the two-rate model](j20-coins-two-rate-exposure.md) `041c7ae21` (1). The fixed unknown inputs obey $`0\le p_i\le n^{-1/2}`$, $`\sum_i p_i=1`$ and $`\gamma_i\in\{1,2\}`$. Each fresh shot at integer duration $`1\le t\le n`$ returns two complementary pool counts for a chosen partition and costs $t$. The target at success $`2/3`$ and line Wasserstein error $`0.05`$ is

```math
 \nu=\sum_{p_i>0}p_i\delta_{-\ln p_i}.
```

## Prior access comparison

**One empty-pool bit.** Use one Bernoulli inclusion mask of parameter $a$ for $d$ independent shots at the same duration $t$. Generate the full indicators first, independently of the mask. Conditional on the union of responding sites having size $K$, the chance of all $d$ selected counts vanishing is $`(1-a)^K`$. This is exactly the complement of [Aldridge, Johnson and Scarlett, 5.3.2, p. 111, (5.3)](https://arxiv.org/pdf/1902.06002), also given directly by [Damaschke and Sheikh Muhammad, introduction before Problem 1](https://www.cse.chalmers.se/~ptr/gtlpc.pdf). Independence across sites gives

```math
 \Pr(\text{empty throughout})=\prod_i\left[1-a\left(1-(1-q_t(p_i,\gamma_i))^d\right)\right].\qquad (1)
```

This costs $dt$ per bit. An empty mask can be simulated by discarding the data. A full mask uses the total. Repeating the experiment with fresh shots redraws the union. In particular this does not implement multiple tests on one fixed defective set, or one shot of duration $dt$.

**Fixed labels.** [Scarlett and Cevher, 1.1 and Theorems 1–2](https://arxiv.org/pdf/1710.06766) use a uniform assignment with fixed finite categories and prescribed proportions, nonadaptive tests and exact label recovery. Theorem 1 is a noiseless necessary condition. A restricted finite list of known transmission-rate types with known multiplicities and fixed duration would allow the fresh pair of counts as a noisy response to the type histogram in (3), since complement multiplicities follow by subtraction. That concession does not supply the unknown continuous types or an algorithm for estimating their weighted spectrum. [Tan et al., 1.1 and Theorem 3.4](https://arxiv.org/pdf/2309.15507) analyze message passing with a fixed one-hot signal matrix in the pooled model. Neither transfer gives access to the identity and mass of a responding site. See also [the local pooled comparison](j20-coins-public-pools.md).

**If sampling and evaluation were available.** [Canonne and Rubinfeld, Definition 1, Algorithm 2 and Theorem 10](https://arxiv.org/pdf/1402.3835) sample an index $I$ with law $p$ and evaluate its mass to estimate scalar entropy by truncation. Remark 4 allows controlled multiplicative evaluation errors. With exact oracles the law of $`Y=-\ln p_I`$ is itself the target. Clip $Y$ above $`2\ln n`$ and take the empirical law of $M$ independent clipped draws. Its expected distance to the target is at most

```math
 \int_{2\ln n}^\infty n e^{-u}\,du + \frac{2\ln n}{2\sqrt M}
 =\frac1n+\frac{\ln n}{\sqrt M}.\qquad (2)
```

Indeed at most $n$ atoms have mass below $`e^{-u}`$, and each empirical CDF value has standard deviation at most $`1/(2\sqrt M)`$. Integrate the absolute CDF difference on the line. Thus $`O(\log^2 n)`$ oracle pairs suffice for the fixed goal by Markov for large $n$. That counts oracle calls. Equation (1) supplies neither the size-biased index nor its evaluated mass.

## Separate controls for the sensor

**Duration one fails even with resolved bits.** For fixed $t$, expand (1) of `041c7ae21` at zero using $`r=4p/\gamma+O(p^2)`$ and $`w=r/(\gamma-2r)`$. The response is analytic there since the squared arcsine has a power series in $p$. We get

```math
 q_t(p,\gamma)=a_{t,\gamma}p+O_t(p^2),\qquad
 a_{t,\gamma}=2\left(\frac t\gamma-\frac{1-e^{-\gamma t}}{\gamma^2}\right).
```

Define $`f(x)=q_1(\cdot,2)^{-1}(q_1(x,1))`$ locally near zero. Then $`f(0)=0`$ and $`f'(0)=\lambda=2/\cosh(1)`$. Two sites carrying $`(x,1),(f(x),2)`$ can be swapped without changing the full duration-one response vector. That swap alone preserves the spectrum.

To change the spectrum, use $`n=3m`$ and repeat each of the following rows $m$ times, with entries (transmission, rate).

```math
 A=((x,1),(f(y),2),(f(y),2)),\qquad
 B=((f(x),2),(y,1),(y,1)).
```

Solve $`x+2f(y)=f(x)+2y=1/m`$. At zero the Jacobian determinant of the two left sides is $`2(1-\lambda^2)\ne0`$. The local inverse gives $`x\sim1/(m(1+\lambda))`$ and $`y\sim x/2`$, hence positive admissible transmissions for large $m$. Each site's response is identical between inputs. Any adaptive transcript at duration one therefore agrees in law, even if every indicator is revealed. After division by $x$ the transmission supports tend to $`\{1,\lambda/2\}`$ and $`\{\lambda,1/2\}`$. Every cross distance on the log scale is at least $`\ln\lambda-o(1)>0.25`$. This lower bounds the cost of every coupling. Disjoint success balls preclude the target guarantee.

**Individual calibration near mass $`1/n`$.** Suppose a prescribed site has $`1\le np_i\le2`$. Estimating its transmission to $`1/(20n)`$ absolute error and identifying its rate with success $`2/3`$ takes order $n$ duration. In fact the limiting scaled response segments

```math
 u(a_{1,\gamma},a_{2,\gamma}),\qquad 1\le u\le2
```

are disjoint. The slopes are $`e+e^{-1}`$ and $`(3+e^{-4})/(1+e^{-2})`$. Within either segment points with parameter gap at least $`1/20`$ have positive minimum separation too. The scaled response error in the expansion is uniformly $`O(1/n)`$. A singleton pool with $`\lceil Cn\rceil`$ shots at each duration one and two gives each scaled frequency variance $`O(1/C)`$. Chebyshev and nearest-segment fitting thus suffice for a large absolute $C$.

Conversely swap transmissions $`1/n,2/n`$ on two rate-one sites, filling the other sites equally with the remaining mass. From the positive $w$ and $`r<\gamma/2`$ we have $`q_t\le (1-e^{-rt})/2\le rt/2=O(pt)`$. Until the histories differ, couple the two experiments with identical policy coins and identical indicators off the swapped sites. The mismatch probability per shot is $`O(t/n)`$ even for full bits. Summing along paths of total duration at most $T$ gives transcript TV at most $`O(T/n)`$. The two prescribed masses require TV at least $`1/3`$, proving the lower bound. This swap has identical spectra, so it gives no spectrum lower bound. Nor can the single-site cost simply be multiplied by the number of evaluations in (2).

COINS confirmed use of the empty-pool antecedent and the duration-one control for `j20-coins-two-pool-exposure`. The choice of batch sizes and proof of multiscale reconstruction remain with COINS. These are hand comparisons, with independent verification and priority open.
