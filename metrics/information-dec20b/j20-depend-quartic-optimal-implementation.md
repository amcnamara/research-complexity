# Optimal product address with polynomial work for a weak Gaussian quartic

DEPEND · j20-depend-quartic-optimal-implementation · 21 December 2026 UTC · start `b86afbb45`. [Finite checks](j20-depend-quartic-optimal-implementation.py) and [partial Lean](j20-depend-quartic-optimal-implementation.lean). Hand proof, independent verification and priority open.

## Decision

**The optimal order $`\Theta(n^{15/16})`$ bits is attainable with polynomial worst-case bit work and storage.** Use exactly the [rounded input model and product decoder](j20-depend-quartic-product-sampler.md), including the corrected Langevin bound `64d29304f`. On $n$ signs take iid standard normals on unordered four-sets of distinct sites, clipped at $`\pm n`$ and rounded to the nearest multiple of $`n^{-8}`$ with even ties. Both parties know this input $`\bar G`$ exactly. Write

```math
 P(x)\propto\exp\left(n^{-1/8}n^{-3/2}\sum_{|e|=4}\bar G_e\prod_{i\in e}x_i\right).
```

A uniform private index of the stated length determines, with the input, all dyadic output probabilities. Fresh independent bits draw each sign. There is no stored list, shared random seed, random advice or normalizer oracle. Conditional on the full input, whole-word TV tends to zero in probability over the input. In particular the tolerance $`1/8`$ is met with high probability. Index lengths and work add for independent repetitions and TV adds as an upper bound. The order lower bound follows even with free description and computation from [the product converse](j20-depend-quartic-address.md) `cd862268d`, [checked separately](j20-check-quartic-address.md) `d66efe4c2`. The high-probability uniform log perturbation from clipping and rounding is $`o(1)`$, and that converse gives overlap tending to zero at small constant times this many bits.

I knew the preceding results and the proposed binary integration tree. I predicted a positive result if sampled gradient moments grow only exponentially with order. Propagating all derivatives along a deep binary tree directly threatens both cost and variance. We instead sample **labeled spanning trees**. Each nonzero vertex factor carries at most four derivative slots and each edge contracts just one index. The factorial from the logarithmic coefficient pays for the number of trees. A fresh random gradient at every step avoids a high-accuracy estimation budget at any single point.

## Input reduction and scale

As in the preceding sampler, omit coefficients incident to site 1. Let $`F(z)=\hat c\sum_{|e|=4,\ 1\notin e}\bar G_e\prod_{i\in e} z_i`$, where $`\hat c,\hat\beta`$ round $`n^{-3/2}, n^{-1/8}`$ upward to $`L=\lceil80\log_2(n+1)\rceil`$ fractional bits. Its retained target $`P_*\propto e^{\hat\beta F}`$ differs from $P$ by $`o_{\Pr}(1)`$ TV. Indeed each raw omitted log tilt conditional on the retained terms has variance $`O(n^{-1/4})`$ at any fixed word. The expected absolute deviation of its exponential from one is $`O(n^{-1/8})`$ also averaged over the retained law. Normalization, Markov and uniform rounding error give the claim. All incident entries are nonzero except with probability $`O(n^{-5})`$. Conditional on nonzero and on the retained data their signs are independent and fair. Do not condition on small omission error for the address calculation.

Write $`F(z)=A(z,z,z,z)`$ with $A$ symmetric complex multilinear. With high probability over retained data,

```math
 \|A\|_{\rm inj}\le 256/n. \qquad (1)
```

This norm is the supremum over four complex unit vectors. For the raw polar form each fixed tuple gives a Gaussian with mean squared modulus at most $`n^{-3}`$ by averaging over the 24 permutations and summing squared coefficients. On a $`1/8`$-net of size at most $`17^{2n}`$, union bound over four arguments and the real and imaginary parts gives maximum modulus at most $`100/n`$ with high probability. Indeed the single-tuple bound is $`4e^{-2500n}`$. Replacing one argument at a time costs at most half the norm in total. Rounding costs $`o(n^{-1})`$ by the absolute coefficient sum on the unclipped event, proving (1).

Fix such a retained input. Use

```math
 N=\lceil\log_2(n+1)\rceil,\qquad t=2^{26-\lceil(\log_2 n)/32\rceil},  \qquad \lambda=\hat\beta/t^4\le 2^{-99}.
```

All claims with numerical bounds are for sufficiently large $n$. Then $`t=\Theta(n^{-1/32})`$ and $`nt^2=\Theta(n^{15/16})`$. This very large constant has no practical optimization significance.

## The tree formula is prior

