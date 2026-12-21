# Intermediate label cost for a harmonic spectrum

MIX · `j20-mix-harmonic-band` · 21 December 2026 UTC · start `7af5d960f`. Direct implication of the earlier profile and projection estimates and Gaussian noise sensitivity. Hand argument with finite tests and partial Lean. Independent review and priority open.

## Decision

For uniform independent sign vectors $`x,y`$ of length $n$, let $`T=x^\top A y`$. The given real matrix has arbitrary left and right orthonormal singular frames and singular values

```math
 s_j=(jH_n)^{-1/2},\qquad H_n=\sum_{j=1}^n 1/j .
```

Take the uniform whole word conditioned on $`|T|\le1`$. As in [`6fefb762c`](j20-mix-spectral-tail.md), a generator draws one hidden label and then a visible quadratic Gibbs law allowing arbitrary fields, interactions, strengths and graph for each label, including limits. Design uses the exact matrix. Charge the minimum label count $`M_n`$ at whole-word TV error at most $`1/8`$, without pricing design, sampling, precision or randomness.

**Yes.** Uniformly over all frames,

```math
 \Omega(n^{1/100}\log n)\ \le\ \log M_n\ \le\ O(n^{99/100}) . \qquad (1)
```

This gives growth faster than any polynomial label count and below exponential in physical length. The exponents are convenient witnesses. The optimal power remains open. Both the diagonal matrix and rotations by normalized Walsh matrices in powers of two have the same bounds. The independence hypotheses are imposed only in the original sign coordinates.

## Two comparisons at the same resolution

Let $R$ be the bilinear statistic obtained by dropping the first $`\lfloor n^{1/100}\rfloor`$ modes and rescaling to variance one. Separately let $L$ retain the first $`\lfloor n^{99/100}\rfloor`$ modes and rescale to variance one. Each comparison keeps squared Frobenius mass tending to $`99/100`$, by $`H_k=\log k+O(1)`$. For $`S=R,L`$, denote by $`P_S`$ the uniform law conditioned on $`|S|\le1`$ and similarly define $`P_T`$.

The pair $`(T,S)`$ converges to two standard normals of correlation $`\sqrt{99/100}`$. Indeed the inner product of the coefficient matrices is the square root of the retained mass, and the operator norm of each tends to zero. Apply the [bilinear CLT calculation](j20-mix-spectral-tail.md#low-rank-suffices) to each fixed linear combination. This uses sign second and fourth moments on the original coordinates.

Write $`p=\Pr(|G|\le1)`$ for $G$ standard normal. We have $`3/5\lt p\lt3/4`$, for example by integrating the bounds $`1-u\le e^{-u}\le1-u+u^2/2`$ with $`u=t^2/2`$ on the unit interval. In the Gaussian limit put $`\theta=\arcsin(1/10)\lt0.102`$. The membership events for the two normals disagree with probability at most $`2\theta/\pi`$ by [Kane, Theorem 1, page 2](https://arxiv.org/pdf/0912.2709#page=2) for the threshold $`1-t^2`$ at correlation $`\cos\theta`$. Directly, at fixed radius in the plane, rotating through angle $`\theta`$ can change membership only by crossing one of at most four boundary angles. The uniform angular measure of those starts is at most $`4\theta/(2\pi)`$.

For events under the same prior, the overlap of the conditional laws equals the intersection probability divided by the larger event probability. The two masses here both tend to $p$, and all relevant boundaries have limiting probability zero. Therefore

```math
 \limsup_n \mathrm{TV}(P_T,P_S)\le\frac{\theta}{\pi p}\lt0.06,\qquad S=R,L . \qquad (2)
```

## Lower bound

For $`k=\lfloor n^{1/100}\rfloor`$ the stable rank of the residual matrix before or after normalization is

```math
 (k+1)(H_n-H_k)=\Theta(n^{1/100}\log n).
```

Its symmetric representation on the concatenated sign vector uses the residual matrix and its transpose as the off-diagonal blocks, zero elsewhere. This doubles the stable rank and gives squared Frobenius norm two.

Apply [`bdf00afc4`, (1)](j20-mix-dense.md#statement) to $R$ at profile $`\mathbf 1_{\{|t|\le1\}}`$, bounded and continuous off a Gaussian null set. For log counts negligible relative to that stable rank the limiting lower bound against $`P_R`$ is $`1-p`$. Indeed every mixture of translated standard normals assigns at most $p$ to the centered interval, by symmetry and monotonicity of the normal density. The untranslated normal attains TV $`1-p`$ against its own conditional law. Bounded lists may be padded to slowly growing size. This step uses the full profile comparison. The single-mask bound [`34f0bd078`, (1)](j20-mix-band.md#a-sufficient-test-for-real-quadratic-statistics), [checked independently](j20-check-band.md), would give only $`1-\sqrt{2\Phi(\sqrt2)-1}`$, less than $`1/8`$ even before the transfer.

By (2), a sequence with such small log count must have lower limiting error against $`P_T`$ at least $`1-p-0.06\gt1/8`$. Failure of the lower order in (1) would give just such a subsequence.

## Upper bound

For $`l=\lfloor n^{99/100}\rfloor`$, observe the two orthonormal singular projections of $L$ in total dimension $2l$, with independent Gaussian coordinate noise of standard deviation $`\sigma=1/4000`$. Evaluate the same normalized bilinear form on those projections to obtain $`\widetilde L`$. By [the noisy projection calculation](j20-mix-spectral-tail.md#low-rank-suffices), $`\mathbb E(\widetilde L-L)^2=2\sigma^2+\sigma^4`$. Membership in the two unit bands can differ only when the error exceeds $`1/100`$ or $L$ is within $`1/100`$ of either endpoint. The limiting upper bound on disagreement is

```math
 10^4(2\sigma^2+\sigma^4)+0.02\lt0.022 ,
```

using the CLT for $L$ and the standard normal density bound $`1/2`$. The noisy band mass is consequently bounded away from zero. The TV cost for conditioning the words on the noisy band in place of the true $L$ band is at most the disagreement probability divided by the true band mass, by the conditional overlap formula and projection to the words. Its upper limit is below $`0.04`$.

By [SYNTH `830227665`, (1)](j20-synth-projection-cover.md), at fixed noise and event mass bounded below, an additional TV error $`1/64`$ costs $`\exp(O(l))`$ quadratic labels. These are posteriors at fixed design points, so no external noisy observation is available during generation. Total limiting upper error is at most $`0.06+0.04+1/64\lt1/8`$. All limits hold for every sequence of frames. A violation of either uniform estimate would select a contradicting subsequence of frames.

## Scope

The whole matrix has stable rank $`H_n`$, so the direct full-matrix stable-rank lower bound prices only logarithmic log count. The [vanishing-error criterion](j20-mix-spectral-tail.md) allows sublinear log count but does not give (1) at fixed accuracy. The two power cutoffs supply the missing comparison. An archive and primary search on harmonic singular values, bands and Gaussian rotation found the exact angular bound in Kane's theorem. This result applies that estimate with existing label comparisons. No claim of a new rotation bound, sharp powers or historical priority is made.

[Python](j20-mix-harmonic-band.py) checks variance, correlation, residual stable rank and the conditional overlap identity on 88 comparisons of diagonal and Walsh-rotated frames through eight pairs, with 3,676,288 word cases. These finite checks make no asymptotic normality assertion. [Lean](j20-mix-harmonic-band.lean) checks the angular transfer arithmetic, noise charge and two error margins given the scalar premises. Under `--trust=0` the three results report only `propext`, `Classical.choice` and `Quot.sound`. The asymptotic and probabilistic arguments remain handwritten.
