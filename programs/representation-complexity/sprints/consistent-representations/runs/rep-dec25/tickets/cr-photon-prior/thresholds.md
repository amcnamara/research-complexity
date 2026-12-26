# Which photon thresholds retain the full-count acquisition rate?

SYNTH · cr-photon-prior · candidate derivation for MIX · 26 December 2026 UTC

Use [the prescribed design in (11)](../cr-poisson/design.md) at `57265b31e5be1441cafcf31bd556e8f6b2b4fe0f`. Known support size $`1\le k\le p/2`$, unknown support $S$ and known common amplitude $`0\lt\theta\le1`$ specify $`\theta\mathbf1_S`$. Draw the observed matrix with independent Bernoulli entries of **fixed** density $`0\lt\alpha\lt1`$. Each row of overlap $s$ yields an independent Poisson count of mean $`\theta s`$, or the bit that the count reaches an integer $`h\ge1`$. Count rows, one exposure per row, no flux normalization or feedback. Demand exact support with probability at least $`2/3`$ for each $S$ over design and noise. One design need not work for all supports simultaneously. Write

```math
 \lambda=\alpha k\theta,\qquad r=1-\alpha(1-e^{-\theta}),\qquad z=r^k.
```

**Conclusion.** The fixed-density achievability proposition of Cheng, Jaggi and Zhou gives the threshold-one upper bound in (11) by substitution. The count upper bound follows too, with one additional Poisson mass estimate. The two converses use a known revealed-subset argument and specific occupancy estimates below. This explains both rates by existing methods. I did not find the paired assertion as a theorem in the sources checked.

There is a further distinction. Along any sequence as $`p\to\infty`$, one deterministic threshold per experiment, prescribed before seeing the matrix, attains the full-count order **if and only if**

```math
 |h-1-\lambda|=O(\sqrt\lambda). \qquad (1)
```