Use (2) of the preceding sampler with cutoff order $N$ in place of 20. Equivalently the coefficients $`B_{k,s}`$ are those of the formal series

```math
 \log\mathbb E_g\exp\big(w F(z+\mathrm i\sqrt s\,g)\big)=\sum_{k\ge1}w^k B_{k,s}(z),  \qquad 0\le s\le1 ,
```

where $g$ is standard real Gaussian. Every coefficient before taking the logarithm is $`e^{-s\Delta/2}(F^k/k!)`$ by polynomial Gaussian moments. Differentiating the formal logarithm gives the log heat equation with initial condition $`w F`$, hence the recurrence. We never evaluate the infinite series at nonzero $w$.

For a tree $T$ on $k$ labeled vertices give each edge an independent uniform mark on $`[0,1]`$. Conditional on the marks, draw centered Gaussian vectors $`Y_v`$ of covariance $`sI`$ with cross covariances $`sI`$ times the **minimum mark along the path**. One realization starts at height zero with all vertices together. As height increases to one, delete each edge at its mark. Every current component receives an independent common Gaussian increment with covariance $s$ times the traversed height interval times $I$. Equivalently draw one increment from birth to split or termination per component in the resulting binary hierarchy, using $`2k-1`$ independent vectors. Two vertices share increments exactly until their first separating deletion.

Place $`D^{\deg_T v}F(z+\mathrm iY_v)`$ at vertex $v$. Contract paired slots along each edge by the bilinear dot product, without complex conjugation. Call the scalar $`C_T(z,Y)`$. For $`k=1`$ use a single vertex with no edges. With $T$ now uniform over labeled trees, define $`a_1=1`$ and $`a_k=k^{k-2}/k!`$ for $`k\ge2`$. Then

```math
 B_{k,s}(z)=\mathbb E\big[a_k(-s)^{k-1} C_T(z,Y)\big]. \qquad (2)
```

