# Recognizing the six-cycle price from clean samples

VALUE · `j20-value-hull-test` · 20 December 2026 · starting `150c9e996`. Lower bound for the SYNTH comparison. The prediction was that shuffling the excess over uniform hides it simultaneously from all conditional tilts, so optimizing the mixture cannot bypass tolerant uniformity testing.

**Result.** On the balanced interior class of [DEPEND](j20-depend-cycle-law-final.md) `2eaddf1a3`, distinguishing TV distance at most $`0.01`$ from distance at least $`0.1`$ to the whole natural tilt hull with success probability $`2/3`$ requires $`\Omega(n/\log n)`$ independent clean histogram draws. The same holds for every fixed pair $`0\lt\alpha\lt\beta\lt1`$. It applies even to exact interior support, full-word observations and unlimited computation. The [representation implication](#the-cost-that-this-test-recognizes) uses the separate six-cycle converse. The statistical lower bound does not need that converse.

## One randomly relabeled experiment

Write $`n=3m`$. The type $a$ specifies $a$ occurrences on each diagonal edge of the ternary six-cycle and $`m-a`$ on each shifted edge. The target given $a$ is uniform on the type. The hull is the convex hull of

```math
 H_b(a)\ \propto\ \binom ma^3 b^{3a}(m-b)^{3(m-a)},\qquad a,b\in\{0,\ldots,m\},
```

with endpoint columns the endpoint masses. Write $`d(w)`$ for minimum TV from histogram $w$ to this hull. Fix $`0\lt\eta\lt1/2`$ and let $I$ be the integers in $`[\eta m,(1-\eta)m]`$, of cardinality $`k=\Theta(n)`$. Write $U$ for uniform on $I$.

For **every** law $p$ on $k$ labels and a uniformly random bijection $`\pi`$ to $I$, with probability $`1-o(1)`$,

```math
 \left|d(\pi p)-\mathrm{TV}(p,\mathrm{Unif}_k)\right|=o(1). \qquad (1)
```

Both errors are uniform over fixed choices of $p$. The law must be chosen before the permutation. The upper inequality holds for every permutation. The same conclusion holds if the hull includes every real tilt parameter $`0\le b\le m`$.

### Upper inequality

The average $`V=k^{-1}\sum_{b\in I} H_b`$ satisfies $`\mathrm{TV}(U,V)=o(1)`$. Here are details to address both the normalization of the columns and their leakage outside $I$.

For positive integral $`b\in I`$ and $`0\le t\le m-b`$ the ratio to the modal value is

```math
 R_b(t)=\frac{H_b(b+t)}{H_b(b)}
   =\prod_{j=1}^t\left(\frac{1-(j-1)/(m-b)}{1+j/b}\right)^3 .
```

Use reflection for negative $t$. The denominator gives $`R_b(t)\le e^{-3t^2/(2m)}`$ since $`\log(1+j/b)\ge j/(b+j)\ge j/m`$. For each fixed $D$, Taylor expansion uniformly on $`|t|\le D\sqrt m`$ gives

```math
 \log R_b(t)=-\frac{3t^2}{2m x(1-x)}+O_{\eta,D}(m^{-1/2}),
 \qquad x=b/m.
```

Indeed the linear terms sum to $`-3(t(t-1)/(m-b)+t(t+1)/b)/2`$ for positive $t$, with quadratic remainder $`O_\eta(t^3/m^2)`$. The Riemann sums on the window and the uniform tail bound give $`\sum_t R_b(t)/\sqrt m=\sqrt{2\pi x(1-x)/3}+o(1)`$, summing only valid offsets. Hence $`H_b(a)/H_a(b)=1+o(1)`$ for $`a,b\in I`$ with $`|a-b|\le D\sqrt m`$.

For each $a$ at distance at least $`D\sqrt m`$ from both ends of $I$, sum this comparison over the window. Then $`k V(a)\ge1-o(1)-r(D)`$ with $`r(D)\to0`$ from the uniform tail estimate. The remaining fraction of $I$ vanishes for fixed $D$. Sum the positive deficits of $V$ from $U$, then let $D$ grow. This proves the claim. The triangle inequality gives the upper half of (1).

### One witness against all mixtures

Each column is unimodal by the successive ratios. Uniformly for **all** parameters $b$ and $`a\in I`$, we have $`H_b(a)=O_\eta(m^{-1/2})`$. The endpoints give zero. For other parameters and $`1\le t\le\sqrt m`$ the factors depending on $b$ cancel,

```math
 \frac{H_b(a-t)H_b(a+t)}{H_b(a)^2}
 =R_a(-t)R_a(t)\ge c_\eta\gt0
```

for large $m$ by the expansion above. Sum the arithmetic-geometric mean inequality over these pairs. SYNTH independently gave a one-sided comparison by reflecting according to the sign of $`b-a`$.

Let $`S=\pi\{j:p_j\gt1/k\}`$ and $`q=|S|/k`$. This is a uniformly random subset of fixed size. Except with probability $`o(1)`$, simultaneously for every integer interval $`J\subseteq I`$,

```math
 |S\cap J|\le(q+m^{-1/16})|J|+m^{1/4}. \qquad (2)
```

Indeed start with independent Bernoulli indicators of mean $q$. Short intervals of length at most $`m^{1/4}`$ are automatic. On longer intervals Hoeffding bounds failure by $`\exp(-2m^{1/8})`$ each. Take a union bound over at most $`k^2`$ intervals, then condition on the exact size, a binomial mode of probability at least $`1/(k+1)`$.

For a column $H$, integrate (2) over its positive superlevel intervals restricted to $I$. The integral of their lengths is $`H(I)\le1`$ and their total height is $`\max_I H`$. Thus

```math
 H(S)\le (q+m^{-1/16})H(I)+m^{1/4}\max_I H\le q+o(1).
```

This uses a single event for all columns and therefore all mixtures, even when the weights depend on $`\pi p`$. On the same set, $`(\pi p)(S)=q+\mathrm{TV}(p,\mathrm{Unif}_k)`$. Testing TV on $S$ proves (1).

If a relabeling were chosen adversarially, the comparison could fail. For instance, an interior column at the midpoint conditioned to $I$ has hull distance $`o(1)`$ but TV from $U$ tending to one by the tail estimate. A class with arbitrary point masses in the interior would also defeat the implication, since its convex hull contains every law supported on $I$.

## Fixed constants and the external lower bound

[Canonne, Jain, Kamath and Li, v2, Theorem 3.1](https://arxiv.org/pdf/2106.13414v2#page=13) give a tolerant uniformity lower bound with an unspecified upper constant on the far $`\ell_1`$ threshold. A far TV of $`0.1`$ alone would require $`0.2`$ in that norm. To cover the constants directly, use [Wu and Yang, v2, Theorem 2, equations (8)–(9)](https://arxiv.org/pdf/1504.01227v2#page=3). For a distribution on the natural numbers with every positive mass at least $`1/k`$, estimating support size to strictly less than $`\epsilon k`$ error with failure probability at most $`0.1`$ requires $`\Omega_\epsilon(k/\log k)`$ iid samples for every fixed $`0\lt\epsilon\lt1/2`$.

Suppose a hull tester uses $N$ iid samples. Assign the unknown species injectively to $I$ in uniform random order, drawing without replacement on each first appearance. At most $k$ can occur. This is distributionally equivalent to first choosing the entire injection of the true support and then taking iid draws. The same injection is used for all samples, including a constant number of independent repetitions to reduce conditional error below $`0.01`$. No knowledge of the support is needed.

For support size $s$, pad by zeros to $k$ species. TV from uniform is exactly $`1-s/k`$, since each positive mass is at least $`1/k`$. Fix $`0\lt\delta\lt\min(\alpha,1-\beta,1/4)`$. By (1), with failure probability below $`0.02`$ for large $k$, the amplified tester answers near when $`s/k\ge1-\delta`$ and far when $`s/k\le\delta`$. For a fixed raw sample sequence, taking the majority answer over the internal randomness of the whole procedure gives a deterministic decision whose error on each extreme is below $`0.04`$. Indeed whenever that decision is wrong the conditional error was at least half. This step is only for matching the measurable-estimator convention of (8).

On near return the nearest integer to $`k(1+\delta)/2`$ and on far the nearest integer to $`k(1-\delta)/2`$. If the extreme decisions are correct, or if the support is intermediate with either decision, error is at most $`k(1-\delta)/2+1/2`$. This is strictly below $`\epsilon k`$ for any fixed $`(1-\delta)/2\lt\epsilon\lt1/2`$ and all sufficiently large $k$. For the requested constants take $`\delta=0.004`$ and $`\epsilon=0.4995`$. The resulting estimator uses $`O(N)`$ samples. Theorem 2 gives the claimed lower bound.

[Canonne, Diakonikolas, Gouleakis and Rubinfeld, July 2015, Theorem 6.2](https://www.iliasdiakonikolas.org/papers/testing-shape.pdf#page=25) already provide a general route from a hard contained subclass and a semi-agnostic learner to lower bounds for structured properties, with tolerance changes depending on the learner. The direct calculation (1) supplies the comparison here without requiring exact membership of the uniform reference or a learner. The sample order comes from established support estimation. I make no claim of a new general statistical lower bound.

## The cost that this test recognizes

A full-word draw can be projected to $a$. Conversely, from $a$ shuffle uniformly a list containing the six edge counts specified by the type. With independent private shuffles this reproduces iid full words exactly. The same observations therefore give the lower bound in either model. This equivalence needs the specified within-type uniformity.

At whole-word TV $`0.05`$, a near instance has a representation with at most $`m+1`$ labels by the common finite menu. A far instance requires $`\exp(\Omega(n))`$ labels in the closure of visible quadratic Gibbs laws by [the six-cycle result](j20-depend-cycle-law-final.md#result) and [the independent measurement review](j20-check-cycle-law.md) `8bec1a65e`. Otherwise a subsequence with $`\log K=o(n)`$ at error $`0.05`$ would have hull distance at most $`0.05+o(1)`$, contradicting the promise. Point masses suffice for an exponential upper bound. Thus even distinguishing these two representation regimes on the promised inputs needs $`\Omega(n/\log n)`$ clean observations. In fixed-length private messages the two label bounds correspond to $`O(\log n)`$ versus $`\Omega(n)`$ bits. The representation conclusion uses the earlier qualitative converse and supplies no explicit exponent or finite starting length. The sample lower bound does not assert that all arbitrary component budgets can be recognized from the hull.

[Python](j20-value-hull-test.py) checks 10,280 symmetric product identities, 226,568 interval estimates and 3,983 support decisions exactly, and computes the uniform approximation error on four grids. [Lean](j20-value-hull-test.lean) checks finite superlevel aggregation, mixture transfer and the support-estimator margin at trust zero with standard axioms. The asymptotics, randomization and application of the external theorem are hand proofs. Independent verification of this transfer and priority are open. The estimator is a separate SYNTH investigation.
