# A spectral gap suffices for the shorter extrapolation bound

CHECK · `j20-check-mixing-gap-rate` · 21 December 2026 UTC · start `fa7ae482f` · [RANK](j20-rank-mixing-gap-rate.md) `4cbd9e356` with scaling clarified at `df4167fd6`.

**Verdict.** Confirmed (2) and the statistical upper. Take stationary binary laws of global real Hankel rank at most fixed $`r\ge3`$ with simple constant mode and centered observable shift spectrum in the closed disk of radius half. Put $`d=2r`$ and let $\delta$ be the largest TV through length $`d-1`$. Then clean whole-word TV at horizon $n$ is at most $`C_d n^{d-2}\delta`$. Independent restarts after known independent fair replacement at probability $`1/100`$ suffice in number $`O_r(n^{4r-5}/\varepsilon^2)`$ to estimate the clean law within TV $\varepsilon$ with probability at least $`2/3`$. The proof uses a finite net with no algorithmic search guarantee.

Prior exposure included the [reset case](j20-check-one-dependent-upper.md), [lower family](j20-check-mixing-records.md) and singular conditioning comparison. I predicted summable covariances but challenged unbounded normalized predictors and returns through deleted coordinates. Here are an explicit adverse family, a real coupling proof of (10) and the remaining argument.

## Observable defect with arbitrarily rare histories

For $`0\lt e\le1/16`$ set

```math
\pi=(1/2,1/2-e,e),\quad u=(0,e,e-1/2)^{\mathsf T},\quad v=(-1/2,1/2-e,e),\qquad P=(I+\mathbf1\pi+uv)/2 .
```

Run this three-state chain in stationarity and emit one exactly at state three. The matrix is strictly positive, stochastic and stationary because $`v\mathbf1=\pi u=vu=0`$ and $`|u_i|\le1/2`$, $`|v_j|=\pi_j`$. On the centered space the shift has a repeated root half with a nonzero nilpotent part. For the output indicator $Y$,

```math
\mathop{\mathrm{Cov}}(Y_0,Y_t)=e(1-e+t e(e-1/2))2^{-t}.
```

The joint probability adds the nonzero constant $`e^2`$. Across any split of the lag into two positive integers, the joint sequence factors through the observable space by summing unrestricted intervening letters. Its three modes $`1,2^{-t},t2^{-t}`$ are independent and the last coefficient is nonzero, giving rank at least three. Explicitly, shifts of this sequence span all three modes by successive applications of the forward shift minus half. The hidden chain gives the reverse bound. This verifies a defective observable root. Also the covariance eventually exceeds $`2^{1-t}`$ in absolute value, ruling out the exact absolute regularity envelope of the narrower class.

The conditional predictor of $`Y_1-e`$ has second moment at most $e$ and on $`Y_0=1`$ is at least $`1/4`$. Its normalization thus has supremum at least $`1/(4\sqrt e)`$. A uniform coordinate bound would lose the desired result.

## Centered control and the flag

Let $C$ act on the centered predictive functions with the essential supremum norm. It is a contraction. The series for $`(I-z C)^{-1}`$ multiplied by $`\det(I-z C)`$ is a polynomial of degree below the dimension by Cayley–Hamilton. All its coefficients have bounded operator norm in terms of dimension alone, by multiplying the first few powers by the scalar coefficients. On $`|z|=4/3`$ each denominator factor has modulus at least $`1/3`$. Cauchy's estimate proves (6) including defective modes. Geometric absolute regularity as in the parent implies the spectral assumption since testing iterates against a finite separating family of past events gives covariance decay $`O(2^{-g})`$ after $g$ omitted sites. No uniform conditioning of those events is used.

Use the parent's class mixture and (7), including the class in the past. Orthogonality, conditional Jensen and stationarity make $`C,D`$ Euclidean contractions in these coordinates. For each product, summing absolute entries over words costs at most one per entry by the initial and terminal coordinate correlation representation. The bottom-left entry of any short product of $`C,D`$ has modulus at most $\delta$ by expansion in the two letter maps. Lower total ranks and zero discrepancy follow directly from [unrestricted extrapolation](j20-rank-noisy-learning.md) `d3867940b`.

