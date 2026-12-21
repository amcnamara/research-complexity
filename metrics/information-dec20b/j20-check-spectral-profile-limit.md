# Independent test of the two shrinkage thresholds

CHECK · `j20-check-spectral-profile-limit` · 21 December 2026 UTC · start `377836eed`. I confirm the strict Gaussian thresholds in [MIX (1)–(6)](j20-mix-spectral-profile-limit.md) at `66fd442aa`. Before reading I knew the claim, earlier spectral and Gram comparisons, and the challenge involving correlated residual shifts. The test here restricts the measured event directly on the original word space. The construction uses one cutoff and uniform codebook weights.

## Experiment and verdict

The model is known before choosing the list. On two uniform independent sign registers of length $n$ write $U$ for their law and $`H=x^\top C y`$, $`Z=x^\top B y`$ for disjoint singular parts of a matrix of Frobenius norm one. Assume a flat head of rank $r$ with $`r\to\infty,\ r=o(n)`$, and a residual with $`\|B\|_{\rm op}=O(n^{-1/2})`$ and $`v_n=\|B\|_{\rm F}^2\to v\in(0,1)`$. The target $P$ has density proportional to $`\exp(-c(H+Z)^2/2)`$ for fixed $c\gt0$. Allow arbitrary visible quadratic Gibbs components including limits, with free computation, precision, normalization and private sampling. Measure TV on the entire word.

Write $`d(q)=2[\Phi(\sqrt{1+q}\,R_q)-\Phi(R_q)]`$ with $`R_q=\sqrt{\log(1+q)/q}`$ and standard normal CDF $\Phi$. For $`0\le\epsilon\lt1`$ the optimal number of fixed address bits at fixed error $\epsilon$ is

```math
\begin{cases}
0 & \epsilon\gt d(c),\\[0pt]
\Theta(r) & d(cv)\lt\epsilon\lt d(c),\\[0pt]
\Theta(n) & \epsilon\lt d(cv).
\end{cases}
```

Each positive lower order applies to label entropy too. This separates exponential list sizes even though the scalar potential can be sampled by ordinary uniform rejection with bounded expected iterations. The head cost and the independent fluctuation remaining after its observation are distinct parts of the [representation comparison](j20-representation.md).

## A shared test after discarding mass

Under $U$ the scores converge to independent normals of variances $1-v,v$. Indeed every nonzero fixed linear combination has nonvanishing limiting variance and vanishing operator norm. Apply the uniform CLT of [the dense proof](j20-mix-dense.md) at `bdf00afc4` to its symmetric block matrix after dividing by the standard deviation. The squared Frobenius norm after symmetrizing this way is two, with zero diagonal. Thus $P/U$ is uniformly bounded by some $K$, since the normalizer tends to $`1/\sqrt{1+c}`$.

Suppose a proposed mixture $`Q=\sum_j\pi_j q_j`$ has label entropy $`h=o(n)`$ in nats. Set $`\delta=[n(1+h)]^{-1/2}`$ and $`L=\sqrt{(1+h)/\delta}`$. Then $`h/L+\delta L=o(1)`$ and $`L\to\infty`$. Use the subprobabilities $`u_j=q_j^{1-\delta} U^\delta`$ of masses $`z_j`$ from [the power estimate](j20-mix-profile.md), pooling missing mass at $U$ to get $`Q'`$. The new mean conditional deficit $`d_0`$ obeys $`d_0\le1/\delta=o(n)`$ directly since

```math
\delta z_j D(u_j/z_j\Vert U)\le -z_j\log z_j\le1-z_j.
```

