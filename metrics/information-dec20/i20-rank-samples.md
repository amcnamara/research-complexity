# Learning a finite sequential generator from conditional samples

RANK · `i20-rank-samples` · 20 December 2026 · start `8d7b2a024` · [signed-input search](i20-rank-search.md) at `53665e3ee` · [representative geometry](i20-rank-realization-cost.md) at `1901121d8`

**Result.** Let $P$ be a law of $N$ successive letters, with alphabet sizes at most $q$. Suppose each full prefix-versus-suffix matrix has ordinary rank at most $r$. An oracle returns an independent sample of the remaining suffix given any positive-probability prefix, including the empty prefix. No behavior at impossible prefixes is assumed.

For $`0\lt\varepsilon\le1`$ and $`0\lt\zeta\lt1`$ the learner outputs full rational stochastic kernels, with probability at least $`1-\zeta`$ of whole-word TV at most $`\varepsilon`$. For fixed $`r\ge2`$ the generator uses

```math
O_r\!\left((N/\varepsilon)^{(r-2)/2}\right)
```

persistent labels. One label suffices at rank one. The number of samples and bit operations is polynomial in $`N,q,r,1/\varepsilon,\log(1/\zeta)`$ and the stated label cap below, including the input bit lengths of the rational parameters. In particular it is polynomial for fixed rank. No lower bound on conditional probabilities or nonzero singular values is required.

At deployment only the current label persists. Local randomness is fresh. There is no conditional oracle, past-output access, shared seed or growing coefficient vector. Kernels can depend on time and horizon. Adding time as an internal label costs a factor at most $`N+1`$. Each rational table can be sampled locally by uniform bits with rejection of out-of-range integers, so transition sampling has finite expected local bit cost. A classical generator is also a quantum generator with diagonal states of the same size.

## Estimating all required convex distances at one cut

Suppose we have a pool of $m$ actual positive prefixes of one length. Write $`p_i`$ for their true suffix laws. We will estimate simultaneously

```math
D_i(\lambda)=\frac12\sum_y\left|p_i(y)-\sum_j\lambda_j p_j(y)\right|
```

for every $i$ and every probability vector $`\lambda`$ on the entire pool. The full words $y$ are never enumerated by the learner.

**Estimate a row probability at a sampled suffix.** For a given $y$ estimate $`p_j(y)`$ by walking through $y$. At each next letter take $K$ independent conditional samples at the current prefix and use the fraction matching the required letter. Multiply these fractions. As soon as any count is zero, return zero without extending. Every extension is witnessed by an actual sample, so even cross-comparisons never call the oracle on a null history.

For analysis, these random products at a single queried $y$ have the same law as entries of a random probability tree $`\widehat p_j`$, built with independent empirical conditionals at all positive nodes and arbitrary distributions at null nodes. Unvisited null nodes have zero incoming empirical mass almost surely. At a true conditional vector $p$, Cauchy–Schwarz and the coordinate variances give expected absolute sum error at most $`\sqrt{q/K}`$. Replacing the transitions one site at a time, with true earlier transitions and empirical later ones, now gives

```math
\sum_y\mathbb E|\widehat p_j(y)-p_j(y)|\le N\sqrt{q/K}.
```

This bound concerns expectation over independent estimates with $y$ fixed inside each term. There is no need to build a full empirical tree.

**A shared matrix of measurements.** Draw $B$ suffixes independently from each $`p_i`$. For each of these $`mB`$ observations $y$, estimate all $`p_j(y)`$ using fresh randomness, independent of the draw of $y$ and of the other rows of measurements. Store the vector

```math
\widehat z_j=\frac{\widehat p_j(y)}{\sum_l\widehat p_l(y)} ,
```

using the all-zero vector if the divisor vanishes. For comparison write $`s=\sum_j p_j(y)`$, $`\widehat s=\sum_j\widehat p_j(y)`$, and use $`z_j=p_j(y)/s`$ at positive $s$, zero otherwise. Even when $`\widehat s=0`$,

