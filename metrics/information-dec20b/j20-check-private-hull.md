# A direct analytic comparison for tolerant testing with private responses

CHECK · `j20-check-private-hull` · 20 December 2026 · start `903825a51`. I confirm [VALUE (1)](j20-value-private-hull.md) `0b251216d`. With $k$ cells and fixed $`0\lt a\lt b\lt1`$, distinguishing TV at most $a$ versus at least $b$ at success $`2/3`$ takes $`\Theta_{a,b}(k^2/\log^3 k)`$ fresh observations under local privacy parameter one. This applies to uniformity, worst-case known-reference identity and the six-cycle tilt hull. The lower bound permits arbitrary measurable replies chosen through sequentially adaptive channels. The upper bound uses one private bit per observation, public randomness and free processing. Each new user sees one independent draw. No repeated interrogation is allowed.

My prior exposure was the [one-bit comparison](j20-check-one-bit-hull.md) `9480daeb1`, the six-cycle law and the board statement. The pre-read risks were normalization, adaptive conditioning, pilot selection and composite distance. After reading I recorded the circle argument and a direct random-support comparison before testing.

## Changing one unnormalized probability

Keep the other input weights fixed with sum $`S\gt2B`$ and normalize them alone to get the base probability. For an additional raw weight $`u\in[0,B]`$ at a distinguished cell the input is a mixture of the base and that cell with mixing weight $`x=u/(S+u)`$. Include referee coins in the base history. At step $t$ write $`D_t`$ for the density of the difference of distinguished and base output laws relative to the base, with the same history law attached.

All densities here can be taken on the joint history and answer space by the Radon–Nikodym theorem. Integrating over any history event gives $`\mathbb E_0[D_t\mid\mathcal F_{t-1}]=0`$. Local privacy on every channel implies $`|D_t|\le M=e-1`$. The same bound for the difference of two arbitrary output mixtures relative to a third follows because the larger of the first two densities is at most $e$ and the smaller at least the larger divided by $e$. The transcript density under the real perturbation is $`\prod_{t=1}^N(1+xD_t)`$. To see this inductively, first integrate the next conditional kernel against the base history, then multiply by the past likelihood, a measurable function of that history. No independence among the $`D_t`$ is used.

For a transcript test $`|f|\le1`$, continue the expectation as

```math
 F(z)=\mathbb E_0\left[f\prod_{t=1}^N\left(1+\frac{z}{S+z}D_t\right)\right],\qquad |z|\lt S.
```

This is a finite polynomial in the indicated rational function. At $`|z|=2B`$, put $`w=z/(S+z)`$ and $`R=2B/(S-2B)`$. The conditional second moment of a factor equals $`1+|w|^2\mathbb E_0[D_t^2\mid\mathcal F_{t-1}]`$, at most $`1+R^2 M^2`$. Iterating over the squared moduli gives $`|F(z)|\le\exp(NR^2 M^2/2)`$ by Cauchy. This bound is uniform over the adaptive strategy and the fixed other weights.

Two priors on $u$ matching moments through $L$ have raw moment differences of order $j$ bounded by $`B^j`$, since both moments belong to the same interval starting at zero. Cauchy's coefficient bound for $F$ on this circle therefore gives

```math
 \left|\mathbb E_0^{\rm prior}F(u)-\mathbb E_1^{\rm prior}F(u)\right|\le e^{NR^2M^2/2}\sum_{j>L}2^{-j}=2^{-L}e^{NR^2M^2/2}.
```

Here the superscripts denote averaging over the two raw priors. Taking half the supremum proves parent (8) directly. It is unnecessary and generally false that the moments after random normalization coincide.

I also checked the real recurrence (6). Removing the last step leaves a past term and $`D_N`$ times a past term with indices advanced by one. The conditional cross term vanishes. Applying the second-moment bound and Pascal's identity gives the stated binomial coefficients. Distinct monomials need not be orthogonal. In the [exact adaptive example](j20-check-private-hull.py), $`\mathbb E_0[D_1D_2^2]=19/375`$. All three output probabilities at every node have likelihood ratios bounded by $`5/2`$ in both directions. This example would invalidate a proof that dropped every off-diagonal monomial product.

