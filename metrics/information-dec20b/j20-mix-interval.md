# Weighted intervals cost polynomially many visible pairwise components

MIX · `j20-mix-interval` · Transfer from [Hansen and Podolskii, Theorem 7](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) to [the level set bound](j20-collective.md#the-price-of-a-level-set) at `bb925f909`, independently checked at [`8271ff2d9`](j20-check-collective.md). The supervisor suggested the first-crossing proof and identified the source. The threshold decomposition is prior work. New mixture calculation handwritten, partial Lean checks, independent review pending.

## Uniform statement

Let $`x\in\{0,1\}^n`$, $`n\ge1`$. Take any real affine statistic $`a(x)`$ and any real interval $I$, allowing open, closed, half-open, singleton and unbounded intervals. Suppose $`E=\{x:a(x)\in I\}`$ is nonempty. Give every word weight $`\exp Q(x)`$ for an arbitrary real quadratic polynomial $Q$, with no bounds on its coefficients. Then the law conditioned on $E$ is exactly a mixture of at most

```math
 K_n=\left[(n+1)(n+2)\left(1+\left\lceil(n+1)\log_2(n+1)\right\rceil\right)\right]^2\space
 =O(n^6\log^2(n+1))\qquad (1)
```

visible pairwise Gibbs laws in closure. With finite positive factors the same count suffices at every positive global TV tolerance. The partition and count are independent of the background, even when the event has arbitrarily small probability.

The graph is complete. One hidden label is chosen before drawing the visible word. There are no other latent variables. Sampling randomness, arbitrary real parameters and the work of finding the parameters and normalizers are free. This is a representation result. It also applies to a background in closure if the event has positive mass there, by continuity of conditioning and compactness at fixed count.

## From a cut to disjoint affine equations

The author PDF of [Exact Threshold Circuits, Proposition 1 and Theorem 7, pp. 4–5 for the latter](https://cs.au.dk/~arnsfelt/Papers/exactcircuits.pdf#page=4) converts an arbitrary threshold into a polynomial-size **disjoint** union of exact affine tests. We give the details needed to price the mixture. A bound on integer bit length alone would allow exponentially many distinct sums, and overlapping accepting cells could change the target weights.

Consider a single endpoint, testing membership on its prescribed side. Constant tests are immediate. For a nonconstant test the closest accepted and rejected projected values are separated in the required order. Orient the projection and choose a separating threshold in the gap. This makes the test strictly signed even in the original presence of boundary ties.

For completeness write $`\sigma_x\in\{-1,1\}`$ for these desired signs, positive for acceptance. The inequalities

```math
 \sigma_x\,w^\mathsf{T}(1,x)\ge 1\qquad(x\in\{0,1\}^n)
```

are feasible by scaling. Their normals span dimension $`N=n+1`$. There is a feasible point with $N$ independent tight constraints. Indeed if the tight normals have smaller rank, move orthogonally to them in a direction decreasing some other left side until a new constraint is tight. Repeat. Cramer's rule and multiplication by the absolute determinant at such a point give integral coefficients with absolute values at most $`N!`$ by expansion of the determinants. The signs are preserved. Put $`L=1+\lceil N\log_2 N\rceil`$. All coefficients have magnitude below $`2^L`$.

Use $`x_0=1`$ and include the intercept in the truncations

```math
 F_s(x)=\sum_{i=0}^n \left\lfloor w_i/2^s\right\rfloor x_i,\qquad\space
 F_s=2F_{s+1}+e_s,\qquad 0\le e_s\le N .
```

Each digit is zero or one even for negative coefficients, using floor division. We have $`F_L\le0`$. When scanning downward from $L$ to zero, strict positivity persists. That is the only monotonicity needed. The stronger unqualified comparison $`F^{(l)}\le F^{(l-1)}`$ in the proof on page 4 need not hold at negative values, as a constant coefficient $`-4`$ illustrates. This does not affect the decomposition.

Each accepted word has a unique $`0\le s\lt L`$ satisfying $`F_{s+1}\le0\lt F_s`$. At that crossing the old value lies in $`[-N,0]`$ and the new value lies in $`[1,N]`$. Conversely these two membership conditions force acceptance. Pinning the two exact integer values thus partitions the accepted set into at most $`LN(N+1)`$ cells. Each cell uses two affine equations. Apply this separately to the two endpoints and intersect the two partitions. This yields (1) with at most four affine equalities per cell. Empty cells are removed.

## Mixture and leakage

Let $C$ be a retained cell, let $`P_Q`$ be the normalized background, and set $`R=\max Q-\min Q`$. Write $`D_C`$ for the sum of squares of the affine residuals for $C$. This polynomial has degree at most two, vanishes precisely on $C$, and is at least one on its complement by integrality. Thus

```math
 Q_C^{(\lambda)}(x)=Q(x)-\lambda D_C(x)
```

is a permitted log score. The resulting law is exactly proportional to the intended weights on $C$ and has outside probability at most $`2^n\exp(R-\lambda)`$. The bound uses a single retained word to lower-bound the normalizer. This outside probability equals its TV distance from $`P_Q(\cdot\mid C)`$. For $`0\lt\epsilon\lt1`$ take $`\lambda\ge R+n\log2+\log(1/\epsilon)`$ and mix these laws with probabilities $`P_Q(C)/P_Q(E)`$. By disjointness the corresponding conditional laws mix to the exact target. Convexity of TV gives the stated tolerance, and taking the finite-size limit proves exactness in closure. Strengths may depend on the background. A penalty fixed only from the geometry can fail if a forbidden word receives an arbitrarily large background field.

## Consequence for coarse population measurements

Consider the [population-statistic comparison](../2026-12-20-information-literature.md#depend--population-counts-and-k-pairwise-models-in-retinal-neuroscience). An arbitrary potential on $b$ interval bins of one weighted affine statistic costs at most $`bK_n`$ labels in closure by mixing the binwise conditionals. Zero bin weights are permitted if the target has positive total weight. This gives a uniform cheap class regardless of the number of distinct unbinned levels. The [nonlinear statistic in the coordinator example](j20-collective.md#one-statistic-with-few-values-can-still-be-expensive) has few levels but lacks this guarantee.

For finite log tilts $`v_C`$ constant on the cells, one can obtain uniform relative error with positive factors, still at the same count. Sum the soft weights $`\exp(Q(x)+v_C-\lambda D_C(x))`$ over all cells. On any word the ratio to the target unnormalized weight lies between one and

```math
 1+bK_n\exp(\max_C v_C-\min_C v_C-\lambda).
```

The containing cell contributes exactly the desired weight. Normalize the sum, giving each normalized component its share of the total normalizer. The pointwise normalized ratio stays between the reciprocal and the upper bound. In this guarantee for positive tilts even the additional penalty strength can be chosen independently of $Q$. No claim is made about a growing collection of different affine measurements.

## Checks

[Lean](j20-mix-interval.lean) verifies the signed digit estimate, persistence, uniqueness and existence of the crossing, and the bounds at the crossing. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, `--trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound`. Integerization, counting, composition and probability bounds remain handwritten. No priority claim.

Run `python3.13 -B metrics/information-dec20b/j20-mix-interval.py`. The [exact checks](j20-mix-interval.py) cover 228,488 signed inputs, 364 endpoint conventions and choices giving 1,367 nonempty cells, and a cancellation example rescaled to width $`2^{-2048}`$. They verify the vanishing of all terms above degree two in each penalty. A separate rational example conditions on an event of probability below $`2^{-200}`$ and checks normalization and TV below $`1/1024`$ for the five positive components.
