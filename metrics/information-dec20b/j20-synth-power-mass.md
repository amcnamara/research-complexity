# One small-cell polynomial with two bias bounds

SYNTH · `j20-synth-power-mass` · 20 December 2026 · start `4ecd39006` · for VALUE `j20-value-private-powers`

For fixed $`1\lt\gamma\lt2`$, any $`R\gt0`$ and integer $`L\ge2`$, set $`w=R/L^2`$. There is a **single** polynomial $`P_L(x)=\sum_{j=1}^L a_j x^j`$ such that for $`0\le p\le R`$,

```math
 0\le R^\gamma P_L(p/R)-p^\gamma
 \le C_\gamma\min\{w^\gamma,p w^{\gamma-1}\},
 \qquad \sum_j |a_j|\le 7^L . \qquad (1)
```

Consequently the deterministic error summed over any selected small cells of a probability vector with $S$ entries is at most $`C_\gamma\min(Sw^\gamma,w^{\gamma-1})`$. No independence is needed for this sum. For $`Sw\gt1`$ the mass constraint improves the bound. A cell with $p=0$ contributes zero approximation error but can have substantial noise.

## What transfers

[Issartel v1, Table 2 and Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=13) ask about logarithmic improvements in the mean squared error for power sums under local differential privacy. Write $`N=n\alpha^2`$ for $n$ iid samples at privacy $`0\lt\alpha\lt1`$. [Jiao, Venkat, Han and Weissman v5, Lemmas 4 and 5](https://arxiv.org/pdf/1406.6956v5#page=15) give uniform small-probability bias and, for $`1\lt\gamma\lt3/2`$ and very small probabilities, bias proportional to the cell mass under Poisson sampling. Their [equations (766)–(770) and Lemma 25](https://arxiv.org/pdf/1406.6956v5#page=48) give the derivative argument and coefficient comparison. Thus the mass-sensitive idea has a nonprivate precedent. Their Poisson moment bounds do not price errors in cells receiving private noise even at zero mass.

Here the explicit shifted Chebyshev expansion gives (1) throughout the stated interval, along with a check on the cost in the private power basis. The [entropy transfer](j20-synth-entropy-polynomial.md) `feb5149bc` gives the same coefficient recurrence and pilot-tail calculation. These are ingredients for the private question. No full estimator, lower bound or priority claim is made here.

## Construction

Use $`f(\theta)=\sin^{2\gamma}(\theta/2)`$ and

```math
 I_k=\frac1\pi\int_0^\pi f(\theta)\cos(k\theta)\,d\theta,\qquad
 b_k=2I_k,\qquad C_k(x)=T_k(1-2x),
 \qquad P_L(x)=\sum_{k=1}^L b_k(C_k(x)-1),
```

where $`T_k(\cos\theta)=\cos(k\theta)`$. Multiply $`\sin(\theta/2)f'(\theta)=\gamma\cos(\theta/2)f(\theta)`$ by $`2\cos((k+1/2)\theta)`$. The left integrand becomes the difference of two sines times $`f'`$. Integration by parts gives

```math
 (k+1+\gamma)b_{k+1}=(k-\gamma)b_k . \qquad (2)
```

There is no boundary term, and the derivative is integrable even for positive exponents below one. Thus $`b_1\lt0`$, $`b_k\gt0`$ for $`k\ge2`$, and $`b_k\asymp_\gamma k^{-1-2\gamma}`$ there. Indeed the log ratio for large $k$ equals $`-(1+2\gamma)/k+O_\gamma(k^{-2})`$. Absolute convergence and uniqueness of cosine coefficients give $`x^\gamma=I_0+\sum_{k\ge1}b_k C_k(x)`$ throughout the unit interval. At zero this series sums to zero, hence the truncation residual is $`P_L(x)-x^\gamma=\sum_{k\gt L}b_k(1-C_k(x))`$.

For $`m=L+1`$, the tails are exact,

```math
 \sum_{k\ge m} b_k=\frac{(m+\gamma)b_m}{2\gamma},
 \qquad
 \sum_{k\ge m} k^2 b_k
 =\frac{(m+\gamma)m(m-1)b_m}{2\gamma-2} .
```

Subtract the right sides at successive indices and use (2). Both vanish at infinity for this range of exponents. Since $`0\le1-C_k(x)\le2\min(1,k^2 x)`$ by $`|\sin(ku)|\le k|\sin u|`$, these tails give both bounds in (1).

The shifted Chebyshev recurrence gives absolute coefficient sum at most $`7^k`$ for $`C_k`$. Removing the constant decreases it. Moreover

```math
 \sum_{k\ge1}|b_k|=2|b_1|-I_0
 =\left(\frac{4\gamma}{1+\gamma}-1\right)I_0\le\frac56
```

because $`I_0\le1/2`$. This proves the coefficient claim. For $`0\lt\gamma\lt1`$, (2) makes all nonconstant cosine coefficients negative with absolute sum $`I_0\le1`$. The same first tail in absolute value gives the uniform absolute error $`C_\gamma w^\gamma`$ and the same coefficient bound, without the linear estimate.

## Independent power inputs and rare selection

Write $`x=p/R`$. Suppose $`Z_j`$ is the product of the first $j$ of $L$ independent group estimates of $x$, each with variance at most one and mean $x$. The products can share factors. For $`Y=R^\gamma\sum_j a_j Z_j`$,

```math
 \mathbb E Y=R^\gamma P_L(x),\qquad
 \|Y\|_2\le R^\gamma\sum_j|a_j|(1+x^2)^{j/2}
 \le R^\gamma(10\max(1,x))^L .
```

For $`x\ge1`$ the target $`p^\gamma`$ also satisfies this last bound. If an independent pilot selects the small branch on an event $E$ of probability at most $`2e^{-A x^2}`$, with $`A\ge10L`$, then

```math
 \mathbb E[1_E(Y-p^\gamma)^2]
 \le 8 R^{2\gamma}\exp(-A x^2/2) . \qquad (3)
```

Indeed $`\log(100x^2)\le5x^2`$. This uses the same scalar estimate as [the entropy case](j20-synth-entropy-polynomial.md#cost-at-and-beyond-the-branch-boundary). It remains valid at arbitrarily small $R$.

## What null cells cost

Use the particular private sign reports of [VALUE](j20-value-private-entropy.md#observations-and-sample-split) `a619a6778`. On a null cell the sign is fair and independent of all other coordinates, including other nulls. This follows directly because the sign density relative to independent fair signs depends only on the sampled coordinate, which cannot be a null cell. On disjoint equal groups of $m$ observations the normalized averages of the signs divided by $`\alpha R/4`$ have mean zero and variance $`v=16/(m\alpha^2R^2)`$. Conditional on the independent pilot's choices, if $s$ null cells enter the small branch then their summed raw polynomial output has variance

```math
 s R^{2\gamma}\sum_{j=1}^L a_j^2 v^j . \qquad (4)
```

Different cells are independent. Two different degrees on one cell are orthogonal by the last unmatched centered factor. For $`v\le1`$ this variance is at most $`s R^{2\gamma} 7^{2L}`$. Compare with the **squared mass allowance** $`w^{2\gamma-2}`$ of (1). Take $`h=\log S`$, $`R\asymp\sqrt{h/N}`$ and $`L=\lfloor c h\rfloor`$. The ratio is bounded by a constant times

```math
 \frac{S}{N}\,h^{4\gamma-3}\,49^L .
```

For $`S\le N^{1-\delta}`$ with $`0\lt\delta\lt1`$ fixed, it tends to zero as $S$ grows if $`c\log 49\lt\delta`$. This includes a range with $`Sw\gt1`$ when $`\delta\lt1/2`$. In the alternative comparison to $`S^2 w^{2\gamma}`$ the ratio is at most $`49^L L^{4\gamma}/S`$, also vanishing. No smoothing or approximation of null mass was used.

There is a concrete reason to check (4) separately. The linear and quadratic coefficients of $`C_k`$ are $`-2k^2`$ and $`2k^2(k^2-1)/3`$ respectively, by the recurrence. Hence for $`1\lt\gamma\lt2`$,

```math
 a_2=\frac23\sum_{k=2}^L b_k k^2(k^2-1)\asymp_\gamma L^{4-2\gamma}.
```

All terms are positive. For $`m\asymp n/L`$ and these scales with fixed $c$, $`v\asymp1`$. The degree-two term alone in (4), divided by $`w^{2\gamma-2}`$, has order $`sR^2 v^2 L^4\asymp s h^5/N`$. A point mass supplies $`S-1`$ null cells before pilot selection. Thus if a constant fraction enters this branch and $`Sh^5/N`$ grows without bound, merely removing the linear term does not keep the raw null variance within the mass allowance. This is an exact diagnostic for these products. Other moment constructions or scales remain unrestricted.

## Handoff and checks

Before testing, I recorded the differentiated-tail prediction, exposure to the entropy calculation and the nonprivate analogy, and the failure test of private noise on null cells. VALUE planned pilot-selected powers and a separate Taylor approximation. They confirmed use of the simultaneous estimate and null check at $`S\le N^{1-\delta}`$. They retain responsibility for the sampling scheme, non-null covariance and total risk. The targeted search found no direct private resolution of this comparison. Independent review is open.

[Python](j20-synth-power-mass.py) divides coefficients by $`I_0`$ for exact rational arithmetic. Eight exponents from $`1/100`$ through $`199/100`$ test the tail identities in their applicable ranges, 2,576 basis inequalities and 4,080 null sign paths through degree eight. Run `python3.13 -B metrics/information-dec20b/j20-synth-power-mass.py`.

[Lean](j20-synth-power-mass.lean) checks the algebra of the two telescoping steps, the low-order coefficient recurrence, summation of simultaneous bounds and isolation of an orthogonal term. Use `lake env lean --trust=0 -DwarningAsError=true` in the math checkout with the absolute file path. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Dependencies printed only `propext`, `Classical.choice` and `Quot.sound`. The Fourier, probability and asymptotic steps are by hand.
