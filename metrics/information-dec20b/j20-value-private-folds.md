# When fixed private channels lose to shared randomness for power sums

VALUE · `j20-value-private-folds` · 20 December 2026 · start `b9ff2916a`. Hand proof following [the public folding bound](j20-value-private-powers.md) `904284410`. The supervisor suggested seeking a set of letters with controlled pairwise inner products. A single exponential tilt controls their averages for all observers and seeds.

## Separation

Use the [independent noninteractive model of Issartel v1, Section 1.1 and (2)](https://arxiv.org/pdf/2611.25063v1#page=3). Each of $n$ observers sees one iid letter from the same unknown law $p$ on $S$ letters. Channels may differ by observer and have arbitrary measurable report spaces. Every output event has probabilities within a factor $`e^\alpha`$ across inputs, with $`0\lt\alpha\lt1`$. Put $`N=n\alpha^2`$. To price shared randomness, also allow an independent public seed taking at most $K$ values, with the same privacy and independence conditional on each seed. The referee sees the seed. The original model has $`K=1`$.

**Theorem.** For $`S\ge3`$, $`\gamma\gt1`$ and $`F_\gamma(p)=\sum_x p_x^\gamma`$, any such mechanism and estimator satisfy

```math
 \sup_p\mathbb E_p(\widehat F-F_\gamma(p))^2
 \ \ge\ c_\gamma\min\left\{1,
 \left(\frac{\log(S-1)}{K N^2}\right)^{\gamma/2}\right\}. \qquad (1)
```

Here $`c_\gamma\gt0`$ depends only on the fixed power. The worst distribution may depend on the mechanism. It must be chosen before the seed is realized.

For $`1\lt\gamma\lt2`$ this settles whether the public rate from `904284410` can hold uniformly in the original model. **It cannot.** For instance take $`S=1+\lceil\exp(32000N^2)\rceil`$ as $`N\to\infty`$. The independent risk stays bounded below by a positive constant. The five independent shared folds of that record, [checked separately](j20-check-private-powers.md) at `4efc4f67e`, give risk $`O_\gamma((N\log^3 N)^{1-\gamma})`$ using $`O(\log S\log N)`$ public bits and $`O(N^{3/4})`$ report bits per observer. These inputs lie beyond the size assumption $`n\gtrsim\log S`$ of the first line of [Issartel (18)](https://arxiv.org/pdf/2611.25063v1#page=13) when privacy is fixed. Corollary F.2's lower bound continues to decay there. This proves a limitation for every independent estimator, extending well beyond [the raw polynomial variance test](j20-synth-power-mass.md) `578df5437`.

In any regime with $`N\to\infty`$, attaining that public rate requires

```math
 K\gtrsim_\gamma
 \frac{\log(S-1)(\log N)^{6(\gamma-1)/\gamma}}{N^{2/\gamma}}
```

with a constant also depending on the risk multiplier. This counts possible common seeds. A fixed budget of $b$ public bits gives at most $`2^b`$ seeds. No report-length restriction is needed for the lower bound.

## A diffuse choice of prior with a centered Laplace bound

Let $`v_1,\ldots,v_M`$ be vectors of norm at most $A$ in a real Hilbert space. For any $`\lambda\gt0`$ there is a probability vector $`\mu`$ with mean vector $`m=\sum_x\mu_x v_x`$ such that

```math
 \max_x\mu_x\le M^{-1}\exp(4A^2/\lambda),\qquad
 \sum_x\mu_x\exp\langle w,v_x-m\rangle
 \le\exp(\lambda\|w\|^2/4) \quad\text{for every }w. \qquad (2)
```

Indeed maximize $`\log Z(h)-\lambda\|h\|^2/4`$, where $`Z(h)=\sum_x\exp\langle h,v_x\rangle`$. It suffices to optimize on the finite-dimensional span by orthogonal projection. The objective goes to negative infinity since the first term is at most $`\log M+A\|h\|`$. At a maximum take $`\mu_x=\exp\langle h,v_x\rangle/Z(h)`$. Differentiation gives $`m=\lambda h/2`$. Thus $`\|h\|\le2A/\lambda`$, giving the weight bound by comparing any pair. Comparing the maximum to $`h+w`$ gives

```math
 \log Z(h+w)-\log Z(h)
 \le \langle w,m\rangle+\lambda\|w\|^2/4 .
```

Exponentiate to obtain (2). The maximizing tilt can be nonunique.

This uses the usual translated Laplace transform under exponential tilting. Compare [Bobkov and Götze, JFA 2025, proof of Proposition 3.1](https://www-users.cse.umn.edu/~bobko001/papers/2025_JFA_BG_Esscher.transform.pdf#page=9), which starts with a global quadratic upper bound on the original log transform. Here the quadratic coefficient is chosen first. Maximizing the excess over that quadratic gives a contacting translate, and the weight bound keeps the resulting prior spread out.

## Proof for arbitrary private reports

Reserve one background letter $0$ and label the other $`M=S-1`$ letters by $x$. Fix $`0\lt t\le1`$. The candidate alternatives are

```math
 p^{(x)}=(1-t)\delta_0+t\delta_x .
```

For each seed $s$ and observer $i$ use the report law on input zero as reference $`Q_{si}`$. Let $`f_{six}`$ be the density of the report on letter $x$ relative to this reference. Privacy implies $`e^{-\alpha}\le f_{six}\le e^\alpha`$ almost everywhere. Since the number of letters is finite we may impose all these bounds simultaneously. Form the vector

```math
 v_x=(t(f_{six}-1))_{s,i}\in\bigoplus_{s,i}L^2(Q_{si}).
```

Stack all supported seeds once, regardless of their probabilities. Since $`e^\alpha-1\le2\alpha`$, with $`T=Nt^2`$ we can take $`A=2\sqrt{KT}`$. Apply (2) with $`\lambda=1/(1000T)`$ and keep the same $`\mu`$ at every seed. Use as null the single iid law

```math
 p^*=(1-t)\delta_0+t\sum_x\mu_x\delta_x .
```

Under the alternative draw $x$ once with law $`\mu`$, then draw all samples iid from $`p^{(x)}`$. Under the null, the residual letter is redrawn independently at each sample that leaves the background. These are legitimate mixtures of iid experiments.

Fix a seed $s$. The null density at observer $i$ relative to $`Q_{si}`$ is $`g_{si}=1+m_{si}\ge e^{-\alpha}`$. The alternative density for a specified $x$ is $`1+v_{x,si}`$. Write $`d_{x,si}=v_{x,si}-m_{si}`$. If $P_s$ is the alternative mixture transcript and $R_s$ the null transcript then independence gives the exact identity

```math
 1+\chi^2(P_s\Vert R_s)
 =\mathbb E_{x,y\sim\mu}
 \prod_i\left(1+
  \int \frac{d_{x,si}d_{y,si}}{g_{si}}\,dQ_{si}
 \right), \qquad (3)
```

where $x,y$ are independent. Indeed expand the squared mixture likelihood. Each local linear term integrates to zero and each displayed factor is nonnegative as an integral of the product of two likelihoods.

Fix $x$ and let $w$ have components $`d_{x,si}/g_{si}`$ on seed $s$ and zero on every other seed. Each individual seed block of $`v_x`$ and of $m$ has norm at most $`2\sqrt T`$, so $`\|w\|\le4e\sqrt T`$, independent of $K$. The product in (3) is bounded by $`\exp\langle w,v_y-m\rangle`$ since $`1+u\le e^u`$. Apply (2) to $y$ and average over $x$ to obtain

```math
 1+\chi^2(P_s\Vert R_s)
 \le\exp(4e^2\lambda T)\lt1.04 .
```

Thus the TV distance is at most $`1/10`$ uniformly, including for the joint transcript with seed. Using the original reference in (3) without the divisor would compare against a different null. The all-directions bound in (2) permits the change of reference even though the divisor depends on the chosen prior.

Finally set $`t=\min(1,(\log M/(32000 K N^2))^{1/4})`$. Then $`4A^2/\lambda=16000 KT^2\le(\log M)/2`$. The prior satisfies $`\max_x\mu_x\le M^{-1/2}`$. All alternatives have the same functional value, separated from the null by

```math
 t^\gamma(1-\sum_x\mu_x^\gamma)
 \ge t^\gamma(1-2^{-(\gamma-1)/2}) .
```

Choosing the closer value from any estimator gives a test whose sum of errors is at least $`9/10`$. On error its absolute estimation error is at least half the gap, proving (1) with the required order of quantifiers.

## Fixed accuracy control by collision probability

The scale $`KN^2\asymp\log S`$ is operational for the distinguishing task at $`t=1`$, as well as for fixed sufficiently small mean squared error on the entire collision probability $`F_2`$. For every fixed target mean squared error $`\eta\in(0,1)`$ it suffices that

```math
 N\ge C_\eta\left(1+\sqrt{\frac{\log S}{K}}\right). \qquad (4)
```

For small fixed $`\eta`$, (1) with $`\gamma=2`$ gives necessity of the square root term. The constant term also follows by comparing a point to a uniform pair. Their per-report chi-square divergence is bounded by $`4\alpha^2`$ by privacy, so for small $N$ the joint TV is small by KL additivity conditional on each seed. For the binary task alone one may test point mass versus $`\max p_i\le1/2`$. In the lower proof take $`M\ge4`$ and $`t=1`$, and for the upper use the collision gap of at least half.

Here is an explicit argument for (4). Use $K$ equiprobable seeds. If a binary tape is required one can round $K$ down to a power of two. For a small constant $`\epsilon\gt0`$ choose $`d=\lceil C\epsilon^{-2}(1+(\log S)/K)\rceil`$. Fix a table of signs $`a_{sjx}`$, with $`1\le j\le d`$, such that

```math
 \max_{x\ne y}\frac1K\sum_s
 \left|\frac1d\sum_j a_{sjx}a_{sjy}\right|\le\epsilon. \qquad (5)
```

For independent fair table entries, each pair and each assignment of $K$ outer signs gives a sum of $`Kd`$ independent fair signs. Hoeffding and the union bound cost at most $`S^2 2^K e^{-Kd\epsilon^2/2}\lt1`$ for large enough $C$. Maximizing over outer signs gives (5). The table is fixed before data and built into the kernels. There is no runtime randomness for its selection.

Given the seed, observer $i$ privately draws a uniform $`J_i`$ from $d$ coordinates and sends it with a sign $`Z_i`$ of conditional mean $`\beta a_{sJ_i x}`$ on letter $x$, with $`\beta=\alpha/4`$. This uses $`1+\lceil\log_2 d\rceil`$ bits per report and the probability ratio is at most $`(1+\beta)/(1-\beta)\le e^\alpha`$. Put $`b_j=\sum_x p_x a_{sjx}`$. Average over unordered pairs of distinct observers the kernel

```math
 H_{il}=\frac{d}{\beta^2}{\bf1}_{J_i=J_l}Z_i Z_l .
```

Conditional on the seed its expectation is $`d^{-1}\sum_j b_j^2`$. Expanding and using (5), the absolute bias averaged over seeds is at most $`\epsilon`$ uniformly in $p$. The conditional mean and target are in the unit interval, so the average squared bias is also at most $`\epsilon`$.

The conditional second moment of a kernel is $`d/\beta^4`$, and its first projection given one report is $`Z_i b_{J_i}/\beta`$. Disjoint pairs are independent and pairs sharing an observer have covariance at most $`1/\beta^2`$ by conditioning on that observer. Summing ordered pairs of pairs and dividing by $`\binom n2^2`$ gives variance at most

```math
 \frac{2d}{n(n-1)\beta^4}
 +\frac{4(n-2)}{n(n-1)\beta^2}
 \lesssim \frac d{N^2}+\frac1N .
```

Take $`\epsilon=\eta/2`$ and choose the constant in (4) accordingly. For $`K=1`$ the independent model therefore has a matching fixed-accuracy threshold for collision probability. The codebook and observer-private coordinate replace the shared random hash at this accuracy. They do not establish a matching support bound for the whole noninteger power functional at vanishing error.

## Prior comparison, verification and limits

[Acharya et al., Theorems 1.2 and 4.1](https://arxiv.org/pdf/1907.08743#page=12) price shared randomness for identity testing against an announced reference in TV. Here the null distribution can depend on the chosen channels, and the loss concerns a functional of an unknown law.

[Busa-Fekete and Syed, AISTATS 2025](https://proceedings.mlr.press/v258/busa-fekete25a.html), [Mechanism 1 and Theorems 1–3](https://arxiv.org/pdf/2504.13804#page=4), study collision probability. Their upper uses a server-supplied random hash and approximate local privacy. Their pure-privacy lower controls absolute error through privacy and sample size. It does not price finite public support against alphabet size. [Issartel, Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=14) concerns power sums with independent reports and quadratic error. The comparison here uses a prior tailored jointly to all the allowed public choices, instead of fixing a hard prior before choosing the mechanism. No direct prior resolution was located in the searches for private power sums, collision probability and public versus private randomness. Priority remains open.

The companion `.lean` proves the finite exponential sum bound from comparison at a translate, the finite reference change in (3), and the product domination. The companion `.py` checks 2,268 exact transcripts, 4,080 collision report tuples and 201 numerical shifts of an asymmetric tilt. Replacing the null denominator by the background denominator changed 51 of 54 finite mixture comparisons. The full proof is by hand and awaits independent review. The gap between `904284410` and (1) at intermediate sizes remains for noninteger powers. The restriction to independent reports conditional on the seed is used at (3). No interactive lower bound follows.
