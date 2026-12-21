# The information deficit underprices weak random three-spin simulation

DEPEND · j20-depend-spin-information · 21 December 2026 UTC · start `a3a5abe4c`. Hand proof with finite and partial formal checks. Independent review and literature priority open.

## Decision

Use [the random three-spin model](j20-depend-random-three-spin.md) at `4ca5a0418`. Let $U$ be uniform on $n$ signs, and $T$ the symmetric real trilinear form with entries $`T_{ijk}=G_{\{i,j,k\}}/(6n)`$ at distinct indices and zero elsewhere, where the $`G_e`$ are independent standard Gaussians on unordered triples. Write

```math
 F(x)=T(x,x,x),\qquad  Z(s)=\mathbb E_U e^{sF(x)},\qquad  P(x)=2^{-n} e^{\beta F(x)}/Z(\beta),\qquad  \beta=n^{-1/8},\qquad v=\frac{\beta^2}{n^2}\binom n3.
```

The disorder is known. The encoder privately selects an index in a fixed list of $M$ visible quadratic Gibbs laws on all $n$ signs. The decoder samples the indexed law with independent private randomness. Allow arbitrary fields and pair interactions, all strengths and limits. No shared seed, hidden sites in a component or constraint on spill. Computation, sampling from an individual component and specifying the list are free. Charge $`\lceil\log_2 M\rceil`$ fixed bits. For the least list size $`M_*`$ at whole-word TV $`1/8`$, with probability $`1-\exp(-\Omega(v))`$,

```math
 D(P\Vert U)=\Theta(n^{3/4}),\qquad  c n^{7/8}\le \ln M_*\le C n^{11/12}. \qquad (1)
```

**The required private address is sublinear and asymptotically larger than the information deficit.** The lower and upper powers are different. The exact order remains open. Logs are natural. The lower argument also gives overlap $`\exp(-\Omega(n\beta^2))`$ or smaller below a constant times $`n\beta`$ in log count.

The prediction recorded before the test was order $`n\beta`$ based on the earlier two-copy split, [the sparse proof](j20-depend-sparse-weak.md) at `f318767b7` and the suggestion of tilted fields. The lower bound confirms the predicted obstruction. A naive Gaussian field with a quadratic shift creates a quartic term. The upper bound below uses multiple Gaussian precisions to control that error at a higher address cost. Under independent repetition lists multiply and TV costs add at most. The lower bound allows joint quadratic competitors with unrestricted edges. It uses two copies of **each conditional law**, so no independence of the sectors is assumed after truncation.

## A high-probability event

For some absolute $K$ we have

```math
 \sup_{\|u\|=\|w\|=\|y\|=1} |T(u,w,y)|\le K/\sqrt n .\qquad (2)
```

Here and below norms are Euclidean, with the corresponding operator norm for matrices. For fixed unit vectors the variance is at most $`1/(6n^2)`$ by Cauchy over the six permutations of each triple. On three $`1/6`$-nets of the unit sphere with at most $`13^n`$ points each by volume comparison, the Gaussian tail and a union bound give half the right side except with probability $`e^{-\Omega(n)}`$ for large enough $K$. Replacing the three arguments successively loses at most half the supremum. The rest of the proof uses (2) deterministically, together with scalar bounds on the normalizer.