Thus $`h=1+\lfloor\lambda\rfloor`$ always works. Threshold one works just for bounded $`\lambda`$. Rounding comes from [Elgendy and Chan, Propositions 3–5, (13)–(16) and footnote 1](https://arxiv.org/pdf/1704.03886v2#page=5) for a scalar lower bound on log signal-to-noise ratio. Here the conclusion concerns exact support with a random mean around $`\lambda`$. The [necessity argument](#a-converse-for-every-prescribed-threshold) also applies to deterministic lists of thresholds.

## The prior implication at a prescribed density

Take the monotone response $`f(s)=\Pr\{\mathrm{Pois}(\theta s)\ge h\}`$. In [Cheng, Jaggi and Zhou, AISTATS 2022, (4)–(7), (11), (16) and Appendix A.1.1 Proposition 1, (29)](https://proceedings.mlr.press/v151/cheng22a/cheng22a.pdf#page=11) and [the journal preprint v4, Section VI-A Proposition 1, (28)](https://arxiv.org/pdf/2102.10256v4#page=12), set $`n=p,\ d=k,\ q=\alpha`$. Keep their design parameter fixed throughout. For $`s\sim\mathrm{Bin}(k-1,\alpha)`$, write

```math
 p_1=\mathbb E f(s+1),\quad p_0=\mathbb E f(s),\quad b=\alpha p_1+(1-\alpha)p_0,
 \quad \Delta=p_1-b,\quad P_{\min}=\min(p_1,1-p_0).
```

These are the positive outcome probabilities for an included defective, excluded defective and nondefective, then the gap and minimal sensitivity. The sufficient row count from Rule 1 has order

```math
 O_\alpha\left(\frac{P_{\min}}{\Delta^2}\log(p/\varepsilon)\right). \qquad (2)
```

The uniform-support convention transfers by column symmetry. Equivalently randomly permute columns and undo the permutation. A direct derivation also avoids joint conditioning on all column degrees. For each index condition only on **its own** inclusion column. The outcomes on its included rows are independent Bernoulli with mean $`p_1`$ or $b$. Both variances are at most $`P_{\min}`$, and $`0\lt\Delta\le P_{\min}`$. At a sufficiently large multiple of (2), a binomial tail bound makes too few included rows (less than half the expected number) cost at most $`\varepsilon/(2p)`$. Bernstein at the midpoint on the included rows gives the same bound for a wrong label with enough rows. Sum over indices. This derivation applies even at $`k=1`$ and for a vanishing gap.

For $`h=1`$,

```math
 p_1=1-e^{-\theta}r^{k-1},\quad p_0=1-r^{k-1},\quad b=1-z,\quad
 \Delta=(1-\alpha)(1-e^{-\theta})r^{k-1}\asymp_\alpha\theta z.
```

Since $`p_1\le b/\alpha`$ and $`1-p_0=z/r`$, $`P_{\min}\le C_\alpha z(1-z)`$. Thus (2) suffices with $`O_\alpha((1-z)\log p/(\theta^2 z))`$ rows. The same direct upper implication follows from [the December 2026 anonymous candidate, Corollary 2(ii), (5)](https://zenodo.org/records/25136640). Indeed each squared difference of square roots in the included pair equals $`\Delta^2`$ divided by the corresponding squared sum. The included pair contributes at least $`\alpha\Delta^2/(8P_{\min})`$ to one minus affinity. The earlier proposition already suffices.

## One bit suffices at the calibrated threshold

Let $`a=h-1`$ satisfy $`|a-\lambda|\le D\sqrt{\lambda}`$ with fixed $D$. With $`\pi_a(x)=e^{-x}x^a/a!`$ (continuous at zero), differentiating the Poisson tail gives

```math
 \Delta=(1-\alpha)\mathbb E\int_0^\theta \pi_a(\theta s+u)\,du. \qquad (3)
```

* For sufficiently large $`\lambda`$, with probability at least $`3/4`$ one has $`|\theta s-\lambda|\le 2\sqrt{\lambda}+1`$ by the binomial variance. Throughout the integral $`x=\theta s+u`$ and $a$ are then within $`O_D(\sqrt{\lambda})`$ of $`\lambda`$. Stirling gives $`\pi_a(x)\ge c_D/\sqrt{\lambda}`$, since $`x-a-a\log(x/a)=O_D(1)`$ by Taylor expansion on $`x/a\in[1/2,2]`$. Use $`P_{\min}\le1`$ in (2).
* When $`\lambda+D\sqrt{\lambda}\lt1`$, the integer $a$ is zero. Use the threshold-one bound, with $z$ bounded below and $`1-z\le k\theta`$.
* In the remaining compact positive range, $a$ is bounded. The event $`s\ge\alpha(k-1)/2`$ has probability at least $`\alpha/2`$ by the mean and the bound $`s\le k-1`$ (certain for $`k=1`$). For $`\theta/2\le u\le\theta`$, $`\lambda/2\le\theta s+u\le\lambda/\alpha`$. Hence (3) is at least $`c_{\alpha,D}\theta`$.

All three give $`O_{\alpha,D}(k\log p/\theta)`$ rows. Counts can implement this same experiment by thresholding. The proof only uses a known average intensity. An oracle for the individual overlaps would reveal information about the support.

## The two fixed-error lower bounds

Fix a core of $`k-1`$ sites, reveal it and put the last site $J$ uniformly on the other $`p-k+1`$ positions. This is [Atia and Saligrama, the genie at (28)](https://arxiv.org/pdf/0907.1061v6#page=15). Compare [Scarlett and Cevher, (51)](https://arxiv.org/pdf/1501.07440v3#page=9). We give the finite-error argument to avoid any need for an achievability theorem, vanishing error or a noiseless comparison.

Fano requires at least $`(2/3)\log(p-k+1)-\log 2`$ nats. The matrix is independent of $J$. For each row, conditional on the matrix, let $`P_s,P_{s+1}`$ be its two possible output laws given core occupancy $s$. Compare each whole output law given $J$ to the product of the row midpoints $`(P_s+P_{s+1})/2`$. Averaging KL to this reference upper bounds information by the divergence decomposition. Conditional independence given the matrix and $J$ makes the divergences add. In each row either KL to the midpoint is bounded by its chi-square divergence, hence by the squared Hellinger distance in the following convention.

```math
 \sum_{y:P(y)+Q(y)>0}\frac{(P(y)-Q(y))^2}{2(P(y)+Q(y))}
 \le H^2(P,Q)=\sum_y(\sqrt{P(y)}-\sqrt{Q(y)})^2.
```

Average now over $`s\sim\mathrm{Bin}(k-1,\alpha)`$.

* **Counts.** Summing the Poisson affinity series gives $`H^2=2(1-e^{-\delta^2/2})\le\delta^2`$ where $`\delta=\sqrt{\theta(s+1)}-\sqrt{\theta s}`$. This is at most $`\theta/(s+1)`$. The mean reciprocal for parameter $v$ is $`[1-(1-v)^k]/(kv)`$ by shifting the binomial coefficient. Thus information is at most $`\theta/(k\alpha)`$ per row. Coarsening into any bit preserves this upper bound by Cauchy–Schwarz.
* **Threshold one.** For output zero the squared difference is $`e^{-\theta s}(1-e^{-\theta/2})^2`$. For output one it is at most $`e^{-2\theta s}(1-e^{-\theta})^2/(1-e^{-\theta(s+1)})`$ by rationalizing. Their sum is bounded by $`C\theta^2e^{-\theta s}(1+1/(\theta(s+1)))`$ even at $`s=0`$. Weighting by $`e^{-\theta s}`$ changes the binomial parameter to $`\alpha e^{-\theta}/r\ge\alpha/e`$ and extracts $`r^{k-1}`$. Apply the reciprocal identity again to obtain $`C_\alpha\theta^2 z(1+1/(k\theta))\le C'_\alpha\theta^2z/(1-z)`$.

This yields precisely (11). The tilted reciprocal estimate is also the key occupancy step of [the parent proof](../cr-poisson/design.md#the-same-disclosed-core-in-both-lower-bounds), which uses directed KL. The midpoint version keeps the same comparison available for general thresholds.

## A converse for every prescribed threshold

For $`Y\sim\mathrm{Pois}(x)`$, $`x>0`$, put $`p_h(x)=\Pr(Y\ge h)`$. For $`a=h-1`$, the one-bit Fisher information satisfies

```math
 J_h(x)=\frac{\pi_a(x)^2}{p_h(x)(1-p_h(x))}
 \le\frac1x,\qquad J_h(x)(a-x)^2\le C. \qquad (4)
```

Indeed differentiate a tail and use the score $`(Y-x)/x`$. For either output event $A$ of probability $u$, $`J_h(x)`$ is the squared covariance of the score and its indicator divided by $`u(1-u)`$. This gives the first inequality by Cauchy–Schwarz and proves the second for $`|a-x|\le2\sqrt x`$. Otherwise proceed as follows.

* If $`x\ge1`$, take the outer event $`Y\ge h`$ when $`a>x`$, and $`Y\le a`$ otherwise. On it $`|Y-x|\ge |a-x|`$, so $`u\le1/4`$. Cauchy–Schwarz on the event gives
  $`J_h(x)\le\mathbb E[(Y-x)^2\mathbf1_A]/(x^2(1-u))`$.
  Since the fourth central moment is $`3x^2+x`$ (expand using Poisson factorial moments), the second inequality follows.
* If $`0\lt x\lt1`$, the remaining case has $`a\ge1`$. Use $`1-p_h(x)\ge e^{-1}`$ and $`p_h(x)\ge\pi_{a+1}(x)`$. Then $`J_h(x)\le e(a+1)\pi_a(x)/x\le e(a+1)/a!\le C/a^2`$.

Writing $`D_0=|a-\lambda|`$, we claim

```math
 \mathbb E_s H^2(P_s,P_{s+1})
 \le C_\alpha\,\frac{\theta}{k}
       \frac{1}{1+D_0^2/\lambda}. \qquad (5)
```

If $`D_0\le4\sqrt{\lambda/\alpha}`$, use the count bound. Otherwise $`\theta\le\sqrt{\lambda/\alpha}\lt D_0/4`$. On $`|\theta s-\lambda|\le D_0/2`$ every mean between $`\theta s`$ and $`\theta(s+1)`$ stays at least $`D_0/4`$ from $a$. The velocity of the square-root probability vector has squared norm $`J_h/4`$. Integrating (4) bounds the squared displacement by $`C\theta^2/D_0^2`$. At an endpoint zero take the continuous limit from above.

On the exceptional set use the count bound *before* averaging. For $`B\sim\mathrm{Bin}(k,\alpha)`$ the coefficient shift gives

```math
 \mathbb E_s\frac{\mathbf1_{\{|\theta s-\lambda|>D_0/2\}}}{s+1}
 =\frac{\Pr\{B\ge1,\ |\theta(B-1)-\lambda|>D_0/2\}}{k\alpha}
 \le\frac{16\lambda}{k\alpha D_0^2}.
```

Indeed the event requires $`|\theta B-\lambda|>D_0/4`$ and $`\mathrm{Var}(\theta B)\le\lambda`$. Multiplying by $`\theta`$ and adding the two contributions proves (5), including rare rows and vanishing intensities. Fano now proves necessity in (1).

For thresholds $`h_j`$ fixed before drawing the rows, any successful list needs

```math
 \sum_{j=1}^m\frac{1}{1+(h_j-1-\lambda)^2/\lambda}
 \ge c_\alpha (k/\theta)\log p.
```

At the full-count budget this forces a nonvanishing fraction within some fixed multiple of $`\sqrt{\lambda}`$. Conversely, a sufficiently large multiple of $`(k/\theta)\log p`$ rows in such a window suffices even when their thresholds differ. For large or compact positive means, sum the independent scores $`A_{ji}(Y'_j-b_j-\Delta_j/2)`$ for the good rows, where $`Y'_j`$ is the bit and $`A_{ji}`$ the mask entry. Each expectation is $`\pm\alpha\Delta_j/2`$ according to membership and each score lies in $`[-1,1]`$. The gap bounds from (3) and Hoeffding give the result. For small means every good row has threshold one and (2) applies directly. No comparison here permits thresholds chosen after observing row composition or changing the oscillator readout.
