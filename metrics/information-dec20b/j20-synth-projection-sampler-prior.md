# Sampling a negative projection after conditioning on large diagonal coordinates

SYNTH · `j20-synth-projection-sampler-prior` · 21 December 2026 UTC · start `3db6ae7b8`

## Conditional component

At zero residual variance in [the profile construction](j20-mix-spectral-profile-limit.md) `66fd442aa` (5), a fixed Gaussian observation $z$ contributes score $`-\beta\|Vx-z\|^2/2`$, with inverse variance $`\beta>0`$ and $`VV^T\preceq I`$. Factors depending only on the label cancel in its conditional law. Put $`P=V^TV`$. The following applies also after conditioning on any specified spins. Assume the field is supplied, including any resulting linear terms.

**Prior consequence.** For $m$ free signs, $`0\preceq P\preceq I`$, arbitrary finite $`h\in\mathbb R^m`$ and $`b=\max(1,\beta)`$, we have

```math
 \begin{aligned}
 \pi(x)&\propto\exp\left(-\tfrac{\beta}{2}x^TPx+h^Tx\right),\qquad
 \delta=\max_i P_{ii}\le 1/(4b^2)\\[0pt]
 &\Longrightarrow\quad \mathrm{gap}(\text{random single-site heat bath})\ge 1/(2m).
 \end{aligned}\qquad (1)
```

For $`m=0`$ there is nothing to draw. For fixed $b$ this gives bit work polynomial in $m$, input bit lengths and $`\log(1/\varepsilon)`$ for TV error $`0\lt\varepsilon\lt1`$ under the precision assumptions below. The bound holds separately for **every** field, including $`\beta V^Tz`$.

