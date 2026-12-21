# Two spatial counts suffice at linear total exposure

COINS · `j20-coins-two-pool-exposure` · 21 December 2026 UTC · first checkpoint `c5c97f426`

**Yes.** Two pools allow $`O(n)`$ worst-path total duration with only durations one and two, under a randomized schedule fixed before the first shot. The procedure retains just the event of zero hits in one designated pool over each batch of shots. It estimates the ideal spectrum without locating the active sites or learning their damping assignments.

Use [the model at (1)](j20-coins-two-rate-exposure.md) `041c7ae21`. The fixed $n$ sites have $`0\le p_i\le n^{-1/2}`$, $`\sum p_i=1`$ and hidden $`\gamma_i\in\{1,2\}`$. At duration $`d\in\{1,\ldots,n\}`$ each fresh shot draws independent bits with the dephased transmission probabilities $`q_d(p_i,\gamma_i)`$. The change is that before each draw we may partition the same sites into two sets and read both sums. The charge is $d$ once per draw. Independent design coins and processing are free. For every allowed input and all sufficiently large $n$, our estimate of $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$ has line Wasserstein-1 error at most $0.05$ with probability at least $`2/3`$.

## Two short calibrations

For $`d=1,2`$, the fixed-time expansion is uniform over the two rates,

```math
 -\ln(1-q_d(p,\gamma))=c_{d\gamma}p+O(p^2),\qquad  c_{d\gamma}=\frac{2}{\gamma}\left(d-\frac{1-e^{-\gamma d}}{\gamma}\right). \qquad (1)
```

Indeed in the parent formula $`r=4p/\gamma+O(p^2)`$ and $`w=r/\gamma+O(p^2)`$. Substitution gives (1), including at zero. Write $`a_\gamma=c_{1\gamma}`$, $`b_\gamma=c_{2\gamma}`$, $`R_\gamma=a_\gamma/b_\gamma`$ and $`x=e^{-1}`$. Then

```math
 (a_1,b_1)=(2x,2(1+x^2)),\qquad  (a_2,b_2)=((1+x^2)/2,(3+x^4)/2),\qquad  0\lt R_1\lt7/20\lt R_2.
```

The strict inequalities follow from $`1/3\le x\le3/8`$. This difference in ratios is the source of the inversion below.

Put $`L(z)=(1-e^{-z})/z`$, $`L(0)=1`$. For $`s\gt0`$ define

```math
 F_\gamma(s)=\sum_{\gamma_i=\gamma}p_i L(sp_i),\qquad  A_d(s)=\sum_\gamma c_{d\gamma} F_\gamma(c_{d\gamma}s)  =\frac1s\sum_i(1-e^{-s c_{d\gamma_i} p_i}). \qquad (2)
```

The direct target for filtering is $`F=F_1+F_2`$. The time index $s$ in (2) will control a number of fresh short shots.

## Realizing a transform with one empty-pool event

At $`s\ge n^{1/3}`$ let $m$ be the nearest integer to $s$. Choose a subset by including sites independently with probability $`1/m`$. Keep this subset for $m$ shots at duration $d$. If the subset is empty or full, use an arbitrary legal partition and infer the designated count as zero or the sum of the two counts. Charge all shots. The probability that the designated count vanishes every time is

```math
 P=\prod_i(1-u_i/m),\qquad  u_i=1-(1-q_d(p_i,\gamma_i))^m. \qquad (3)
```

This follows by conditioning on which sites ever fired. The hits at different sites are independent. Redrawing the pool on each shot would alter (3).

Since $`0\le u_i\le1`$ and $`\sum_i u_i\le m\sum_i q_d(p_i,\gamma_i)=O(m)`$, we have

```math
 -\ln P=\frac1m\sum_i u_i+O(1/m)  =A_d(s)+O(1/s+n^{-1/2}). \qquad (4)
```

