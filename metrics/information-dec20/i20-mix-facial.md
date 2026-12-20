# Polynomial visible mixtures with zeros and a fixed cap

MIX · i20-mix-facial · Start `458541b21` · Hand proof with partial checks.

## Criterion

Let $p$ be any fixed probability table on a finite alphabet $`\Omega`$, with support $S$, and let $`W:\Omega\to\mathbb R^d`$ be fixed real features. For $`P=p^{\otimes n}`$ allow one hidden label drawn before generating all the visible letters. Its component has log score

```math
 c+\sum_i h_i^\mathsf T W(X_i)+
 \sum_{i\lt j}W(X_i)^\mathsf T A_{ij}W(X_j)
```

on the complete graph, with unrestricted linear fields and each entry of each combined matrix bounded in magnitude by a fixed $`a\ge0`$. Entries are measured in the original features. Fields and matrices may differ across labels and the matrices need not be symmetric. There are no other hidden variables. Sampling randomness is free. Use natural logs and a fixed global TV tolerance $`0\lt\epsilon\lt1`$.

**Polynomial label count is equivalent to both of the following conditions.**

1. The support is facial. Some linear functional of $W$ has exactly $S$ as its maximizing set on $`\Omega`$.
2. On $S$ the [capped quadratic test](i20-mix-featurecap.md) holds. There are $`c_0,h`$ and a symmetric matrix $G$ satisfying

```math
 \begin{aligned}
 |G_{ij}|&\le a,\qquad v^\mathsf T G v\ge0
 \quad(v\in\mathrm{span}\{W(x)-W(y):x,y\in S\}),\\[0pt]
 \log p(x)&=c_0+h^\mathsf T W(x)+W(x)^\mathsf T G W(x)/2
 \quad(x\in S).
 \end{aligned}
```

When these hold, at most $`\binom{n+|S|-1}{|S|-1}`$ labels suffice at every positive tolerance. Failure of either condition forces superpolynomial count. More precisely, for **nonfacial** $S$ every component $Q$ satisfies for all sufficiently large $n$,

```math
 -\log\mathcal A(P,Q)\ge c_{p,W,a}(\log n)^3,\qquad
 \mathcal A(P,Q)=\sum_X\sqrt{P(X)Q(X)},\qquad c_{p,W,a}\gt0.
 \qquad (1)
```

The same claims hold if limits of components are allowed. Positive finite fields cannot give exact zeros. In the closure, the sufficient construction is exact.

## Positive restriction and exposing field

If a mixture is within tolerance, condition its entire law on $`S^n`$, which has positive mass. Overlap with $P$ cannot decrease because every probability on the target support only increases. The result is a mixture on $S$ with each label reweighted by its component's mass on $`S^n`$ and with zero-mass labels omitted. The fields and cap on all surviving labels are still legal. One may first approximate by positive tables at a slightly larger fixed tolerance below one. The positive theorem at `125367664`, independently checked at [`d6579429e`](i20-check-featurecap.md), now gives necessity of the second condition.