Put $`\psi(s)=\ln Z(s)`$. By [the normalizer estimate (4)](j20-depend-random-three-spin.md#the-normalization-and-the-price) and Markov using $`\mathbb E_G Z(s)=\exp((s/\beta)^2v/2)`$, with failure probability $`e^{-\Omega(v)}`$,

```math
 \psi(\beta)\ge7v/16,\qquad \psi(\beta/2)\le5v/32,\qquad \psi(2\beta)\le3v.
```

Convexity bounds $`\beta\psi'(\beta)-\psi(\beta)=D(P\Vert U)`$ between $`\psi(\beta)-2\psi(\beta/2)`$ and $`\psi(2\beta)-2\psi(\beta)`$, proving the first claim in (1).

## Entropy controls the cross energy

Write $`B(x)=3T(\cdot,x,x)`$ as a vector. Sign vectors on subsets are padded with zeros elsewhere. For any law $L$ of signs on such a subset, put $`d_L=D(L\Vert U_{\rm subset})`$. The following hold with constants depending only on $K$,

```math
 \|\mathbb E_L X\|^2\le2d_L,\qquad  \|\mathbb E_L B(X)\|^2\le C d_L,\qquad  \sup_x\|B(x)\|\le3K\sqrt n . \qquad (3)
```

For the first, sum binary Pinsker and use entropy subadditivity. The last follows from (2). For the middle claim fix a unit vector $u$ and set $`M=3T(u,\cdot,\cdot)`$, so $`\|M\|\le3K/\sqrt n`$ and $M$ has zero diagonal. Randomly partition the subset by iid fair coins into $`S,S^c`$. Pointwise $`x^\top M x=4\mathbb E_S x_S^\top M x_{S^c}`$. Under fair independent signs, conditional on $S$ and the signs in $`S^c`$ this last linear form including the factor four has coefficient norm at most $`12K`$. By Jensen and $`\cosh t\le e^{t^2/2}`$, the log moment generating function of $`u^\top B(X)`$ under uniform is at most $`(12K)^2t^2/2`$ at every real argument $t$. The entropy variational inequality followed by optimization in $t$ and $u$ gives (3).

### A bound allowing imperfect conditional independence

Consider a joint law of signs $`a,b`$ on disjoint sectors. Write $d$ for its divergence from uniform and $`I=I(a;b)`$. Then

```math
 |\mathbb E\, a^\top B(b)|\le C(d+\sqrt{nI}). \qquad (4)
```

Order the coordinates of $a$ and define $`p_i=\mathbb E[a_i\mid a_{\lt i}]`$, $`r_i=\mathbb E[a_i\mid a_{\lt i},b]`$. By the chain rule and binary Pinsker,

```math
 \sum_i\mathbb E p_i^2\le2d,\qquad  \sum_i\mathbb E(r_i-p_i)^2\le2I.
```

In the energy average replace $`a_i`$ by $`r_i`$. The part with $`r_i-p_i`$ costs at most $`3K\sqrt{2nI}`$ by Cauchy and the pointwise bound in (3). In the remaining part $`p_i`$ is a function of $a$, so replace the entire vector $`B(b)`$ by $`\mathbb E[B(b)\mid a]`$. By (3) and the conditional divergence chain rule, the expected squared norm of this vector is at most $`Cd`$. A second Cauchy proves (4). Conditioning on the successive coordinates matters because one sector may have strong correlations internally.

### A robust bound for one quadratic component

For an arbitrary word law $R$ and a visible quadratic law $q$ we obtain

```math
 |\mathbb E_R F|\le C\left(D(R\Vert U)+\sqrt{n D(R\Vert q)}\right). \qquad (5)
```

Take iid $`X,Y`$ from $R$. Set $`z=XY`$ coordinatewise and let $`a=(X+Y)/2`$, $`b=(X-Y)/2`$. Given $z$ these are signs padded with zeros on the agreement and disagreement sectors respectively. Under the corresponding pair from $q$, their conditional law factors because the identical quadratic scores cancel every edge crossing the sectors. This follows first for positive laws and then by continuity at masks with positive limiting mass. For finite divergence, the chain rule gives

```math
 \mathbb E_z I(a;b\mid z)\le2D(R\Vert q),\qquad  \mathbb E_z D(\mathcal L(a,b\mid z)\Vert U_z)\le2D(R\Vert U),
```

where $`U_z`$ is uniform on the two sectors and both expectations use the actual mask law. The first inequality uses that divergence to a product bounds mutual information. The pair-to-mask-and-sectors transformation is bijective. Apply (4) and Jensen to bound the unconditional cross energy.

By symmetry of $T$ and exchangeability of the copies,

```math
 \begin{aligned}  \mathbb E_R F &=\mathbb E F(a)+\mathbb E\,a^\top B(b),\\[0pt]
 \mathbb E F(a)&=\tfrac14\mathbb E_R F+  \tfrac14(\mathbb E_R X)^\top\mathbb E_R B(X).  \end{aligned}
```

The second identity uses independence of $`X,Y`$ in the expansion at their midpoint. By (3) the product of the two means is $`O(D(R\Vert U))`$. Moving the one-quarter term to the left gives (5).

### Charging the address under whole-word TV

Let $Q$ be a mixture with $M$ labels. Normalize the pointwise minimum of $`P,Q`$ to obtain $R$ when overlap is positive. Write $d$ for minus the log overlap. Then $`D(R\Vert P),D(R\Vert Q)\le d`$. Extend $R$ by the posterior label of $Q$. The mean divergence to the corresponding component is at most $d$ by the chain rule, and the mean divergence to uniform costs at most $`D(R\Vert U)+\ln M`$. Applying (5) conditionally and using Jensen gives, with $`u=\mathbb E_R F`$,

```math
 |u|\le C(D(R\Vert U)+\ln M+\sqrt{nd}),\qquad  0\le D(R\Vert U)\le d+\beta u-\psi(\beta).
```

For $`d\le c_0 v`$ with small absolute $`c_0`$, we have $`u\ge(7/16-c_0)v/\beta`$. Since $`C\beta\to0`$, absorb the $`C\beta u`$ term. Also $`\sqrt{nd}\le\sqrt{12c_0}\,v/\beta`$ for $`n\ge6`$. Choosing $`c_0`$ sufficiently small forces $`\ln M=\Omega(n\beta)`$. This proves the lower assertion including the overlap estimate. The information in a typical target draw relative to uniform is smaller by a diverging factor.

## A sublinear list by varying Gaussian precisions

The next construction uses only (2). Define the symmetric matrix $`A(x)=T(x,\cdot,\cdot)`$, linear in $x$ and of operator norm at most $K$ on sign words. Thus $`x^\top A(x)x=F(x)`$. Put

```math
 t=\beta^{1/3},\quad m=48,\quad  \theta_j=2\pi j/m,\quad c_j=\cos\theta_j,\quad  w_j=\frac{2}{m}\sin^2\theta_j(1+c_j),\quad s_j=2t\sqrt{w_j}  \qquad (0\le j\lt m).
```

The $`w_j`$ are nonnegative and sum to one. For $`tK\le1/4`$ introduce the positive definite precision matrices

```math
 R_j(x)=I-2c_j t A(x)+t^2 A(x)^2 .
```

Take a joint law on $x$ and $m$ real vectors $`z_j`$ of length $n$, proportional relative to uniform signs and Lebesgue measure to

```math
 \exp\left(\sum_{j=0}^{m-1}\big[-\tfrac12 z_j^\top R_j(x) z_j+s_j z_j^\top x\big]\right). \qquad (6)
```

At fixed $z$ the visible log score has degree at most two in $x$, even for the squared matrix term. At fixed $x$ the vectors are independent normal with means $`s_j R_j^{-1}x`$ and covariances $`R_j^{-1}`$. Integrating them gives the log marginal on signs up to a constant,

```math
 -\tfrac12\sum_j\ln\det R_j(x)  +2t^2 x^\top\left(\sum_j w_j R_j(x)^{-1}\right)x . \qquad (7)
```

### Cancellation on a finite circle

For a scalar $`|u|\le1/4`$,

```math
 \begin{aligned}  \prod_j (1-2c_j u+u^2)&=(1-u^m)^2,\\[0pt]
 \sum_j\frac{w_j}{1-2c_j u+u^2}&=1+\tfrac12 u+O(|u|^{45}).  \end{aligned}\qquad (8)
```

The product follows from the roots of unity. For the second line the coefficient of $`u^k`$ in the reciprocal denominator is $`U_k(c_j)`$, a Chebyshev polynomial of the second kind, by [DLMF (18.12.10)](https://dlmf.nist.gov/18.12#E10). Multiplying the two geometric series with ratios $`u e^{\pm i\theta_j}`$ also shows directly that $`|U_k(c_j)|\le k+1`$ and $`\sin\theta_j U_k(c_j)=\sin((k+1)\theta_j)`$. The weighted coefficient is therefore the uniform grid average of

```math
 (2\sin\theta+\sin(2\theta))\sin((k+1)\theta).
```

For $`0\le k\le44`$ discrete orthogonality gives one at zero, one half at one and zero elsewhere. Indeed all nonzero frequencies in the product have absolute value below 48. This proves normalization of the weights and the claimed remainder.

All matrices in (7) are polynomials in $`A(x)`$ or inverses of such polynomials. Apply (8) to $`u=t\lambda`$ for each eigenvalue $`\lambda`$ of $`A(x)`$. The log determinant contribution is bounded in absolute value by $`2n(Kt)^{48}`$. The second term of (7) becomes

```math
 2nt^2+t^3 F(x)+O(nt^2(Kt)^{45}).
```

Since $`t=n^{-1/24}`$ the two error bounds vanish uniformly. Subtracting the word-independent constant leaves $`\beta F(x)+o(1)`$. The normalized marginal $`\widetilde P`$ has pointwise likelihood ratio $`e^{o(1)}`$ to $P$, hence TV $`o(1)`$.

### Paying for the continuous observation with finite bits

Under (6), take as reference for $z$ a product of $m$ standard Gaussian vectors. For each $x$ the divergence of its conditional $z$ law from this reference is

```math
 \tfrac12\sum_j\left[  s_j^2\|R_j^{-1}x\|^2+\mathrm{tr}(R_j^{-1})-n+\ln\det R_j  \right]\le Cnt^2 .
```

Indeed $`\sum_j s_j^2=4t^2`$ and all precision eigenvalues lie between $`(1-Kt)^2`$ and $`(1+Kt)^2`$. For each eigenvalue $a$ the scalar $`a^{-1}-1+\ln a`$ is $`O((a-1)^2)`$ uniformly on this compact interval away from zero. There are only 48 vectors. By the chain rule $`I(X;Z)\le Cnt^2`$ under the joint law, with $Z$ here denoting the entire Gaussian observation.

Draw a list of $M$ iid observations from their marginal under (6), using their conditional word laws as components. For clarity, if $`\imath=\ln(\Pr(X\mid Z)/\widetilde P(X))`$ under the joint law, the negative part has expectation at most $`1/\mathrm e`$ by $`-s\ln s\le1/\mathrm e`$ on density ratios $`s\le1`$. The positive part therefore has expectation at most $`Cnt^2+1`$. At $`\tau=32(Cnt^2+1)`$ the upper tail is at most $`1/32`$. By [Cuff, Corollary VII.2, (106)](https://arxiv.org/pdf/1208.4415#page=16), the expected TV of the equal-weight list to $`\widetilde P`$ is at most the tail plus $`\tfrac12\sqrt{e^\tau/M}`$. This bound also follows directly by truncating each conditional word probability to zero above $`e^\tau\widetilde P(x)`$, charging the removed mass in expectation, then using the variance of the sample mean and Cauchy on the retained part. Thus the continuous input poses no restriction.

Taking $`M=\lceil 256 e^\tau\rceil`$ gives some fixed list with TV at most $`1/16`$ to $`\widetilde P`$. This reaches TV $`1/8`$ to $P$ eventually and $`\ln M=O(nt^2)=O(n^{11/12})`$. Each Gaussian value is built into the list and determines the visible pairwise coefficients. The decoder receives only a finite index, with no auxiliary continuous observation given at run time.

## Comparison and checks

The [preceding bound](j20-depend-random-three-spin.md) gives only order $`n\beta^2`$ as a lower bound at this scale. The [disjoint weak-bias argument](../information-dec20/i20-mix-vanishing.md) uses independent triple factors, absent here. [Stochastic Localization with Non-Gaussian Tilts, Theorem 3.1](https://arxiv.org/pdf/2412.12720#page=12) starts with a positive definite fourth-order tensor and decomposes it using squared quadratic scores plus a quadratic correction. The present input is a signed cubic and the final components are themselves quadratic. Cuff supplies the information-to-list conversion. The quantitative steps used here are the sector estimate (4) for distributed coefficients and the precision construction (6)–(8). No assertion about efficient computation of the list, a sharp exponent, or priority follows. Closing the gap would require a cheaper list or a stronger obstruction than (5).

The [finite checks](j20-depend-spin-information.py) test the sector decomposition on 256 masks and 16384 pairs. Integer arithmetic modulo the 48th cyclotomic polynomial tests 97 determinant coefficients and 96 reciprocal coefficients in (8). The [Lean file](j20-depend-spin-information.lean) checks the finite Cauchy step, midpoint polarization, low frequency selection and the scalar matching of the cubic coefficient at trust zero. The probabilistic and asymptotic arguments remain handwritten. Independent review open.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-spin-information.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-spin-information.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
