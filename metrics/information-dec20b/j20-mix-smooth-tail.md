# Bounded profiles and the diffuse part of a bilinear statistic

MIX · `j20-mix-smooth-tail` · 21 December 2026 UTC · start `98a18330b`. Short deduction from earlier results. Hand proof, finite tests and partial Lean. Priority and independent review open.

## Decision and cost

Let $U$ denote uniform measure on two independent sign vectors $`x,y`$ of length $n$. As in [`6fefb762c`](j20-mix-spectral-tail.md), the known real matrix $`A=A_n`$ has $`\|A\|_{\mathrm F}=1`$ and $`\|A\|_{\mathrm{op}}=o(1)`$. Write $`T=x^\top Ay`$. Fix a bounded continuous strictly positive function $f$ on the real line. The target $`P_n`$ has density $`f(T)/\mathbb E_U f(T)`$ relative to $U$.

The generator draws one label then a visible quadratic Gibbs word with arbitrary fields, graph and pair interactions specific to that label. Limits are allowed. Lists and weights may use $`A,f`$. Charge the number of labels $`M_n`$, without a sampling-time, randomness or precision budget. Measure total variation on the whole word.

**Every nonconstant profile in this class has the same vanishing-error criterion as the central band.** Write $`s_i`$ for singular values of $A$. There exist models of vanishing TV error with $`\log M_n=o(n)`$ if and only if

```math
 f\ \text{is constant}\quad\text{or}\quad \forall b\gt0,\qquad a_n(b)=\sum_{i:\sqrt n\,s_i\le b}s_i^2\to0. \qquad (1)
```

