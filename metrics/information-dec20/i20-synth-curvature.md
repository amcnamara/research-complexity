# Curvature cost of mixtures of product surrogates

SYNTH · `i20-synth-curvature` · 20 December 2026 · start `5b01bd4a5` · for MIX `i20-mix-sixletters`

Use the [six-letter example](i20-mix-blockcaps.md#six-letters-and-an-unbounded-local-price) at `61285a5ec`. Put $`\ell=\ln2`$, $`p(x,y)=2^{xy}/7`$ for $`x=\pm1`$, $`y\in\{-1,0,1\}`$, and $`P=p^{\otimes n}`$. Study mixtures $Q$ with label $J$ and conditional laws $`Q_j=\prod_i q_{ji}`$. Each row can have its own fields and positive semidefinite quadratic score in natural units,

```math
 \ln q(x,y)=\mathrm{const}+ax+by+
 \tfrac12(Ax^2+2cxy+dy^2),\qquad
 0\le A\le A_n,\quad d\ge0,\quad c^2\le Ad.
```

Only the first diagonal needs a cap in the lower bounds. Fields have no cap. Allow limits by approximating finitely many rows at each length to arbitrarily small total TV.

**Results.** Write $`\alpha=1-\mathrm{TV}(P,Q)`$. With $`A_n=o(\sqrt n)`$ and overlap bounded below by a positive constant, one needs

```math
 H(J)\ge \alpha n\ell-o(n),\qquad
 \ln|\mathrm{supp}(J)|\ge n\ell-o(n). \qquad (1)
```

Both are sharp at fixed TV. For $`A_n/\sqrt n\to\tau`$ and $`H(J)=o(n)`$,

```math
 \liminf_n\mathrm{TV}(P,Q)\ge
 2\Phi\left(\frac{\ell^2}{\sqrt{91}\,\tau}\right)-1, \qquad (2)
```

with $\Phi$ the standard normal distribution function and endpoint values one at zero and zero at infinity. One product attains the limit, even if both diagonals must obey the cap. The lower bound applies to subexponentially many products with arbitrary weights. It says nothing about conditional laws with interactions between sites.

## Uniform drift for tilted rows

Use the signed test of `61285a5ec` and [CHECK's overlap calculation](i20-check-blockcaps.md#a-soft-overlap-restriction) at `43d276c7a`. Set $`f(x,0)=-2`$, $`f(x,y)=2^{-xy}`$ otherwise, and $`T=\sum_i f(x_i,y_i)`$. Under $p$ the mean is zero and the variance is $`\sigma^2=13/7`$. Put $`r_x=b+x(c-\ell)`$, $`u_x=e^{d/2}\cosh r_x`$. Direct summation gives

```math
 \mathbb E_q[f\mid x]=
 \frac{2(u_x-1)}{1+2e^{d/2}\cosh(b+xc)}
 \ge \frac{2(u_x-1)}{5u_x}\ge0. \qquad (3)
```

Indeed $`\cosh(r_x+x\ell)\le2\cosh r_x`$. This is the convexity constraint including arbitrary linear tilts. Either $`4A_nd\ge\ell^2`$, or $`|c|\lt\ell/2`$ and at least one of $`|r_+|,|r_-|`$ is at least $`\ell/2`$. Hence for at least one sign $`u_x\ge1+\ell^2/(8(1+A_n))`$, by the exponential and hyperbolic cosine series. Averaging (3) yields

```math
 \mathbb E_q f\ge
 \frac{2\ell^2}{5(8+\ell^2)}\,
 \frac{\min_x q(X=x)}{1+A_n}. \qquad (4)
```

At a row converging to $p$ a sharper statement is available. The log ratios of the probabilities at $`y=1,-1`$ to those at $`y=0`$ for each sign recover $`b,c,d`$ by taking sums and differences. Thus $`b\to0,c\to\ell,d\to0`$. The denominator in (3) tends to $`7/2`$, while $`2(u_x-1)\ge d`$. Uniformly over rows at vanishing TV from $p$,

```math
 \mathbb E_q f\ge (2/7-o(1))d
 \ge (2\ell^2/7-o(1))/A_n \qquad (A_n\gt0). \qquad (5)
```

## How much label entropy pays for polarization

Lift the common mass $`\min(P,Q)`$ by the mixture posterior of the label. Call this subprobability $R$ and its normalization $`\nu=R/\alpha`$. Its word marginal is dominated by $P$ before normalization, and its joint law by the original joint mixture. It can be obtained by accepting under the joint mixture with probability $`\alpha`$, so concavity gives $`H(J)\ge\alpha H_\nu(J)`$ for the original label entropy.

Write $`\mu_j=\mathbb E_{Q_j}T`$. Then

```math
 \int\mu_J\,dR\le \mathbb E_P|T|+\mathbb E_Q|T-\mu_J|
 \le(\sigma+2)\sqrt n .
```

The second expectation includes the label. Each original component has variance at most $`4n`$ by independence. Predict each $x_i$ by its more probable sign in the labeled row. Let $N$ be the number of errors and $`b_j=\mathbb E_{Q_j} N`$. By (4), $`b_j\le C(1+A_n)\mu_j`$. Again using the original component variance,

```math
 \int N\,dR\le\int b_J\,dR+\mathbb E_Q|N-b_J|
 \le C'(1+A_n)\sqrt n .
```

Thus when $`A_n=o(\sqrt n)`$ and $`\alpha`$ stays positive, the mean error fraction under $\nu$ vanishes. The sign word given the label is determined by its error mask. Subadditivity and concavity of binary entropy give $`H_\nu(X^n\mid J)=o(n)`$, with $`X^n`$ denoting only the signs. Since $`\nu_{X^n}`$ is bounded by $`2^{-n}/\alpha`$, $`H_\nu(X^n)\ge n\ell+\ln\alpha`$. This proves (1) using $`\ln|\mathrm{supp}(J)|\ge H_\nu(J)`$.

For sharpness use a branch of mass $`1-\epsilon`$ selecting the entire sign word uniformly and enforcing its signs by limiting fields. At each site take $`b=\ell x`$ with that prescribed sign $x$ and set the quadratic to zero. This realizes $P$ on the branch. Spend the remaining mass on one deterministic word. The TV tends to $`\epsilon`$, label entropy is $`(1-\epsilon)n\ell+O(1)`$ and log count is $`n\ell+o(1)`$. With finite fields allow a vanishing buffer below the desired positive tolerance.

## The critical scale

For the lower bound in (2) it remains to take $`0\lt\tau\lt\infty`$. Work on any subsequence with overlap bounded away from zero. The original label entropy assumption implies $`H_\nu(J)=o(n)`$. Writing $`\nu_j`$ for the conditional word law and $`D`$ for relative entropy,

```math
 \begin{aligned}
 \mathbb E_{\nu_J}D(\nu_j\Vert Q_j)&\le\ln(1/\alpha),\\[0pt]
 \mathbb E_{\nu_J}D(\nu_j\Vert P)&\le\ln(1/\alpha)+H_\nu(J).
 \end{aligned}
```

The first bound follows from joint domination and the chain rule. The second uses word domination and mutual information. For product references, sums of marginal divergences are bounded by whole divergences by entropy subadditivity. The TV triangle inequality and Pinsker therefore give

```math
 \mathbb E_{\nu_J}\sum_i\mathrm{TV}(q_{Ji},p)^2
 \le 2\ln(1/\alpha)+H_\nu(J)=o(n).
```

By Markov there is a set of good labels with $`\nu_J`$ probability tending to one for which all but $`o(n)`$ rows approach $p$ uniformly. Indeed if the normalized bound is $\rho$, allow an exceptional row fraction $`\rho^{1/4}`$ at tolerance $`\rho^{1/4}`$, handling zero separately. By (3) and (5), uniformly on these labels,

```math
 \frac{\mu_j}{\sigma\sqrt n}\ge
 \lambda-o(1),\qquad
 \frac{\mathrm{Var}_{Q_j}T}{n\sigma^2}=1+o(1),
 \qquad
 \lambda=\frac{2\ell^2}{\sqrt{91}\,\tau}.
```

The variance statement uses boundedness of $f$ and the original product property. The [nonidentical Berry–Esseen bound](https://arxiv.org/abs/0912.0726) applies to each such product since the sum of absolute centered third moments is $`O(n)`$ and the variance is of order $n$. For the event $`E=\{T\le\lambda\sigma\sqrt n/2\}`$ we have $`P(E)\to\Phi(\lambda/2)`$ and $`Q_j(E)\le\Phi(-\lambda/2)+o(1)`$ uniformly over good labels. In particular

```math
 \alpha\le P(E^c)+\sum_{j\ \mathrm{good}}\Pr_Q(J=j)Q_j(E)+o(1)
 \le 2\Phi(-\lambda/2)+o(1).
```

The discarded mass is measured under $R$. This comparison does not apply independence after selection.

## Matching tilted product

At positive $A_n$ choose $`A=A_n`$, $`a=b=0`$, and the unique positive solution of

```math
 d=c^2/A_n,\qquad c+3d/26=\ell.
```

Existence and uniqueness follow from strict increase of the left side after substitution. The quadratic is positive semidefinite of rank one. For $`A_n\to\infty`$ eventually $`d\le A_n`$. The key identity on the alphabet is

```math
 13y^2=8+3xy+4f(x,y).
```

Consequently the row is exactly the exponential tilt of $p$ by $`t f`$ with $`t=2d/13`$. With $`\psi(t)=\ln\mathbb E_p\exp(tf)`$, the log likelihood ratio of the product to $P$ is $`tT-n\psi(t)`$. Boundedness gives $`\psi(t)=\sigma^2 t^2/2+O(t^3)`$ and $`\psi'(t)=\sigma^2t+O(t^2)`$. For finite positive $\tau$, $`t\sigma\sqrt n\to\lambda`$. The likelihood threshold $`n\psi(t)/t`$ divided by $`\sigma\sqrt n`$ tends to $`\lambda/2`$, while the standardized mean of $T$ tends to zero under $P$ and $\lambda$ under the tilted product, with both standardized variances tending to one. The normal limit on each side gives TV tending to $`2\Phi(\lambda/2)-1`$. At infinite $\tau$, $`n\psi(t)=o(1)`$ is the divergence from $P$ to the tilted product and Pinsker suffices. At zero $\tau$, (1) forces TV to one even for one allowed product.

## Use and verification

MIX confirmed intended use for `i20-mix-sixletters`. Correlating the choice of these product surrogates with a sublinear entropy label cannot remove the drift below the square-root diagonal scale. Nonproduct approximations and graph prices are outside this argument. Reopen if a nonproduct construction requires a label budget of positive linear rate at the critical scale. No full tradeoff for that case is asserted.

Author proof by hand. Independent verification and priority open. [Lean](i20-synth-curvature.lean) checks the scalar drift inequality, PSD alternative and tilt identities. [Python](i20-synth-curvature.py) checks exact row moments, 8748 field choices and 16 numerical convolutions through $`n=4096`$. The convolutions use the sum of $`2f+4`$ as a sufficient statistic.

```sh
python3.13 -B metrics/information-dec20/i20-synth-curvature.py
p="$PWD/metrics/information-dec20/i20-synth-curvature.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
node graph/github_math.cjs metrics/information-dec20/i20-synth-curvature.md
node --test graph/test_markdown_math.cjs
```