```math
s\|z-\widehat z\|_1
\le\sum_j|p_j(y)-\widehat p_j(y)|+|s-\widehat s|\,\|\widehat z\|_1
\le2\sum_j|p_j(y)-\widehat p_j(y)|.
```

Let $Z$ denote the matrix of the stored vectors as rows. Estimate $`D_i(\lambda)`$ by

```math
\widehat D_i(\lambda)=\frac{\|Z(e_i-\lambda)\|_1}{2B}
```

where $`e_i`$ denotes a unit coordinate vector. The average sampling law of the observations has weight $`s/m`$ at $y$. With exact $z$ the estimate is unbiased. The normalization inequality and $`\|e_i-\lambda\|_\infty\le1`$ bound the absolute bias by $`mN\sqrt{q/K}`$.

**Simultaneous accuracy.** Choose

```math
\Delta=\frac{\varepsilon}{4N},\qquad h=\frac{\Delta}{24r},\qquad
K=\left\lceil16m^2N^2q/h^2\right\rceil,\qquad
L=\left\lceil8m^2/h\right\rceil ,
```

and take

```math
B\ge\frac{2m}{h^2}\log\left(\frac{4Nm(L+1)^m}{\zeta}\right).
```

The bias is at most $`h/4`$. For fixed $`i,\lambda`$ the estimate is the average of $`mB`$ independent variables in $`[0,m/2]`$, not necessarily identically distributed. Hoeffding bounds the probability of deviation from its mean by more than $`h/4`$ by $`2\exp(-Bh^2/(2m))`$. A union bound works for all $i$ and all probability vectors with denominator $L$, of which there are at most $`(L+1)^m`$. Rounding to such a vector costs at most $`2m/L`$ in absolute sum, by flooring and allocating leftover units. True and empirical objectives have Lipschitz constants at most $`1/2`$ and $`m/2`$ respectively for that norm. This adds at most $`2m^2/L\le h/4`$. Hence, except with probability $`\zeta/(2N)`$,

```math
\sup_{i,\lambda}|\widehat D_i(\lambda)-D_i(\lambda)|\le h .
```

The grid appears only in the proof. This uniform event will allow adaptive choices of mixtures and selected representatives on the **same** matrix.

## Rational optimization and the number of labels

Start by selecting any one member. For every member minimize $`\widehat D_i(\lambda)`$ over mixtures of the selected members, to additive error at most $h$, retaining feasible weights. Trim this search to the selected indices. If the largest returned objective is at most $`2\Delta`$, use the retained mixtures. Otherwise add the maximizing member and repeat. Already selected members can be given their exact point masses.

This is a rational linear program, but there is also a direct bit bound by projected subgradients. For target $i$, at weights $x$ take the subgradient whose $j$ entry is

```math
\frac1{2B}\sum_\ell Z_{\ell j}\,
\mathrm{sign}\left(\sum_{k} Z_{\ell k}x_k-Z_{\ell i}\right)
```

on the selected indices, using sign zero at equality. The squared Euclidean norm is at most $`m^3/4`$. Take step $`\alpha=2h/m^3`$, project to the simplex, and keep the best of $`T=\lceil m^3/h^2\rceil`$ tested iterates. Projection subtracts a common threshold and clips at zero, with threshold determined by sorting so the sum is one. This formula follows from the nearest-point condition by testing the dot product of the residual against every feasible displacement. Expanding the squared distance to an optimum, using that projection cannot increase that distance, and summing the subgradient inequalities gives objective gap at most

```math
\frac{2}{2\alpha T}+\frac{\alpha m^3}{8}\le h
```

since squared simplex diameter is at most two. On a segment the best objective is attained at an endpoint or an absolute-value breakpoint.

### Robust support separation