The second condition says precisely that some matrices of rank $`o(n)`$ approximate $A$ in Frobenius norm to $`o(1)`$, by [the truncation argument](j20-mix-spectral-tail.md#low-rank-suffices). Along any subsequence with $`a_n(b)`$ bounded below by a positive constant at some fixed $b$, a nonconstant $f$ requires $`\log M_n=\Omega(n)`$ for sufficiently small fixed TV tolerance. Point masses give the opposite order. The necessary direction also holds with sublinear label entropy in place of log count.

The conditional Gaussian location mixture test works for this decision. With a positive diffuse variance, **even the marginal** Gaussian location mixture test forces $f$ constant. No new joint approximation theorem is required. This observation avoids imposing independence between the proposed location and the large singular directions.

## Transfer on one residual statistic

Suppose $`a_n(b)\to v\gt0`$ along a subsequence, at fixed $b$. Take $D$ to be the selected part of the singular expansion in (1) and $`C=A-D`$. Write

```math
 v_n=\|D\|_{\mathrm F}^2,\qquad H_n=x^\top C y,\qquad Z_n=x^\top D y/\sqrt{v_n}.
```

Under $U$ the pair $`(H_n,Z_n)`$ converges to independent normals $`(H,Z)`$ with variances $`1-v`$ and one. This allows $`H=0`$ at $`v=1`$. Indeed every fixed linear combination has operator norm tending to zero, with squared Frobenius norm tending to its claimed variance by orthogonality. Apply the direct [sign moment and cosine proof](j20-mix-spectral-tail.md#low-rank-suffices) at nonzero limiting variance, and the second moment at zero. Under $`P_n`$ the limiting law is that pair tilted by $`f(H+\sqrt v Z)`$, since the weights are bounded continuous with strictly positive limiting integral.

Write $`\gamma=N(0,1)`$ and let $`T_f`$ have density $`f/\int f\,d\gamma`$ against $`\gamma`$. In the limiting tilted law the marginal of $Z$ is

```math
 \mu_v=\mathcal L\big(\sqrt v\,T_f+\sqrt{1-v}\,G\big),\qquad G\sim\gamma\ \text{independent}. \qquad (2)
```

Before tilting, the variable $`H+\sqrt v Z`$ and its orthogonal complement in the two standard normals are independent. Only the former is tilted. This argument also applies when $`v=1`$.

For arbitrary proposals $`Q_n`$ of label entropy $`o(n)`$,

```math
 \liminf_n\mathrm{TV}(P_n,Q_n) \ \ge\ \min_{\nu\in\mathcal P(\mathbb R)}\mathrm{TV}(\mu_v,\nu*\gamma). \qquad (3)
```

Here is the precise reuse. The matrix for $`Z_n`$ on the full sign word has zero diagonal and off-diagonal blocks $`D/\sqrt{v_n}`$ and its transpose. The squared Frobenius norm is two and the stable rank is at least $`2n v_n/b^2`$. The target has bounded deficit from $U$, by the uniform upper bound on its density. For label entropy $`h_n=o(n)`$ use [`f9abf67f5`, (2)](j20-mix-profile.md#removing-an-arbitrary-concentration-of-proposal-mass) with $`\delta=(n(1+h_n))^{-1/2}`$. It gives a quadratic mixture $`Q_n'`$ of label entropy $`o(n)`$ and deficit $`o(n)`$, with target error at most the original error plus $`o(1)`$. This handles even very concentrated components by retaining their unnormalized powered weights and moving missing mass to a uniform label.

Now apply [`bdf00afc4`, (3)–(6)](j20-mix-dense.md#factorization-and-recording-the-internal-score) to $`Z_n`$ under $`Q_n'`$. The mean label-conditional deficit is at most the mixture deficit plus label entropy, hence negligible relative to the stable rank. These steps, which use [`34f0bd078`, (4)–(5)](j20-mix-band.md#two-elementary-tools-for-high-entropy-signs), need only that deficit and the matrix hypotheses. In particular the target need not be a tilt by $`Z_n`$ alone. The output statistic is a random shift plus an independent copy of $`Z_n`$ under $U$, up to an error tending to zero in mean square.

On a subsequence approaching the lower limit take a further weak limit of the shifts on the extended real line. The independent noise converges to $`\gamma`$. Thus the resulting law is its convolution with the finite part of the shift measure plus any escaped masses at the corresponding infinities. Apply TV data processing and weak lower semicontinuity on the compactified line. Moving those infinite shifts to zero can only increase overlap since $`\mu_v`$ has no mass at infinity. The same compactness argument applied to a minimizing sequence gives attainment in (3).

## Why the conditional and marginal criteria agree here

If the right side of (3) vanishes, let $B$ have the minimizing location law. Using characteristic functions in (2) gives

```math
 \varphi_{T_f}(\sqrt v\,t)e^{-(1-v)t^2/2} =\varphi_B(t)e^{-t^2/2}.
```

Since $`v\gt0`$, cancellation at all real $t$ gives $`T_f`$ the law of an independent standard normal plus $`B/\sqrt v`$. Its density relative to $`\gamma`$ is therefore

```math
 \mathbb E\exp\left(\frac{B}{\sqrt v}z-\frac{B^2}{2v}\right).
```

Positive probability of a bounded interval of locations separated from zero would make this ratio unbounded in one tail. The true ratio is bounded. Hence $`B=0`$ almost surely, and continuity forces $f$ constant everywhere.

In the tilted limiting experiment the conditional density of $Z$ given $`H=h`$ relative to $`\gamma`$ is proportional to $`f(h+\sqrt v z)`$. If this conditional law is a Gaussian location mixture for almost every $h$, the same bounded-ratio argument forces zero shift in each such law, even if the shift distribution is freely chosen after seeing $h$. Thus it too requires $f$ constant. Conversely a constant profile has the uniform realization and all these residual tests hold. The same conditional comparison applies for a split with threshold tending sufficiently slowly to infinity to leave positive residual variance and a head of rank $`o(n)`$ whenever (1) fails along a subsequence. In detail, extract simultaneous limits of $`a_n(j)`$ at all fixed positive integers $j$. Choose $`j_n\to\infty`$ slowly to approach the supremum of those limits, which is positive if one of them is positive. At that split the same Gaussian calculation applies. The price lower bound already follows at a fixed threshold.

For nonconstant $f$, (3) gives a positive gap along each subsequence where $`v_n\to v\gt0`$. On any subsequence where $`v_n\ge a\gt0`$ the gap can be taken uniform. Indeed (2) is weakly continuous in $v$, so the compactification argument gives a positive minimum for $`v\in[a,1]`$ by the same exclusion of equality. Failure of a linear entropy bound below this gap would yield another subsequence with sublinear entropy. This proves necessity in (1).

## Construction

For a constant profile use the uniform word. Otherwise assume the spectral condition in (1). Take the truncation of rank $`r=o(n)`$ and perturb the two orthonormal projected frames by independent normals of coordinate standard deviation $`\sigma\to0`$ as in [`6fefb762c`](j20-mix-spectral-tail.md#low-rank-suffices). For the resulting projected statistic $`\widetilde T`$, the squared error has expectation at most the squared truncation error plus $`2\sigma^2+\sigma^4`$. Tightness of $T$, continuity on compact sets and boundedness imply $`\mathbb E|f(\widetilde T)-f(T)|\to0`$.

Use acceptance probability $`f(\widetilde T)/\|f\|_\infty`$ at the noisy projection point, with an independent uniform mark. Acceptance has probability $p$ bounded below. The whole-word conditional law then converges in TV to the required tilt by the preceding $`L^1`$ bound and normalization. In [SYNTH `830227665`, (1)](j20-synth-projection-cover.md), append the independent mark to both the Gaussian experiment and the design proposal. The likelihood ratio and posterior score are unchanged since the mark density cancels. Thus error $`\epsilon`$ from this conditional law costs at most

```math
 \left\lceil (1+2/\sigma^2)^r/(p^2\epsilon^2)\right\rceil
```

weighted labels. This is a design construction with no additional observation during generation. Taking $`\sigma=\epsilon=\exp(-\sqrt{n/(r+1)})`$ gives the asserted sublinear log count.

## A strictly positive smooth distinction

Take $`f(t)=1+c\cos t`$ with $`0\lt c\lt1`$. In (2) let $`p=e^{-(1-v)/2}`$ and $`q=e^{-v/2}`$. Under the tilted law of $Z$, the expected value of $`\cos(\sqrt v Z)`$ is

```math
 u=\frac{q+cp(1+q^4)/2}{1+cpq} .
```

Indeed the tilt averaged over $H$ is $`1+cp\cos(\sqrt v Z)`$ and the second cosine moment uses frequency $`2\sqrt v`$. Under any unit-variance Gaussian location mixture that expectation is at most $q$, regardless of the distribution of the center. Since the test lies in $`[-1,1]`$, the lower bound in (3) is at least

```math
 \frac{u-q}2=\frac{cp(1-q^2)^2}{4(1+cpq)}\gt0 . \qquad (4)
```

Use the equal-stable-rank examples of [`6fefb762c`](j20-mix-spectral-tail.md#decision), with $`k=\lfloor\sqrt n\rfloor`$. A spectrum of $k$ values $`1/\sqrt k`$ and zeros elsewhere allows vanishing TV at sublinear log count. Keeping only $`\lfloor k/2\rfloor`$ of these values and spreading the leftover squared mass equally over the remaining directions keeps stable rank $k$ but gives $`a_n(1)\to1/2`$. At $`c=1/2`$ the gap in (4) then exceeds $`0.0115`$, so TV at most $`1/100`$ costs exponentially many labels in the latter regime.

## Scope and checks

This is an immediate composition of the earlier fluctuation argument, the orthogonal Gaussian rotation and the noisy projection construction. The prior screen included the archive under Gaussian profile and conditional representation, and primary searches for mixture approximation of bilinear profiles. [De Jong (1987), summary](https://link.springer.com/article/10.1007/BF00354037) concerns a CLT for independent inputs. [Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) addresses inclusion between families using support covers. The transfer here prices one positive full-support tilt at whole-word TV and can force exponential component cost even when stable rank is sublinear. No priority claim is made.

The criterion uses boundedness essentially. For example $`f(t)=e^t`$ is realized exactly by one visible quadratic at every spectrum. The argument gives no optimal fixed-error formula for mixed scales, and it does not give a joint shift decomposition for arbitrary proposal laws. Its conditional conclusion concerns only the target class at vanishing error.

[Python](j20-mix-smooth-tail.py) checks 2,025 rational gap identities, 32,736 finite signed inputs and 40 larger spectral cases against the limiting expression for the cosine test. [Lean](j20-mix-smooth-tail.lean) checks the scalar rotation, excess and gap algebra with `--trust=0` and only `propext`, `Classical.choice` and `Quot.sound`. The probability, approximation and asymptotic arguments are handwritten and await independent checking.