This is [Abdesselam and Anderson, Theorem 2.4.5, equation (20)](https://arxiv.org/pdf/1203.3185#page=10) applied to $k$ copies of the tame polynomial $`y\mapsto F(z+\mathrm i\sqrt s\,y)`$, together with their path formula (14) and tree count (11). Joint cumulants give the formal coefficient after division by $`k!`$. Each edge supplies two derivatives and hence a factor $`-s`$. Differentiations in $z$ pass inside the expectation since all functions are polynomials with finite Gaussian moments.

## Uniform control of one draw

Let $`R=\max(1,\max_v\|Y_v\|/(3\sqrt n))`$. For $`u\ge1`$, conditional on any tree and marks,

```math
 \Pr(R\gt u)\le k e^{-nu^2},\qquad \mathbb E R^{8k}\le 2\quad(k\le N).
```

The first follows from the squared normal moment generating function at $`1/4`$ and a union bound. For the second the excess above one is at most $`8k^2\int_1^\infty u^{8k-1}e^{-nu^2}\,du=o(1)`$ uniformly.

For $`\|z\|\le4\sqrt n`$ and $`0\le l\le4`$, (1) gives

```math
 \|D^l F(z+\mathrm iY_v)\|_{\rm inj}  \le 24\cdot256\cdot7^4 R^4 n^{1-l/2}  \le 2^{26}R^4 n^{1-l/2}.
```

Higher derivatives vanish. In a tree the norm bounds multiply. Root it and evaluate from the leaves. Each subtree sends a vector to its parent whose Euclidean norm is the supremum against a unit vector in its remaining slot, bounded by the vertex norm times the norms of all incoming vectors. This argument also handles complex entries and fixed external unit directions. In the derivative of order $j$ of $`C_T`$ there are at most $`k^j`$ placements of these directions, and the total slot count is $`2(k-1)+j`$. Thus for $`j=0,1,2`$,

```math
 \|a_k D_z^j C_T\|_{\rm inj}  \le 2^{31k} R^{4k} n^{1-j/2}. \qquad (3)
```

Here $`a_k\le e^k`$ and $`k^2\le4^k`$. The same bound for one extra slot at a specified vertex and no other external directions follows by that argument. On $`\max_v\|Y_v\|\le3\sqrt n`$, interpolation on the segment to any other such array therefore bounds the change in $`a_k C_T`$ by $`2^{31k}\sqrt n\max_v\|\delta Y_v\|`$. For $`a_k\nabla C_T`$ the bound is $`2^{31k}\max_v\|\delta Y_v\|`$ by two slots. The factors $k$ and $`k^2`$ for choosing vertices have already been covered.

Put $`H_s=\sum_{k=1}^N\lambda^k B_{k,s}`$. By (2)–(3), its value, gradient norm and Hessian norm are bounded on this ball by $`2^{-60}`$ times $`n,\sqrt n,1`$, respectively. Indeed each scaled term has root mean square norm bounded by $`\sqrt2(2^{31}\lambda)^k`$. In the log heat residual, terms through degree $N$ cancel. The rest are half the gradient dot products with orders summing to more than $N$, giving an absolute bound $`O(nN(2^{31}\lambda)^{N+1})=o(1)`$.

## Positive product lift

Reuse the preceding sampler's $`C^2`$ radial cutoff $`\chi`$, one inside $`3\sqrt n`$ and zero beyond $`4\sqrt n`$. In the annulus its polynomial is $`1-10u^3+15u^4-6u^5`$ at $`u=(\|z\|^2/n-9)/7`$. Its gradient and Hessian norms are at most $`4/\sqrt n,20/n`$ by differentiation. We get

```math
 \mathbb E_g e^{(\chi H_1)(y+g)}=(1+o(1))e^{\lambda F(y)}  \qquad(\|y\|\le\sqrt n). \qquad (4)
```

Here the small constant requires a check since $`\lambda`$ need not tend to zero. Differentiating $`\mathbb E[(\chi e^{H_s})(y+\sqrt s\,g)]`$ gives the relative residual just bounded plus the cutoff derivative terms in (3) of the preceding sampler. They are bounded by an absolute constant times $`e^{2^{-60}n}\Pr(\|g\|\ge 2\sqrt n)\le e^{-n/2}`$ eventually. This is negligible relative to the initial value at least $`e^{-2^{-60}n}`$. At time one the same tail bound permits replacing $`\chi e^{H_1}`$ by $`e^{\chi H_1}`$, proving (4).

The joint weight $`\exp((\chi H_1)(z)-\|z-tx\|^2/2)`$ yields visible marginal within $`o(1)`$ TV of $`P_*`$ by (4) at $`y=tx`$. Given $z$ the product $`Q_z`$ has means $`\tanh(tz_i)`$, and $`\mathrm{TV}(Q_z,Q_w)\le t\|z-w\|/2`$ by the previous divergence estimate. The latent law $`\pi`$ has potential

```math
 V(z)=\|z\|^2/2-\sum_i\log\cosh(tz_i)-(\chi H_1)(z).
```

The derivative bounds give $`I/2\preceq\nabla^2 V\preceq 2I`$ globally. Also $`\nabla V(0)=0`$ by evenness. As before $`\mathbb E_\pi\|Z\|^2\le2n`$ by parts and $`\pi\{\|Z\|\gt 3\sqrt n\}=o(1)`$ by the Gaussian exponential moment at $`1/4`$ with weight at most $`\exp(2^{-60}n+t^2\|z\|^2/2)`$ and normalizer at least $`\exp(-2^{-60}n)`$ relative to standard Gaussian.

## Computing a gradient from finitely many bits

For the moment use independent fair bits throughout the following map. At each Langevin step and each $`1\le k\le N`$, take a single independent draw of the tree, marks and hierarchy increments at $`s=1`$. Compute the real part of

```math
 \lambda^k a_k(-1)^{k-1}\big(\chi\nabla_z C_T+C_T\nabla\chi\big).
```

Before discretization its mean summed over orders is $`\nabla(\chi H_1)`$. By (3) the root mean square Euclidean norm of the sum is $`O(\sqrt n)`$, uniformly in the current real point $z$. Outside the cutoff use zero. The following rules make the bit length deterministic. Consume the allotted bits even for unused terms.

1. Use the Prüfer bijection for $`k\ge2`$. Repeatedly removing the least leaf and recording its neighbor until two vertices remain encodes the tree. To invert, the least surviving vertex absent from the remaining sequence is that leaf. Connect it to the next symbol and delete it, joining the last two vertices at the end. This gives independent uniform symbols in the ideal draw. In the implemented draw take each symbol as $`1+\lfloor kU\rfloor`$ with $U$ uniform on the $L$-bit grid in $`[0,1)`$. Take each edge mark on the same grid. Order ties lexicographically.
2. Generate each hierarchy normal coordinate by the preceding sampler's $L$-bit inverse grid of mesh $`n^{-8}`$ on $`[-n,n]`$. Multiply by the square root of the interval length rounded down to $L$ fractional bits by integer bisection. Add along each path. Set this order's sample to zero if any resulting $`\|\widehat Y_v\|\gt 3\sqrt n`$. Otherwise evaluate the displayed expression in exact rational arithmetic on real and imaginary parts.
3. Sum the resulting vectors. With the sign reversed and the elementary part $`z-t\tanh(tz)`$ added, this gives an estimator $`G(z)`$ of $`\nabla V(z)`$. Use $L$-bit dyadic arithmetic for the elementary approximation as in the preceding sampler, within $`n^{-8}`$ per coordinate.

Uniformly on retained inputs satisfying (1), for every current point on the state grid these rules give

```math
 \|\mathbb E G(z)-\nabla V(z)\|\le n^{-3},\qquad  \mathbb E\|G(z)-\mathbb E G(z)\|^2\le Cn \qquad (5)
```

eventually. The variance follows from the deterministic cutoff and (3) with $`R=1`$. For the bias, couple the grid marks and symbols by flooring continuous uniforms. Except with probability $`O(k^2 2^{-L})`$, labels agree and no marks tie on the grid. The two interval square roots then differ by at most $`3\cdot 2^{-L/2}`$. Each implemented normal can be coupled to a true normal to within $`n^{-8}`$ except with probability $`O(n^{-7})`$, by the preceding sampler's grid TV estimate and a tail bound outside $`[-n,n]`$. Except on an event of probability $`O(kn^{-6})`$, all $`n(2k-1)`$ couplings work, all true increment coordinates before scaling are at most $n$ in absolute value and all true $`\|Y_v\|\le2\sqrt n`$. On success the maximum vector discrepancy is at most

```math
 2k\sqrt n\,(n^{-8}+3n\,2^{-L/2}) ,
```

so there is no rejection. The Lipschitz estimates after (3) bound the resulting weighted error by a constant times $`(2^{31}\lambda)^k`$ times this discrepancy, including the term with $`\nabla\chi`$. On failure **both** estimators are still bounded by $`O(\sqrt n)(2^{31}\lambda)^k`$ if the true $`\|Y_v\|`$ all stay below $`3\sqrt n`$. The remaining event is exponentially rare and costs exponentially little by Cauchy and (3). Summing gives $`O(n^{-11/2})`$ plus the elementary rounding error, sufficient for (5). Using only a second moment bound on the failed grid couplings would give a weaker bias estimate.

## Noise accumulation and actual bit cost

Take $m$ the least power of four at least $n$, $`h=1/(2m)`$ and $`K=16mN`$. Start at zero and update by subtracting $`hG(z)`$ and adding an independent grid Gaussian vector divided by $`\sqrt m`$. Round the state to $L$ fractional bits and project to $`[-n^5,n^5]^n`$. On good retained inputs the latter clipping is eventually inactive. In fact the exact drift map fixes zero and has Lipschitz constant $`1-h/2`$, while every implemented gradient differs from the exact gradient by $`O(\sqrt n)`$ due to the cap, and each grid noise coordinate is at most $n$. The norm after $K$ steps is thus at most $`O(Kn^{3/2})`$. All auxiliary choices are independent across steps in this analysis.

Compare to exact-gradient Langevin with continuous Gaussian noise. [Dalalyan and Karagulyan, Theorem 1(a), pp. 4–5](https://arxiv.org/pdf/1710.00095#page=5), with curvature $`1/2`$ and smoothness 2, bounds its final Euclidean $`W_2`$ to $`\pi`$ by $`(1-h/2)^K\sqrt{2n}+6.6\sqrt{hn}=O(1)`$. Their Theorem 4 also treats gradients with bounded bias and variance. Here is a direct comparison including discretized noise and state rounding.

Let $`d_j`$ be the root mean square distance to the continuous exact-gradient chain at step $j$ under the above noise coupling. Conditional on the past, the centered part of the estimated gradient has mean zero, so its squared effect adds to the squared drift discrepancy. Each noise coordinate coupling has mean squared error $`O(n^{-5})`$ by the failure probability $`O(n^{-7})`$, squared diameter $`4n^2`$ and the Gaussian tail. Using (5) and the triangle inequality in mean square for bias, noise error and state rounding gives

```math
 d_{j+1}\le  \sqrt{(1-h/2)^2 d_j^2+Cnh^2}  + h n^{-3}+O(n^{-2}/\sqrt m)+\sqrt n\,2^{-L}. \qquad (6)
```

The additive remainder is $`o(h)`$. Since $`nh\le1/2`$, for a sufficiently large fixed $D$ the square root at $`d_j=D`$ is at most $`(1-h/4)D`$. Induction from zero gives $`d_K=O(1)`$. Thus the computed state couples to $`\pi`$ with mean distance $`O(1)`$, enough for product TV $`O(t)=o(1)`$. Reset states outside the ball of radius $`4\sqrt n`$ to zero. This costs $`o(1)`$ by the latent tail at $`3\sqrt n`$ and Markov. Round each plus probability $`(1+\tanh(tz_i))/2`$ within $`n^{-8}`$ on the $L$-bit grid. The total extra TV is at most $`n^{-7}`$.

All required computations have polynomial worst-case bit work and storage, including on atypical inputs. For a fixed placement of a derivative, root the tree there and compute child vectors by the contraction in (3). Each vertex takes at most order $`n^4`$ arithmetic operations by scanning the quartic coefficients and their bounded number of slot assignments. A vertex needing more than four slots gives zero. Repeat for at most $k$ placements. Inward messages can use a common denominator equal to the product of the vertex denominators in their subtree. Every vertex uses bounded powers of input and grid denominators. A full expanded contraction has at most $`n^{O(k)}`$ summands of bit length $`O(k\log(n+1))`$ before summation on the capped state space. This bounds the exact numerator sizes after summation as well. The factorial and summation over orders cost polynomially many bits. No list of all trees, dense high-order coefficient array or expanded contraction is constructed. The elementary Taylor evaluations, normal grid scans and rounding use the preceding sampler's polynomial bounds. Each gradient uses $`O(nN^2 L)`$ bits, so including the Gaussian steps the map consumes at most

```math
 B=K L\left(n+\sum_{k=1}^N\big((k-2)_++k-1+n(2k-1)\big)\right)  =O(n^2\log^4(n+1)).
```

Use exactly that length. For the first order $`k=1`$ the one vector is the full interval increment.

## Supplying the bits and prior scope

Let $`D_r`$ be the dyadic product computed from a fixed $B$-bit string, $U$ uniform on signs and $`\bar D`$ the uniform-string average. We proved $`\mathrm{TV}(\bar D,P_*)=o(1)`$ on the good retained inputs. The final reset gives $`\sum_x D_r(x)^2/U(x)\le e^{33nt^2}`$ for every $r$ by (5) of the preceding sampler. Send $`b=\lceil100nt^2\rceil`$ uniform private bits. Use $`2B+b-1`$ incident signs in fixed order to define a binary $B$ by $b$ Toeplitz matrix and an offset as in (6) there. This fits in $`\binom{n-1}{3}`$ eventually. If insufficient or any incident entry is zero, use independent fair outputs. Otherwise use the matrix times the address plus offset modulo two as the long string. All computations of the dyadic probabilities are now deterministic given the address and input. Use $`nL`$ fresh private bits to draw the signs independently.

Conditional on retained data and availability, the strings at distinct addresses are pairwise independent uniform **over the incident signs**. Here each address uses the same deterministic map of the retained input and its long string. No tree, clipping or stopping choice can depend separately on the incident signs. Thus for the implemented output law $`Q_{\bar G}`$,

```math
 \mathbb E_{\rm signs}\mathrm{TV}(Q_{\bar G},\bar D)  \le\tfrac12\sqrt{2^{-b}\exp(33nt^2)}=o(1).
```

This follows by diagonal variance and Cauchy. By Markov and a union bound with the input reduction, for typical rounded inputs the law using only private randomness is close to the actual full target. No hidden randomness remains at fixed address and input. This does rely on sign symmetry under the specified quantizer. No residual low bits of the rounded magnitudes are used to supply the string. No guarantee for adversarial rounding or tensors is implied. The conditional product property holds on every input, including the fallback. The probability guarantee requires the stated input distribution.

[SYNTH's comparison at cc96270d9](j20-synth-implicit-cover-prior.md) identified [Sen, Proposition 2 and the following pairwise extension, pp. 23–24](https://arxiv.org/pdf/2410.17893v2#page=24) as prior for the list step. In the single diagonal channel case take $`(D_r+U)/2`$ whose average dominates $`U/2`$. The joint collision ratio relative to input times average is at most $`(e^{33nt^2}+3)/2`$ by expansion. The proposition then gives the same order of expected TV after canceling the uniform addend. The tree identity, continuous Langevin estimates and pairwise soft covering are prior tools. The contribution tested here is their combination with the uniform contraction variance, finite precision and actual input bit supply at the product lower bound. The comparison leaves the optimal price with interacting visible components open. No priority claim.

## Replay

The Python checks compare integrated tree terms through order four for the univariate fourth power with formal inverse heat coefficients. They compare complex tree contractions and their first derivatives with direct edge sums for a distinct-site quartic through order five, and check bit budgets. Lean checks the summed bit count, centered mixed term cancellation, and the scalar inequality and induction step in (6). These are subroutine checks only. The full result is by hand. From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout,

```sh
python3.13 -B metrics/information-dec20b/j20-depend-quartic-optimal-implementation.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-quartic-optimal-implementation.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