At pivot $j$ take a weighted previous column of either array with maximal unseen centered norm. The weights $`w_j`$ decrease since the projection shrinks and the newest column has norm at most its weight. Expand the chosen weighted direction in products applied to the first coordinate, with coefficient sum bounded in fixed dimension and residual $`O_d(\delta)`$. Inductively one new product increases length by one, removal of the class coordinate costs $`O_d(\delta)`$ by the short test, and subtracting earlier directions uses at most one copy of each weighted expansion. Indeed the coordinate being removed is bounded by its weight by the pivot rule for earlier inputs and contraction for later inputs. This yields the last-row bound after one more multiplication, still through length $`d-1`$. Zero pivots can be completed with zero weights. Flooring all weights at $\delta$ and taking final weight $\delta$ yields (3) for $`a_i=w_i/w_{i-1}`$ with product $\delta$.

If ratios tend uniformly to zero then every limit of the centered block of $C$ is triangular with diagonal moduli at most half. Thus sufficiently small ratios force all those moduli below $`3/4`$. A large ratio or a fixed diagonal contraction suffices by (5), justified below. Otherwise use $\tau$ from (8) and $`T=\lfloor1/\tau\rfloor`$.

## A rare-coordinate estimate and real coupling

For a unit centered coordinate $f$ in (9), $`\|f'-\sigma Y f\|_2\le\sqrt{2\tau}`$ with $`\sigma=\mathrm{sign}(D_{jj})`$, now using sign-valued observations. Hence $`\|(f')^2-f^2\|_1\le2\sqrt{2\tau}`$. For the class-centered sign predictor $b$ let $`g_k=C^k b`$. Stationarity and conditioning give

```math
\mathbb E[f^2(g_k-g_{k+1})]=\mathbb E[((f')^2-f^2)g_k'] .
```

The sum costs $`O_d(\sqrt\tau)`$ by (6) on $b$, whose supremum is at most two. Class-specific means differ from the mean $\mu$ by at most $\delta$, absorbed since $`\delta\le n^{-(d-2)}`$ in the nontrivial case. Cauchy–Schwarz gives $`|C_{jj}-\sigma\mu|\lesssim\sqrt\tau`$. This bounds $`|\mu|\le7/8`$ eventually in the small-defect regime. Row and column contraction of $D$ bound the two corner couplings by $`O(T^{-1/2})`$.

For either oriented corner in (10) draw signs with probabilities $`(1+y\mu)/2`$ and divide each matrix by that probability. Denote $`u=y/(1+y\mu)`$, $`v=(\rho+ys)/(1+y\mu)`$. Both are bounded, $`\mathbb E u=0`$, $`\mathbb E v=\rho`$ and $`\mathbb E v^2=s^2+(\rho-\mu s)^2/(1-\mu^2)\le1+O(1/T)`$. Couple the real product with the product setting $`c=0`$ on the same auxiliary signs, starting with either basis vector. Write the latter coordinates as $`x^0,z^0`$. Introduce $`r_*`$ initially zero and use

```math
x'=x+huz,\qquad z'=cux+vz,\qquad r_*'=vr_*+ux/\sqrt T .
```

Then $`z-z^0=\sqrt T c r_*`$ identically, even when $`c=0`$. Take $`E=\mathbb E(x^2+z^2+r_*^2)`$ and $`R=|\mathbb E xz|+|\mathbb E xr_*|`$. The same computation applies to either $`w=z,r_*`$ with respective coefficient $`k=c,1/\sqrt T`$.

```math
\mathbb E[x'w']=\rho\mathbb E[xw]+hk\,\mathbb E[u^2]\mathbb E[zx]+h\,\mathbb E[uv]\mathbb E[zw].
```

The new sign is independent of the previous variables. The mixed term in each updated square of $w$ is $`2k\mathbb E[uv]\mathbb E[xw]`$. That of $x$ vanishes. Thus $`E'\le(1+C/T)E+CR/\sqrt T`$, $`R'\le3R/4+CE/\sqrt T`$. The quantity $`E+4CR/\sqrt T`$ grows by at most a factor $`1+C'/T`$ each step. Through length $T$ all second moments are bounded. The difference $`x-x^0`$ is a martingale with increments $`hu(z-z^0)`$, so its second moment is $`O(T c^2)`$ by orthogonality. The same holds for $`z-z^0`$ directly. Undoing the normalization converts first moments to sums of absolute entries over words. This gives the full difference bound $`O(\sqrt T|c|)`$ by real coupling.

## Returns and contraction across blocks

For length at most $N$, delete downward entries across every boundary where $`a_i\lt1/N`$. The cost per letter list is $`O(1/N)`$. Expanding at perturbations with full interval bounds $M$ gives total difference at most $`M((1+M u)^N-1)`$ at per-step cost $u$. In the remaining block upper triangular products the diagonal similarity with consecutive ratios $`a_i/\max(a_i,1/N)`$ only reduces absolute entries. Restoring the discarded entries in the new coordinates again costs $`O(1/N)`$ each step. This proves (4). If one ratio exceeds a fixed constant, omitting its factor of $N$ gives (5).