If both conditions hold, use the [exact exchangeable simulation](i20-check-featurecap.md#exact-reduction-to-count-vectors) on $S$, retaining the actual representatives $`-G`$ on all edges. Extend all scores to $`\Omega`$ by the same feature formulas. An exposing field normalized to have maximum zero by a constant shift can be added with an arbitrarily large positive coefficient at every site. This leaves the conditional table on $`S^n`$ unchanged and sends all mass outside $`S^n`$ to zero at each fixed length and label. There are finitely many labels, so one finite coefficient suffices at any positive tolerance. This argument also covers full or singleton supports and redundant features.

## Why nonfacial supports cost more than any polynomial

The proof combines [the activation from `7f192e4b8`](i20-synth-face.md#an-alternative-to-matching-the-local-covariance-range) used for [support zeros](i20-mix-zeros.md) with the [deterministic low-information section](i20-check-polynomial.md#deterministic-selection-of-a-section) from `3f2bfc436`. The fixed coefficient cap permits a direct bound on the cost of destroying a small fraction of the original correlations. No extension of a covariance inverse to new directions is required.

### A signed direction opening the support

Fix $`x_0\in S`$. Project the differences $`W(x)-W(x_0)`$ for $`x\notin S`$ orthogonally off the span of differences inside $S$. If zero lies outside the convex hull of the projected points, strict separation gives a linear functional constant on $S$ and strictly smaller elsewhere. Thus when $S$ is nonfacial a convex combination of outside feature vectors is an affine combination of feature vectors on $S$. Subtract the latter combination from the former to obtain a signed vector $v$ with

```math
 \sum_x v_x=0,\qquad \sum_x v_x W(x)=0,\qquad
 v_x\ge0\ (x\notin S),\qquad \sum_{x\notin S}v_x=1. \qquad (2)
```

The new letters need not individually lie in the old affine span.

### Pinning a section

If (1) fails, take a subsequence with affinity loss $`o((\log n)^3)`$, using positive components by continuity. Start with $`u=\sqrt{P Q}/\mathcal A(P,Q)`$ supported on $`S^n`$, and $`q=Q`$. At any stage $m$ is the number of remaining sites, $`u,q`$ their conditional laws, and $`u_i,q_i`$ the single-site marginals. The component $q$ remains normalized over the **full** remaining alphabet. Define

```math
 \Phi=D(u\Vert p^{\otimes m})+D(u\Vert q)
       +\sum_i H(u_i)-H(u),\qquad
 Z_m=\sum_{i\lt j} I_u(X_i;X_j).
```

Initially the first two terms sum to minus twice the log affinity and the total correlation is at most the first term. Thus $`\Phi_0=o((\log n)^3)`$. On revealing site $j$ under $u$ the expected drop is

```math
 D(u_j\Vert p)+D(u_j\Vert q_j)+\sum_{i\ne j}I_u(X_i;X_j)
```

by the chain rules. Choose a vertex maximizing the last sum and an outcome of positive probability achieving at least the expected drop. On this branch $`\Phi`$ never increases, and the drop is at least $`2Z_m/m`$. Summing until just below $`\sqrt n`$ sites remain and using the harmonic sum gives one section with

```math
 m\ge\sqrt n,\qquad Z_m=o((\log n)^2),\qquad
 D(u\Vert q)\le\Phi_0,\qquad
 \sum_i D(u_i\Vert p)\le\Phi_0. \qquad (3)
```

Conditioning has changed only fields and constants in the surviving score. It has imposed no restriction on the magnitude of the resulting fields.

### A trial with larger entropy

Call site $i$ good if $`u_i(x)\ge\min_{y\in S}p(y)/2`$ for every $`x\in S`$. All but $`o(m)`$ are good by (3) and Pinsker. For fixed sufficiently small $`\lambda\gt0`$, the law $`r_i=u_i+\lambda v`$ at a good site is nonnegative, retains a uniform floor on $S$, and has exactly the old feature mean by (2). Set $`t=n^{-1/4}`$. Independently at each good site, retain the old letter with probability $`1-t`$ or replace it with an independent draw from $`r_i`$. Keep the other sites untouched. Write $M$ for the resulting law and $`t_i`$ for the site's refresh probability, either zero or $t$.

At a good site the marginal now equals $`u_i+t\lambda v`$. The new cells alone give entropy at least $`t\lambda\log(1/t)`$ for $`\lambda\le1`$, by their total mass and the bound $t$ on each one. The old cells change entropy by at worst $`-O(t)`$ by the floor. Total correlation contracts under the product of these site channels by divergence data processing, so

```math
 H(M)-H(u)\ge (m-o(m))\big(t\lambda\log(1/t)-O(t)\big).
```

Every feature mean remains identical. Even a field arbitrarily large in a direction constant on $S$ therefore contributes zero to the change of expected log score. For distinct sites the centered cross moment is multiplied by $`(1-t_i)(1-t_j)`$, since conditional on the original word the two refreshes are independent. Write $`c_{ij}`$ for the original expected centered edge score. By the bounded coefficient entries, fixed finite features and Pinsker applied against the product of the two marginals,

```math
 |c_{ij}|\le C_{W,a}\sqrt{I_u(X_i;X_j)}.
```

Thus even with arbitrary skew matrices the score loss is at most

```math
 2t\sum_{i\lt j}|c_{ij}|\le 2C_{W,a}tm\sqrt{Z_m}=o(tm\log n).
```

The total gain in entropy plus expected log $q$ is therefore at least a fixed positive multiple of $`tm\log n`$. But that gain equals $`D(u\Vert q)-D(M\Vert q)\le\Phi_0`$. This contradicts (3) because $`tm\ge n^{1/4}`$. This proves (1) without assuming any lower bound on the covariance in the newly activated directions.

Finally, affinity of any mixture of $`M_0`$ labels is at most $`\sqrt{M_0}`$ times maximum component affinity by subadditivity of the square root and Cauchy–Schwarz. It is at least $`1-\epsilon`$ when within the TV tolerance. Hence nonfacial support forces $`\log M_0\ge2c_{p,W,a}(\log n)^3+2\log(1-\epsilon)`$.

## Sign equality with unused directions

Take all four binary sign pairs and $`W(x,y)=(x,y)`$. Give equal probabilities to $`(1,1)`$ and $`(-1,-1)`$, and zero to the other two letters. The restricted test passes with $`G=0`$. The support is nonfacial. The signed vector with entries $`-1/2`$ on the support and $`1/2`$ off it satisfies (2). Neither missing feature vector is in the old affine span $`x=y`$. An arbitrary multiple of $`x-y`$ vanishes on the support and charges the two new letters with opposite signs. Their simultaneous insertion cancels this field exactly, even if its coefficient grows arbitrarily with $n$. Thus (1) applies.

For any fixed $`a\gt0`$ this example really has intermediate cost. To see the upper side, take the positive product with one-site log score $Jxy$ plus normalization, $`J=\log n`$. Its global TV from the target is at most $`n e^{-2J}=1/n`$. Use $n$ unit sign columns divided by the square root of their dimension $`d_0=O_a(\log^3 n)`$, with all distinct absolute inner products at most $`a/J`$. Such columns exist by independent signs and the union bound, since each pair fails with probability at most $`2\exp(-d_0a^2/(2J^2))`$ once $n$ is large. Denote the columns by $`u_i`$.

As in [the Gaussian construction](i20-synth-gram.md), multiply this product by the conditional identity-covariance Gaussian density of mean $`\sqrt J\sum_i u_i(x_i+y_i)`$. At a fixed field the square in the Gaussian log density cancels all matched terms. The cross matrices have entries $`-J\langle u_i,u_j\rangle`$, within the cap. For a centered proposal of covariance $`(1+n^3)I`$, the density ratio is at most

```math
 H=(1+n^3)^{d_0/2}\exp(2Jn^2/n^3)
```

by completing squares and the triangle inequality. Its expectation at each word is one. With $`\lceil H^2 n^5\rceil`$ draws, Hoeffding and a union bound over $`4^n`$ words give a list having all averaged ratios within $`1/n`$ of one. Normalize the resulting sum once, using individual masses as weights. The TV error tends to zero and log count is $`O_a(\log^4 n)`$. Thus the lower and upper powers of the logarithm are three and four, respectively. The support decision does not require closing this gap.

## Verification

[Python](i20-mix-facial.py) runs with `python3.13 -B`. It checks all eight choices of active sites and four refresh probabilities on three correlated pairs with skew edge matrices. Across 16,384 transitions it verifies normalization, all means, exact cancellation of fields including coefficients at least $`2^{400}`$ on $`x-y`$, and 96 centered edge identities with rational arithmetic. The entropy comparisons use floating point.

[Lean](i20-mix-facial.lean) covers the scalar attenuation, the sum of signed edge losses, and simultaneous activation against arbitrary linear fields for sign equality. Lean 4.19.0 on Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero with standard axioms only. The selection of a section, entropy comparison, positive-alphabet input, constructions and asymptotic conclusions are hand arguments. Independent review and priority remain open. The criterion concerns a fixed finite entry cap. Neither unrestricted strengths nor a varying cap follow from the cost estimate.