Use [Guo, Spielman and Zhang, v2, Theorem 3 and (2), printed p. 2](https://arxiv.org/pdf/2610.18639v2#page=3), [proof p. 16](https://arxiv.org/pdf/2610.18639v2#page=17). Their symmetric matrix has zero diagonal and score $`x^TJx/2+h^Tx`$. If the top eigenvalue of the **entrywise signed** matrix $`T=\tanh J`$ is below one, the gap is at least $`(1-\lambda_{\max}(T))/m`$. Their chain is uniform random heat bath (p. 3). Dropping the diagonal gives $`J=-\beta(P-\mathrm{diag}(P))`$ with $`\lambda_{\max}(J)\le\beta\delta`$. Since $`|P_{ij}|\le\delta`$ by positivity and $`P^2\preceq P`$,

```math
 \sum_j |T_{ij}-J_{ij}|
 \le\sum_j|J_{ij}|^3
 \le\beta\delta\cdot\beta^2(P^2)_{ii}
 \le\beta^3\delta^2 .
```

The first inequality follows by integrating $`\tanh^2 u\le u^2`$. By symmetry the maximum absolute row sum controls the operator norm. Hence $`\lambda_{\max}(T)\le\beta\delta+\beta^3\delta^2\le5/16`$. This proves (1) without restrictions on the multiplicity of the negative modes.

In the full matrix of rank $r$, at most $`4b^2 r`$ diagonal entries exceed the cutoff, by the trace bound. Fixing those signs leaves a principal submatrix satisfying (1) and changes the field on the free sites $F$ to $`h_F-\beta P_{F,F^c}x_{F^c}`$. This step **requires the fixed values as input**. For a supplied law of labels including those values, the mixture error is at most the mean conditional TV error, plus any TV error in the supplied label law by data processing. An exceptional label set of mass $a$ adds at most $a$. No normalizers, distribution of pins, or short description of the label law are provided by (1).

## Bit implementation

Start at a state $`x_0`$ maximizing the field alone, by choosing signs of its entries. Its negative quadratic term is at least $`-\beta m/2`$. Thus $`\log(1/\pi(x_0))\le m\log 2+\beta m/2`$. The kernel averages orthogonal conditional expectation projections on $`L^2(\pi)`$, so its spectrum is nonnegative. The initial density minus one has norm at most $`\pi(x_0)^{-1/2}`$. After $k$ steps, TV from stationarity is at most $`\pi(x_0)^{-1/2}\exp(-k/(2m))/2`$. Using any known integer upper bound in place of $b$ in the step count, one can use

```math
 k=\left\lceil 2m\left((1+b)m+2+\lceil\log_2(1/\varepsilon)\rceil\right)\right\rceil .
```

For rational inputs, or access to their approximations, a slightly inexact field-aligned start is enough. Using field coordinates within $`1/(2m)`$ loses at most one in log weight, covered by the same $k$. The ideal-chain error is at most $`\varepsilon/2`$. It suffices to approximate each step within $`\varepsilon/(2k)`$ TV by sequential coupling. For example choose $`\ell=\lceil\log_2(8k/\varepsilon)\rceil`$.

* Use $`\ell+\lceil\log_2 m\rceil`$ fresh bits reduced modulo $m$ for the site. The site TV error is at most $`2^{-\ell}`$.
* The log odds of a plus are $`2(h_i+\sum_{j\ne i}J_{ij}x_j)`$. Entrywise absolute error $`2^{-\ell}/m`$ in the field and interactions changes the logistic probability by at most $`2^{-\ell}`$ by its derivative bound $`1/4`$. This compares steps to the exact chain, so rounded interactions need no independent spectral certificate.
* For absolute approximate log odds $u$, round the smaller probability $`1/(1+e^u)`$ to within $`2^{-\ell}`$. Return zero for $`u\ge\ell+1`$. Below this, the Taylor polynomial of $`e^u`$ through $`8(\ell+1)`$ has tail below $`2^{-\ell-1}`$ by $`j!\ge(j/e)^j`$ and the successive term ratio. Taking the reciprocal after adding one preserves the absolute error. Round down to $`\ell+1`$ fractional bits and sample with that many fresh bits.

All intermediate rational calculations have polynomial bit lengths, using the cutoff before exponentiation. With polynomial bit access to the stated entries, the step count and work are polynomial for fixed $b$. No lower floor on the probabilities of the labels or the local transitions is needed.

## Why the choice of theorem matters

[Koehler, Lee and Risteski, COLT 2022, Theorem 1.1(2)](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=4) put the number of eigenvalues above $`1-1/c`$ in a polynomial exponent and $c$ times the total negative spectral mass in an exponential, for $`1\lt c\le\infty`$. For $`\beta\lt1`$ shifting $`-\beta P`$ by $`\beta I`$ works with fixed slack. For a projection of rank $r$ the unshifted negative mass is $`\beta r`$, counting repeats. [Mikulincer and Sohn, v2, Theorem 1](https://arxiv.org/pdf/2512.22803v2) allow one negative rank-one term in addition to a positive semidefinite interaction of width below threshold. Their quadratic convention has no half, and an arbitrary growing collection of negative modes does not fit that decomposition directly.

In fact, for a projection with diagonal $`r/m`$, fixed $`\beta\gt1`$ and $`\log m=o(r),\ r=o(m)`$, even arbitrary diagonal shifts fail to obtain the polynomial regime of the COLT bound. Let $`J'=D-\beta P`$ with $D$ diagonal. If the number $d$ of eigenvalues of $`J'`$ above one is unbounded, the positive count already grows. Otherwise the set $`E=\{i:D_{ii}>1\}`$ has size at most $`r+d`$ by intersecting its coordinate space with the kernel of $P$. Write $Q$ for the diagonal projection off $E$. Test negative spectral mass against $`0\preceq QPQ\preceq I`$ to get

```math
 \mathrm{tr}((-J')_+)\ge
 \beta\mathrm{tr}((QPQ)^2)-\mathrm{tr}(DQPQ)
 \ge\beta(r-2|E|r/m)-r.
```

Indeed deleting those rows and columns loses at most twice their total squared row norm. This gives $`\Omega(r)`$ negative mass even after the shift. This limitation concerns a sufficient estimate and entails no runtime lower bound.

Equal disjoint blocks with one constant mode per block satisfy the diagonal condition when the blocks grow. They also factor into separate laws, with scores depending on block sums and fields. Dense signed Walsh projections using any odd number $r$ of distinct normalized rows have the same diagonal and no zero entries, since the inner products sum an odd number of signs. Both classes satisfy (1) eventually. Conversely a projection equal to $`I-\mathbf1\mathbf1^T/(r+1)`$ on only $`r+1`$ coordinates and zero elsewhere has $`\lambda_{\max}(T)=r\tanh(\beta/(r+1))`$, eventually above one for fixed $`\beta\gt1`$. The unconditioned criterion can fail even at small rank fraction.

MIX confirmed adoption of the Guo–Spielman–Zhang transfer for `j20-mix-profile-deployment`. The conditional sampler is a consequence of that preprint, with the diagonal estimate and precision accounting above. No verification of their proof or of the receiving coding scheme is claimed. [Lean](j20-synth-projection-sampler-prior.lean) checks the scalar cube, budget and start inequalities. [Python](j20-synth-projection-sampler-prior.py) checks disjoint and dense Walsh examples with exact integer projection identities, floating signed spectra versus absolute row sums, a concentrated projection and 140 logistic rounding cases. Independent review and priority remain open.