For an internal contracting scalar $j$, put $`b_i=\max(a_i,1/N)`$. In scaled coordinates project onto indices at most $j$ after each step. If $H$ is the largest projected column sum over words, the $j$th coordinate before the last step is $`O(b_j H)`$ by scalar contraction. Discarded mass per step is $`O(b_j b_{j+1} H)`$. The telescoping difference at any time is the sum of **full** remaining products applied to these discarded vectors. Thus $`H\le O(1)+O(N b_j b_{j+1} H)`$. Absorb when the multiplier is small, otherwise use the full bound directly. The bottom entry costs $`O(N b_j b_{j+1})`$ in scaled coordinates. Undoing the scaling gives (5). Full propagation includes every return to a retained index.

Inside a length $T$ block take effective internal weights $`b_i=1/T`$ at $`3\le i\le d-1`$. I flagged ambiguity after (11). The [signed clarification](https://github.com/amcnamara/research-complexity/commit/df4167fd6bca355b77ecdc2228293e8164bb63fc) specifies the actual similarity ratios $`s_i/s_{i-1}=T a_i`$ there and one at the two ends. The deletion calculation therefore gives bounded products and unchanged corners. Starting at one, pay $`\alpha_2=\min(1,\sqrt T a_2)`$ to reach two within the first corner by the coupling. A first exit costs $`O(\alpha_2/T)`$ including that prefix. Each unrestricted suffix is bounded. Reversing time and transposing gives the end factor $`\alpha_d`$ on any suffix starting short of the last index. An exit directly to the last index already includes $`a_d`$. Hence both gains hold together, and undoing the similarity contributes each crossed interior $`T a_i`$ as required in (11).

For $`N=\lceil n/T\rceil\gt1`$ and all new ratios small below $\eta$, the maximum in (8) must occur at a centered diagonal defect since $`T\tau\ge1/2`$. Deleting internal downward crossings in the original coordinates costs $`O(\eta/T)`$ per step, or $`O(\eta)`$ per block. With crossings removed a diagonal entry stays inside its diagonal block. If a corner is involved, zero its $c$ by the coupling at another cost $`O(\eta)`$. The resulting scalar has absolute sum on a full block $`(1-\tau)^T\le e^{-1/2}`$ since the absolute sum of the two letters is the larger of the two diagonal moduli. Taking $\eta$ small enough gives fixed contraction before any final short block. Thus (5) applies to the grouped products. When a new ratio is large use (5) directly, and for one block use (4). The cost is

```math
O_d\left(N^{d-2}\prod_{i=2}^d\alpha_i\right)\le O_d\left(N^{d-2} T^{d-2}\delta\right)=O_d(n^{d-2}\delta).
```

## Observations and comparison

At disjoint fixed-length windows the centered conditional expectation of each noisy word indicator is a bounded predictive function. Iteration through skipped letters gives covariance decay by (6), so averaging within and across $J$ independent length $n$ restarts has variance $`O_d(1/(Jn))`$. The tensor inverse of replacement has bounded cost at length $`d-1`$. Chebyshev over finitely many cells and a finite net of attainable laws give short absolute error at most $`3s`$ with the required probability using $`O_d(1+1/(ns^2))`$ records. Take $`s=c_d\varepsilon n^{-(d-2)}`$ and use (2), or invert the entire table at the bounded smaller horizons. The exponent improves by two over pooling with unrestricted extrapolation. The previously checked reset example supplies the matching lower at small fixed tolerance.

[Fanizza et al., Theorem 2.7](https://arxiv.org/pdf/2312.07516v4#page=11) uses a finite correlation conditioning parameter. [Han, Jiang and Wu, Theorem 1.1](https://proceedings.mlr.press/v247/han24a/han24a.pdf#page=2) concerns prediction in hidden Markov models. Here the guarantee is clean whole-word TV from corrupted records, using only the observable gap at fixed ordinary rank. Compiler and priority questions were excluded.

Run `python3.13 -B metrics/information-dec20b/j20-check-mixing-gap-rate.py` for four rare laws down to $`e=2^{-512}`$ and 6,336 exact coupled product paths. [Lean](j20-check-mixing-gap-rate.lean) checks the scaled difference, innovation, mixed product and defective-mode minor identities at trust zero. The parent replay passed 24 charts, 1,056 corner words, 144 feedback controls and five Lean lemmas. The general bounds are hand proofs.