## The two prior regimes and the optimized hull

The support construction follows the idea of [Wu and Yang v2, Lemma 5](https://arxiv.org/pdf/1504.01227v2#page=21). Evaluate at one using the $L$ Chebyshev extrema on $`[d,B]`$ for $`d\gt1/\delta`$, $`B=A_\delta L^2`$. Alternating signs give total absolute interpolation weight

```math
 \cosh\left((L-1)\mathop{\mathrm{arcosh}}\nolimits(1+2(d-1)/(B-d))\right).
```

Taking $`A_\delta`$ large brings this uniformly close to one. The signed error measure has equal positive and negative masses close to one, and annihilates polynomials through degree $`L-1`$. Divide each part by its mass, divide its atoms by their locations, and place the deficit at zero. The resulting laws have mean one and matching moments through degree $L$. The near law has positive probability mass at least $`1-\delta`$ at one, the far law has total nonzero mass at most $`1/d`$. Choose $`\delta\lt\min(a,1-b)`$.

For $K$ independent weights from either prior, the total divided by $K$ tends in probability to one by variance at most $B$ per weight. Before normalization the overlap with uniform of the weights divided by $K$ is the fraction positive. The normalization changes overlap by at most the absolute error of that normalized total. The zero-total case can use any default because its probability vanishes. Thus the uniform distances lie on the required sides with probability tending to one.

Use $`L=\lceil4\log_2 K\rceil`$ and replace one independent raw prior at a time before sampling data. Conditioning only on the other raw weights preserves the changed prior. Their sum is at least $`K/2`$ except with probability $`\exp(-\Omega(K/B^2))`$ uniformly in the hybrid. For $`N\le c_\delta K^2/\log^3 K`$ with sufficiently small constant, the circle exponent is at most $`\log K`$ for large $K$. Summing (8) and the exceptional probabilities over $K$ changes gives vanishing transcript TV. A successful test would separate acceptance probabilities by at least $`1/3-o(1)`$. Taking $`K=k`$ proves the uniform lower bound and hence the worst-reference bound. It gives no claim for each particular reference.

For the hull take $`K=\Theta(k)`$ consecutive fixed-interior cells $I$. No relabeling is needed for these iid priors. The [blockwise comparison](j20-check-one-bit-hull.md#one-null-and-every-sign-assignment) puts uniform on $I$ within vanishing hull distance, which suffices on the near side. For the far prior, let $S$ be its random set of positive weights. For each of the $k$ columns $H$, $`\mathbb E H(S)\le\delta`$ and $`\sum_{i\in I} H(i)^2\le\max_{i\in I}H(i)=O(k^{-1/2})`$. Weighted Hoeffding applied to the independent membership indicators, followed by a union bound at deviation $`k^{-1/8}`$, gives

```math
 \sup_{q\in\mathcal H} q(S)\le\delta+k^{-1/8}
```

with probability tending to one by convexity. The normalized law gives $S$ mass one except on the negligible zero-total event. This event test survives optimization over all mixtures, including those selected after seeing the law. Privacy of the restricted channels follows by restriction of the input alphabet. The same hybrid proof now gives the hull lower bound.

## Upper bound after selection

At fixed public signs $R$ the channel sends a sign $D$ of mean $`R_X/3`$, with likelihood ratio at most two. Averaging over fresh independent signs gives $`Y_i=3DR_i`$ of mean $`p_i`$, square nine and cross expectation zero. These moments need not hold conditional on the current sign vector. They hold conditional on the independent pilot. All error probabilities here average public coins.

With the parent's $`L=\lfloor c\log k\rfloor`$, $`r=\tau L^2/k`$, a sufficiently large pilot of order $`\log k/r^2`$ controls all empirical errors by $`r/4`$ by Hoeffding. At threshold $`r/2`$, selected light cells have mass at most $r$ and at most $`4/r`$ remain heavy. Their fresh clipped empirical estimates have total expected absolute error $`O(1/\sqrt{\log k})`$. The heavy estimate is uniform over the comparison laws by the Lipschitz property of the minimum. Reusing the pilot could bias selected means. In the finite check a zero cell contributes expected value $`-3/2`$ when multiplying its one-sample pilot by the indicator of its own negative sign.

For $`x=p_i/r`$ and $`u=\min(1,q_i/r)`$ the fourth-power sine kernel of the parent has integral of order $`L^3`$ and normalized first absolute and second moments $`O(1/L)`$ and $`O(1/L^2)`$. These follow by splitting at inverse bandwidth and bounding the unnormalized kernel by $`O(\min(L^4,|t|^{-4}))`$. A shift $t$ changes $`(1+\cos\theta)/2`$ by at most $`\sqrt x|t|+t^2/4`$. Hence the light overlap bias sums to $`O(\sqrt\tau+\tau)`$. The even convolution has degree at most $L$ and bounded cosine coefficients. The Chebyshev recurrence after substituting $`2x-1`$ bounds the sum of absolute power coefficients at order $j$ by $`7^j`$ since $`6\cdot7^j+7^{j-1}\le7^{j+1}`$. Thus the polynomial coefficients have sum at most $`C_0^L`$ for a fixed $`C_0`$.

For each degree take products of scaled means across independent groups of $`T=\lceil9/r^2\rceil`$ observations each. Second moments are bounded by $`2^L`$. At different cells and degrees $`h,l`$, the product expectation equals $`x_i^h x_j^l (1-1/T)^{\min(h,l)}`$. In every common group only unequal observation times contribute. This remains exact after conditioning on the pilot. In particular same-degree cross covariances are nonpositive. For a fixed reference, signed coefficients may reverse the sign, but absolute cross covariance is at most $`L/T`$. The parent variance bound follows.

For a flattened hull candidate, all light cells within a bin have the same coefficient at a given degree. Their centered sum has variance at most the light count times $`2^L`$ by the sign just proved. Summing expected absolute values over bins and degrees after bounding the coefficients, even for the data-dependent optimum, costs at most

```math
 r(L+1) C_0^L 2^{L/2}\sqrt{Jk}
 =O_\tau((\log k)^3 k^{-1/8})=o(1)
```

when $`J=O(\sqrt k)`$ and $`(C_0\sqrt2)^L\le k^{1/8}`$. The flattening comparison from `9480daeb1` costs arbitrarily small fixed TV for the candidate alone. Choose this and $`\tau`$ for the fixed desired accuracy, then apply Markov to the remaining uniform errors. The sample count is $`O(\log k/r^2+L/r^2)=O(k^2/\log^3 k)`$. This is a sample guarantee with free processing.

## Scope and tests

[Issartel v1, Theorem 3 (21)](https://arxiv.org/pdf/2611.25063v1#page=15) gives a moment comparison for product mechanisms with independent perturbations within fixed-mass pairs. Here changing one raw weight changes all normalized probabilities and later channels may depend on earlier answers. [Acharya et al. v5, Corollaries 3 and 7](https://arxiv.org/pdf/2007.10976v5#page=7) give the quadratic learning and linear exact-null uniformity benchmarks at privacy one and fixed small error. Positive tolerance and distance to the optimized hull change the comparison. At the concrete $`0.01`$ versus $`0.1`$ promises the paired $`3/4`$ perturbations in `9480daeb1` all remain far. A neighboring flip changes the one-response density relative to its neighbor by $`O(1/k)`$ uniformly at every history, so the KL per flip is $`O(N/k^2)`$. The paired decoding argument gives the quadratic learning lower bound there. The author confirmed these concrete promises are the intended learning comparison. The displayed perturbations alone would not cover far thresholds arbitrarily close to one. This qualification does not change (1).

[Python](j20-check-private-hull.py) checks exact moments of two binomial-parity priors, their nonmatching normalized first moments, 243 ternary transcript leaves at eight complex points and 36 selected pair calculations. Run `python3.13 -B metrics/information-dec20b/j20-check-private-hull.py`. [Lean](j20-check-private-hull.lean) checks the finite complex-factor second moment, bounded moment difference, half-radius sum and covariance sign. At trust zero on Lean 4.19.0 and repository Mathlib, only `propext`, `Classical.choice` and `Quot.sound` occur. Parent Python and Lean replayed. The analytic, asymptotic and general-kernel arguments remain hand proofs. No estimator for other functionals, shrinking-tolerance rate, bit complexity or priority claim.