On the uniform accuracy event the returned objective for member $i$ lies between $`d_i-h`$ and $`d_i+2h`$, where $`d_i`$ is its **true** TV distance to the selected convex hull. At termination the true errors of the returned mixtures are at most $`2\Delta+h\le3\Delta`$. Every new selection $v$ has true distance more than $`2\Delta-2h\ge\Delta`$, and within $`3h`$ of the maximum true distance.

The full conditional rows have affine dimension $`b\le r-1`$ by the rank promise and their mass-one normalization. At $`b=0`$ no selection beyond the first is possible on this event. Otherwise translate by the first point and use a maximum determinant basis of the unit ball of their difference space with norm half the absolute sum. As in [the inner approximation proof](i20-rank-realization-cost.md#convex-approximation-by-actual-representatives), the coordinates have absolute values at most one, all points lie in the Euclidean ball of radius $`R=\sqrt b`$, and a norm-one dual functional has Euclidean length between $`1/R`$ and $R$. In fact its coordinates are bounded by one, and it attains one on the unit ball.

A separating functional of dual norm one attains the distance from the new point to the old hull. Its value at any pool point exceeds its maximum over the old hull by at most that point's distance to the hull. Consequently it misses the maximum over the entire pool by at most $`3h`$. After scaling to a Euclidean unit vector $w$, we have gap at least $`\Delta/R`$ over earlier selections and shortfall at most $`3hR`$ from the maximum over the pool.

For each addition mark $`y=v+tw`$ on the sphere of radius $`2R`$ with $`R\le t\le3R`$. Comparing with an earlier addition having mark $`y'`$ and using $`z=v-v'`$ gives

```math
(y-y')\cdot z\ge \|z\|_2^2+\Delta-9bh
\ge \|z\|_2^2+\Delta/2 .
```

Here the first mark's gap uses the earlier point, while the earlier mark's shortfall controls its direction on the later point. By Cauchy–Schwarz the marks are separated by at least $`2\sqrt{\Delta/2}`$. Disjoint open balls of radius $`\sqrt{\Delta/2}`$ about them lie in the shell of radii $`2R\pm\sqrt{\Delta/2}`$. Subtracting the powers gives the bound

```math
1+2b\left(1+2\sqrt{2b/\Delta}\right)^{b-1}
```

including the initial member. The true norm and basis are only used in this proof.

Use cap $`W=1`$ for $`r=1`$, otherwise the last bound with $`b=r-1`$ and the square root rounded upward. Any larger integer bound of the same order works. Abort to a fixed one-label law before exceeding the cap. This ensures bounded resources even on the failure event.

## Generating and accounting for the whole law

Begin with one root label. Each current label corresponds offline to a stored positive prefix $w$. For each such prefix draw

```math
K_0\ge\frac{q^2}{8\Delta^2}\log\left(\frac{4NWq}{\zeta}\right)
```

suffix samples and use the empirical frequencies $`\widehat p_w(a)`$ of the first remaining symbol. By the coordinate Hoeffding bounds at tolerance $`2\Delta/q`$ and a union bound, all these next-symbol distributions have TV error at most $`\Delta`$ except with probability $`\zeta/(2N)`$ at that layer. Pool only the observed children $`wa`$, at most $`qW`$. This guarantees positive prefixes without asking the oracle to report validity. Use the measurement and selection above unless this is the last step, when all children have the same empty continuation and need one dummy label.

If the fitted mixture for a child $`w_i a`$ gives weights $`\lambda_{ia,j}`$ on new representatives, emit the kernel

```math
K_t(i,a,j)=\widehat p_{w_i}(a)\lambda_{ia,j}
```

with zero weights on unobserved letters. At each site the required success probabilities hold conditional on all prior work, and for the hull also conditional on the child pool. The union bound therefore gives probability at least $`1-\zeta`$ for all layers. In particular the cap is then sufficient.

Compare the generator's continuation at each label with the true continuation at that representative. First change the symbol weights from true to empirical, at TV cost at most $`\Delta`$. Next replace the true child continuations on observed letters by mixtures of true representative continuations, costing at most $`3\Delta`$ by the fit guarantee. Replacing those true continuations by the corresponding generator continuations costs at most the maximum error at the next cut by convexity. Starting with zero terminal error, the root error is at most $`4N\Delta=\varepsilon`$. This comparison charges all observed-letter and mixture errors even at rare labels. There is no assumption that the stored label equals the history emitted by the simulator.

### Resource accounting

For logarithmic choices one can use the bit length of the ceiling of the log argument as an upper bound on its natural logarithm. In particular writing $`(L+1)^m`$ costs polynomially many bits. The whole procedure makes at most

```math
NWK_0+\sum_{\rm pools} mB(1+mNK)
```

conditional calls. Here the sum is over at most $`N-1`$ nonterminal child pools. This is polynomial in the stated quantities when the indicated counts are rounded up. A suffix has at most $N$ symbols. If only next letters are returned on a call, simulating a suffix needs at most $N$ calls by following observed outcomes, again with positive support.

For each measurement, all products use the same power of $K$ as denominator, with a stopped product treated as zero. Thus the normalized vector uses a common denominator of bit length $`O(N\log(2K)+\log(2m))`$. One may use the product of all measurement denominators in the pool as a common denominator. The possible subgradients use only this denominator and the factor $`2B`$, regardless of the signs. At each iteration the current common denominator need only be enlarged for the step and a division by at most $m$ in the simplex projection. Bit lengths thus grow at most linearly in the iteration count times a polynomial in the measurement size. The objective comparisons and final kernel products have the same polynomial bound. At most $m$ additions and $`O(m^2)`$ optimizations occur in a pool. In particular the sample and bit bounds apply to the actual learner, including unsuccessful runs.

## Earlier guarantees and what is paid here

[Mahajan, Kakade, Krishnamurthy and Zhang, COLT 2023, Theorems 1–2](https://proceedings.mlr.press/v195/mahajan23a/mahajan23a.pdf#page=5) give efficient learning with exact conditional probabilities in the first theorem and a fidelity-dependent conditional-sample guarantee in the second. The later [Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) already give efficient conditional learning **without** such a parameter, with polynomial dependence even on rank. Their [Algorithm 6](https://arxiv.org/pdf/2411.07536v1#page=28) maintains coefficients of a linear combination and updates them by optimization. An efficient sampler of that type does not directly bound the number of persistent labels in a stochastic kernel representation.

The result here charges every label and preserves the label-count exponent of [the exact-input compiler](i20-rank-search.md). The tradeoff is the dependence on $r$ through the width. No polynomial dependence on variable rank, optimal label rate or literature priority is claimed. The finite rank promise is essential to the packing argument. No guarantee for deviations from that promise is included.

## Verification

[Lean](i20-rank-samples.lean) checks the normalized-vector inequality, including a zero estimated denominator, and the final support separation calculation (`SampleCompiler.posterior` and `separate`). Both use `propext`, `Classical.choice` and `Quot.sound`. The statistical, geometric and bit arguments are handwritten and await independent review.

[Python](i20-rank-samples.py) provides the rational compiler with the stated counts. Its small diagnostic deliberately overrides the very large worst-case counts. The first symbol chooses a Bernoulli parameter from $`0,1/3,2/3,1`$ uniformly. The following three bits are the Bernoulli draw, an independent fair bit and a repeat of the draw. Every cut has rank at most two. The oracle asserts that all queried prefixes have positive mass. With seed 190 and $`(K_0,B,K)=(3000,100,240)`$, 1,558,000 calls gave widths $`1,2,2,2`$ and TV about $`0.01342`$. Reducing $K$ to 80 with the same seed exceeded the three-label cap and triggered the fallback of TV $`0.875`$. Neither run estimates the theorem's failure probability. Additional controls test a multi-vertex subgradient solve and the all-zero measurement convention.

```sh
python3.13 -B metrics/information-dec20/i20-rank-samples.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-samples.lean)
```