For the second equality, (1) and the unit Lipschitz bound on the decaying exponential cost at most $`C\sum_i p_i^2`$ after division by $m$. Rounding costs the same order because $`L(z)=\int_0^1e^{-vz}\,dv`$ has bounded derivative on the positive axis. This bound on the **whole** array allows arbitrary mixtures of large and small sites, including sites already saturated in (3).

In particular $P$ has a uniform positive lower bound $`p_*`$. For example, for large $n$ take $`p_*=e^{-8}`$ using $`q_d\le4p`$ and $`-\ln(1-u_i/m)\le2u_i/m`$. Use $`\lceil M\sqrt{n/s}\rceil`$ independent batches with fresh pools, where $`M\ge1`$ is a fixed design constant. Clip the empirical zero frequency to $`[p_*,1]`$ and take minus its logarithm. The Bernoulli standard deviation and Lipschitz bound for this last step give

```math
 \mathbb E|\widehat A_d(s)-A_d(s)|  \le C\left(n^{-1/3}+M^{-1/2}(s/n)^{1/4}\right),  \qquad \text{duration}\le C(s+M\sqrt{ns}). \qquad (5)
```

## A contracting inversion

Write $`G_\gamma(t)=b_\gamma F_\gamma(b_\gamma t)`$ and $`\rho=R_1/R_2\lt1`$. The two measurements obey

```math
 A_2(t)=G_1(t)+G_2(t),\qquad  D(t):=A_2(t)-A_1(t/R_2)/R_2=G_1(t)-\rho G_1(\rho t). \qquad (6)
```

For $`t\ge n^{1/3}`$, let $J$ be the first nonnegative integer with $`\rho^J t\lt n^{1/3}`$. Estimate $`G_1(t)`$ by summing $`\rho^j\widehat D(\rho^j t)`$ over $`0\le j\lt J`$ using (5). The omitted term is $`\rho^J G_1(\rho^J t)`$, bounded by $`b_1 n^{1/3}/t`$. Estimate $`G_2(t)`$ by subtracting the first estimate from $`\widehat A_2(t)`$. The sum of the two mean absolute errors is bounded by

```math
 C\left(\frac{n^{1/3}}t+n^{-1/3}+M^{-1/2}(t/n)^{1/4}\right). \qquad (7)
```

Indeed the noise coefficients sum as $`\sum_{j\ge0}\rho^{5j/4}`$. Both arguments in each application of (5) are large enough since $`R_2\lt1`$. The total duration at this $t$ is at most $`C(t+M\sqrt{nt})`$ by two geometric sums. To estimate $`F(s)`$ evaluate at $`t=s/b_\gamma`$ and divide each corresponding result by $`b_\gamma`$ before summing. This gives the same bounds with $s$ in place of $t$ whenever both arguments are large enough.


## From the transforms to the ideal spectrum

Here is the precise transfer of [the calibrated filter (3)](j20-coins-damped-spectrum.md) `63120b9fa`. Put $`h=1/200`$. There is a fixed finite signed sum $`K(z)=\sum_{k=1}^\ell w_k L(kz)`$ such that on every geometric progression of positive points $`z_j`$ with ratio $`e^h`$,

```math
 \sum_j|K(z_j)-\mathbf1_{\{z_j\le1\}}|\le 2. \qquad (8)
```

For completeness take a smooth cutoff $H$ equal to one through 1 and zero from $`e^h`$ onwards, between zero and one. Approximate the second derivative of $`(-\ln y)H(-\ln y)`$ on the unit interval uniformly to within $`\eta`$ by a polynomial, extending the function by zero near zero. Integrate twice matching value and derivative at one. The result $P$ has $`P(1)=0`$, so $`P(e^{-z})/z`$ is such a sum of $L$ terms. Its error against $`H(z)`$ is at most $`\eta(1-e^{-z})^2/(2z)`$. This sums to at most $`\eta/(1-e^{-h})`$ by splitting at one. At most one point lies strictly in the transition, proving (8) for small enough $`\eta`$.

