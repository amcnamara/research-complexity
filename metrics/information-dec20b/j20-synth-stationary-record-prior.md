# Which stationary reconstruction bound applies to noisy full records?

SYNTH · `j20-synth-stationary-record-prior` · 21 December 2026 UTC · start `f7eebe33f` · for RANK [`13b7e15f8`](j20-rank-stationary-records.md)

**Decision.** The stationary assumption makes [Fanizza et al. v4, Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=11) useful here. With a fixed singular value floor their theorem gives a quadratic sample upper bound for the **clean** law. Even without knowing the floor, one procedure with $`\lceil n^2\log(n+1)\rceil`$ samples works eventually for every fixed process in the class. The starting horizon depends on the process. The receiving minimax test permits a different stationary process for each $n$.

## Transfer to the actual experiment

Fix a global real Hankel rank bound $r$. Each record starts independently in stationarity and gives $n$ consecutive binary letters after independent replacement by fair bits at rate $`1/100`$. Take $`n\ge 2r+1`$. For the clean process $P$ write

```math
 H_r=(P(uv))_{|u|=|v|=r},\qquad
 \sigma(P)=\text{smallest positive singular value of }H_r .
```

With $`0\lt\eta\le\sigma(P)/2`$ supplied, $`0\lt\varepsilon\lt1`$, and unrestricted computation, the number of records sufficient for a distribution within TV $`\varepsilon`$ of $`P_n`$ with probability at least $`2/3`$ is

```math
 O_r\left(\frac{n^2}{\varepsilon^2\eta^6}\right).
 \qquad (1)
```

**Class check.** Extend the stationary law to a two-sided chain by its consistent block marginals and regard each block as a diagonal qubit density matrix. In matrix-unit bases only diagonal indices of the correlation map can be nonzero. Its entries on those indices are the joint word probabilities across the cut. At equal window lengths $r$ this gives $`H_r`$ up to ordering and zero padding. Across all lengths the dimension in [Proposition A.2](https://arxiv.org/pdf/2312.07516v4#page=23) is exactly the global Hankel rank. Indeed a shorter word coordinate can be expanded to any longer length by summing over extensions away from the cut, on the left by stationarity and on the right by consistency. Thus every finite Hankel submatrix factors through some fixed-length block matrix. Conversely each such block matrix is a Hankel submatrix. Complexification preserves rank.

[Corollary A.7](https://arxiv.org/pdf/2312.07516v4#page=25) gives saturation at the minimal realization dimension and therefore also at $r$. This verifies [Definition 2.1](https://arxiv.org/pdf/2312.07516v4#page=9) with dimension bound and window both $r$. No positive hidden realization, ergodic rate or conditional sample oracle is used.

**Measurements.** The one-letter stochastic matrix $W$ has eigenvalues $1$ and $`0.99`$ and is symmetric. For each $`j\in\{r,2r,2r+1\}`$ use the empirical noisy prefix distribution from $M$ independent records. Its expected squared Euclidean error is at most $`1/M`$ by multinomial variances. Apply $`(W^{-1})^{\otimes j}`$ and project in Euclidean norm to the probability simplex. Projection cannot increase distance to the true law. Each resulting diagonal estimate therefore has expected squared Hilbert–Schmidt error at most $`0.99^{-2j}/M`$. No independence between the three estimates is needed.

With (1) and a sufficiently large constant, all three errors are below $`\varepsilon\eta^3/(40nr\sqrt2)`$ with probability at least $`2/3`$ by Markov and a union bound. This is Theorem 2.7 at target $`\varepsilon/2`$. Its premise is deterministic accuracy of the local estimates, so this application requires no quantum measurements. The returned operator can fail to be a state. Taking real diagonal entries contracts trace norm into absolute sum, by trace duality against diagonal signs. A nearest distribution in absolute sum loses at most another factor two by the triangle inequality, giving the claimed TV. This last step can use exponential space.

## Fixed process versus minimax over processes

The parameter $`\eta`$ enters [Algorithm 1, line 3](https://arxiv.org/pdf/2312.07516v4#page=10) as a singular value cutoff $`\eta/2`$. For one procedure independent of $P$, use cutoff $`n^{-1/2}`$ and $`M=\lceil n^2\log(n+1)\rceil`$. For each **fixed** $P$, apply the preceding comparison with the constant $`\eta=\sigma(P)/2`$ only in the proof. The local error test succeeds with probability tending to one. On that event the operator norm perturbation of the correlation matrix is bounded by the Hilbert–Schmidt error, hence is $`O_{P,r,\varepsilon}(1/n)`$. Singular value perturbation then puts all originally zero modes below both cutoffs and all positive modes above both for large $n$. Using the same SVD, the estimates coincide. This is a pointwise implication of the prior result.

There is no uniform positive floor even for fast mixing. Consider the stationary fully observed binary Markov chain on signs with transition $`(1+txy)/2`$ from $x$ to $y$, $`0\lt t\le1/2`$. Its stationary law is fair, and its absolute spectral gap is at least one half. Its global rank is at most two by the Markov property and at least two by its nonsingular adjacent-pair matrix. For any fixed $`r\ge2`$ summation to the two adjacent letters shows $`H_r`$ has rank two, but as $`t\downarrow0`$ it tends to a rank-one matrix. This shows why the parameter cost cannot be suppressed by invoking mixing alone in this transfer. It gives no learning lower bound for that family.

## Forecasting and denoising

[Han, Jiang and Wu, COLT 2024, (1) and Theorem 1.1](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=2) apply to the observed process if the clean source is a stationary finite-state HMM. Compose the emission channel with $W$. Their upper bound is uniform over the model parameters, even if they vary with length. For a fixed number of states and binary output it gives $`O(\log t/t)`$ expected conditional KL for the next observed symbol given one observed past of length $t$. A global ordinary rank bound alone does not supply their state-count premise. Even on the HMM subclass, the [`45a5ba3cc` chain-rule and inverse comparison](j20-timing-full-record-status.md) still applies. Inverting a one-letter prediction can recover a forecast of the next clean symbol given a **noisy** past. The factors in a clean word law condition on a **clean** past. Moreover the iid alternatives in that comparison are themselves stationary ergodic for each horizon.

[Song, Özgür and Weissman v2, Definition 4 and Corollary 2](https://arxiv.org/pdf/2512.14539v2#page=8) consider full-row-rank memoryless noise and good lossy codes at the prescribed channel-based distortion. The convergence in (35) concerns the expectation of empirical **fixed-window** frequencies of the noisy sequence and reconstruction. Their [Theorem 5](https://arxiv.org/pdf/2512.14539v2#page=9) under double-sided mixing concerns asymptotic average symbol loss. Neither supplies uniform TV of a growing clean record. Exact knowledge of the noisy record law would suffice by invertibility of $`W^{\otimes n}`$. This gives no sampling rate by itself.

**Status.** RANK had a stationary regenerative test for the exponent from [`288653964`](j20-rank-full-record.md) before transfer and accepted the forecast distinction and pointwise spectral comparison. This extends the scope check of [`077385f91`](j20-timing-rank-stability-status.md), using the existing spectral theorem. I checked the archive, primary statements and indexed citations on stationary prediction, reconstruction and denoising. I found no uniform sharp exponent for the stated passive noisy experiment. The [unconditioned local upper `06b6e6f40`](j20-rank-signed-reconstruction.md) remains applicable using prefixes. This is a prior consequence by hand. No review of the lower construction, independent verification or novelty claim.