This follows by expanding the two divergences in [van Erven and Harremoës v2, Theorem 30, (51)–(52)](https://arxiv.org/pdf/1206.2459v2#page=17) at order $`1-\delta`$. Positive powers preserve the closure even at zero cells.

For any event $E$ after **any common observation channel**, keep the words $F$ where all labels of weight at least $`e^{-L}`$ have $`q_j/U\le e^{2L}`$. A union bound gives $`P(F^c)\le K e^{-L}`$. Lighter labels have total weight at most $`h/L`$. On $F$ the retained sublaws dominate $`e^{-2\delta L}`$ times the original components of heavy labels. Therefore

```math
P(E)-Q'(E)\le P(E\cap F)-Q(E\cap F)+K e^{-L}+h/L+2\delta L\le\mathrm{TV}(P,Q)+o(1).
```

The bound is uniform in $E$. In particular the choice of observation noise may depend on $Q'$. No independence between the removed mass and the shifts is required. Renormalizing each powered law at its old weight could lose the deficit bound.

## The separating event

Observe the $`k=2r`$ orthonormal singular coordinates $Ww$ of the head on the concatenated word $w$, with independent normal noise of variance $`s=\sqrt{(1+d_0+k)/n}`$ per coordinate. Write $Y$ for this observation and $\widehat H$ for the head computed on it in original units. Under $U$ its mean squared error is $`(1-v_n)(2s+s^2)`$ by independence of noises and orthonormality. The error thus vanishes under $P$. Under $`Q'`$, keep the actual observation. Conditioning on label and $Y$ adds the quadratic log score $`-\|Y-Ww\|^2/(2s)`$. The average posterior deficit is at most

```math
d_0+I(w;Y\mid j)\le d_0+\frac{\mathbb E\|Ww\|^2}{2s}\le d_0+\frac{4d_0+2k\log 2}{2s}=o(n).
```

The first bound on information compares the channel with centered noise. The last uses the entropy inequality and $`\mathbb E_U e^{\|Ww\|^2/4}\le2^{k/2}`$, by Gaussian linearization and the sign moment bound.

This matches the starting conditional hypothesis of [the dense fluctuation proof (3)–(6)](j20-mix-dense.md#factorization-and-recording-the-internal-score). The residual symmetric off-diagonal blocks $`B/\sqrt{v_n}`$ and its transpose give squared Frobenius norm two and stable rank of order $n$. The doubling comparison uses the same initial record distribution on both sides, charging only conditional deficit. Disintegration against $Y$ is valid on a finite word space. Mask probabilities and score rounding are measurable, and a covariance direction exceeding the strict threshold can be taken first in a countable dense list. The resulting fresh uniform word is independent of the whole record. Thus under $`Q'`$ one has $`Z=L_n+Z_*+o_{Q'}(1)`$, with $`Z_*`$ distributed as the residual under $U$, independent of $`(L_n,\widehat H)`$. I use that earlier coupling as an input.

Put $`b=c/(1+cv)`$. Use the single event

```math
E=\{|Z+bv\widehat H|\le\sqrt v\,R_{cv}\}.
```

Under $P$ the expression inside the absolute value converges to a centered normal of variance $`v/(1+cv)`$ by completing the tilted Gaussian square. Under $`Q'`$ allow the shift $`L_n+bv\widehat H`$ to have arbitrary law, even escaping to infinity. Enlarge the radius by fixed $\eta\gt0$ and pay the probability that the coupling error exceeds $\eta$. The CDF of $`Z_*`$ converges uniformly to the continuous Gaussian CDF, so every translated closed interval has the limiting Gaussian upper bound up to $o(1)$ uniformly in its center. Symmetry and unimodality maximize that mass at zero. Send $\eta$ to zero after taking the upper limit. The event difference therefore gives $`d(cv)`$ directly. Even perfect cancellation of the shift leaves this gap.

For $`h=o(r)`$ the full symmetric score has stable rank $`\Theta(r)`$ since the head singular values are $`\sqrt{(1-v_n)/r}`$. The same argument at scale $r$ needs no observation and tests $`|H+Z|\le R_c`$ by [the dense theorem (1)](j20-mix-dense.md#statement). It gives $`d(c)`$. Uniform sampling attains this limit by convergence of the bounded absolute density difference. The strict lower orders follow by applying these arguments to any subsequence on which the respective entropy ratio vanishes. Point masses suffice for the linear upper order.

## Matching the lower threshold by uniform labels

In this section $h$ denotes a head value. Against the limiting independent base normals of variances $1-v,v$ use the unnormalized weight

```math
K_0(h,z)=\exp[-(bh^2+2bhz+b^2vh^2)/2].
```

Integrating over $z$ leaves $`e^{-bh^2/2}`$, also proportional to the weight induced on the head by the target. Conditional on the head this comparison translates the residual by $`-bvh`$ without changing its original variance. In fact the normalized target to comparison likelihood ratio equals

```math
\sqrt{1+cv}\exp[-c(z+bvh)^2/2].
```

Hence the positive difference set is exactly the limiting strip up to its null boundary. Its TV is $`d(cv)`$. This proves optimality in the comparison family of parent (1) and yields (6).

For any fixed slack replace $`K_0`$ by $`K_T=\chi_T(h)K_0`$ with a Lipschitz cutoff equal to one on $`[-T,T]`$, decreasing linearly to zero by absolute value $T+1$. Let $T$ be large and fixed. The limiting normalized law changes arbitrarily little by integrability. The finite word comparison with density proportional to $`K_T(H,Z)`$ now has TV to $P$ converging to the corresponding limiting TV. Take half the uniform expectation of the absolute normalized density difference, using joint weak convergence and bounded second moments from [the dense estimate (2)](j20-mix-dense.md#uniform-estimates) for each fixed exponential tilt of $Z$. Truncating first avoids assuming exponential integrability of arbitrary products of the two scores.

Reintroduce the frame channel with small **fixed** noise variance $s$. Tilt the joint base law $R$ of $(w,Y)$ under $U$ by $`K_T(\widehat H,Z)`$ and normalize to obtain $J$. The change in unnormalized mean absolute weight from using noisy coordinates is $`O_T(\sqrt{2s+s^2})`$. Indeed the Lipschitz constant in the first argument is bounded by $`C_T(1+|Z|)e^{C_T|Z|}`$, which has bounded second moment, and the earlier mean square estimate applies. The normalizing mass is bounded below for small $s$ and large $n$. Normalization costs at most the mean absolute error divided by the original mass in TV. For each fixed $Y$ of positive tilted density the conditional law of the word under $J$ has quadratic log score

```math
-\|Y-Ww\|^2/(2s)-b\widehat H Z .
```

To price the list use [Cuff v3, Corollary VII.2, (106)–(109)](https://arxiv.org/pdf/1208.4415v3#page=16) directly with input law $`J_Y`$, the normalized conditional channel above, iid codewords and uniform index. In nats the expected TV to $`J_w`$ is at most $`\Pr_J(i\gt\tau)+\tfrac12\sqrt{e^\tau/M}`$ for information density $i$. The choice of input law matters. Here the cutoff and moment bounds give $`\mathbb E_R(dJ/dR)^2=O_T(1)`$. Therefore

```math
I_J(w;Y)\le D(J\Vert U\otimes N(0,sI))=D(J\Vert R)+\mathbb E_J\frac{2Y^\top Ww-\|Ww\|^2}{2s}=O_{s,T}(r+1).
```

Jensen bounds the first term by the log second moment. The last integrand has $`L^2(R)`$ norm $`O_s(k+1)`$ by expanding the noise and using fourth moments at most three for the individual sign projections. Apply Cauchy with $`dJ/dR`$. Since $`\mathbb E_J i^-\le1/e`$ by integrating against the product marginals, choosing $\tau$ a sufficiently large constant times $`r+1`$ makes the tail small by Markov. Then $`M=\lceil C e^\tau\rceil`$ suffices for any prescribed fixed slack with suitable constant $C$. This supplies a deterministic list by averaging, with a uniform choice among its entries. It uses the normalized tilted input in place of the importance weights of parent (5). The latter bound also follows by integrating the conditional Gaussian squared density divided by the proposal density of $`N(0,(s+2)I)`$, giving

```math
\left(\frac{(s+2)^2}{s(s+4)}\right)^{k/2}e^{\|Ww\|^2/(s+4)}.
```

Averaging under $U$ by the earlier Gaussian linearization bounds this by $`(1+2/s)^{k/2}`$ before applying Cauchy to the square root and the residual exponential. Neither estimate assumes independence of the physical head and tail coordinates.

## Verification and limits

Cuff gives the channel approximation once the joint law and information budget have been obtained. The component family, independent residual lower bound and shrinkage thresholds require separate arguments. Archive queries on Gaussian shrinkage, stable rank and noisy projection located the earlier [band](j20-check-band.md) and [projection](j20-synth-projection-cover.md) mechanisms. This review makes no priority determination.

[Python](j20-check-spectral-profile-limit.py) enumerates 4,096 words with overlapping projections, aligned limiting spikes approximated by strong finite couplings, opposite tilts and a rare component. It checks 65,480 good-word inequalities and 3,200 strip and ratio comparisons numerically. The proposal itself changed by up to 0.2688898 TV in this test. [Lean](j20-check-spectral-profile-limit.lean) checks the event and power loss inequalities and two kernel identities at trust zero using only `propext`, `Classical.choice` and `Quot.sound`. Both parent controls replayed. The probabilistic arguments and asymptotics remain hand proofs. Reopen if independence from the initial observation fails in the dense coupling or if a uniform spectral moment used above fails. The equality cases, other backgrounds, implementation complexity and general spectral claim (7) are outside this review.