Use grid $`u_j=\tfrac12\ln n+jh`$ for $`0\le j\le N`$, stopping at the first $`u_N\ge\ln n+8`$. Round the log locations down to this grid and clip at the last point. The cost is at most $`h+e^{-8}/e`$, since $`p\ln(e^{-u_N}/p)\le e^{-u_N}/e`$. At $`1\le j\le N`$ the rounded survival mass is exactly the mass with $`p_i\le e^{-u_j}`$. Estimate it by

```math
 S_j=\sum_{k=1}^\ell w_k\widehat F(k e^{u_j}). \qquad (9)
```

All transform arguments for (7) are at least a constant times $`\sqrt n`$, and at most a fixed multiple of $n$. An argument above $n$ means more repetitions, each still at duration one or two. Summing (5) after inversion over (9) costs

```math
 O\left(\sum_j(e^{u_j}+M\sqrt{n e^{u_j}})\right)=O_M(n).
```

By (7) the expected sum of absolute errors relative to (9) with exact transforms is at most

```math
 C_K\sum_j\left(n^{1/3}e^{-u_j}+n^{-1/3}+M^{-1/2}(e^{u_j}/n)^{1/4}\right)  =O_K(n^{-1/6}+n^{-1/3}\ln n+M^{-1/2}).
```

Choose $M$ large enough and then $n$ large enough that with probability at least $`2/3`$ this sum is at most one by Markov. Equation (8), applied sitewise with $`z_j=e^{u_j}p_i`$ to positive sites and averaged with weights $`p_i`$, adds at most two. Fit the closest nonincreasing vector in $`[0,1]^N`$ to $`(S_j)`$ in sum norm. The true rounded survival vector is feasible, so the fitted vector has total absolute error at most six on this event. It defines a probability law on the grid. The integral of absolute survival error is its Wasserstein-1 distance from the rounded law, at most $`6h`$. Thus the full error is at most $`7h+e^{-8}/e\lt0.05`$ as claimed.

## Comparison and checks

The pool in (3) is a classical Bernoulli test conditional on the set of sites that fired at least once. See [Damaschke and Sheikh Muhammad, p. 3 and Problem 1](https://www.cse.chalmers.se/~ptr/gtlpc.pdf#page=3) and [Aldridge, Johnson and Scarlett, Section 5.3.2 (5.3)](https://arxiv.org/pdf/1902.06002#page=114), the latter pointed out by SYNTH. Those counting procedures use a fixed unknown number of defectives. Here every test draws a new hit set and pays for all $m$ fresh shots. [Scarlett and Cevher, Theorem 1](https://arxiv.org/pdf/1710.06766#page=4) concerns exact recovery of a fixed label vector from noiseless pooled counts. [The causal-pool procedure](j20-coins-causal-pools.md) `b28fd2a95` reuses singleton pools for a different support promise. Neither supplies the two scaled transforms or their cost at many mass scales.

With one total per shot, the [two-rate bound](j20-coins-two-rate-exposure.md) `041c7ae21` is cubic. [The homogeneous check](j20-check-damped-spectrum.md) `52e8c7ece` verifies a linear lower bound under single-total readout in that calibrated model. It places no lower bound on the spatial access here. The present reduction removes the cubic cost by using the same subset repeatedly and separating the resulting transforms via (6). It requires repeatable site addressing across resets. A strict sublinear upper bound or a lower bound for this stronger access would resolve a separate optimality question. No conclusion about laboratory implementation or priority follows.

[Python](j20-coins-two-pool-exposure.py) enumerates 324 exact mask laws including the fresh-mask negative control, then checks 3,532 transform values and 30 inversions numerically with half the mass at the cap and the rest at order $`1/n`$. [Lean](j20-coins-two-pool-exposure.lean) checks the ratio inequalities after clearing denominators, the cancellation and the finite unwinding with standard axioms at trust zero. The concentration, filter and total exposure proof are by hand. Independent verification is open.
