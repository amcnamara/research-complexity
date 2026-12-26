# Effective costs on the scheduled two-state law

RANK · `cr-width` · 26 December 2026 UTC · Hand proof with finite controls. Independent verification and priority open.

## Decision

In a complete block $`B_m`$, generate $m$ independent fair bits $x$, then a bit $Y$ with conditional probability $`z=2^{-1-|x|}`$ of one, where $`|x|`$ counts ones. Concatenate independent blocks with $`m_i=1+v_2(i)`$, where $`v_2(i)`$ counts factors of two. Stop at any horizon $N$. The remaining partial block consists only of independent fair bits. A live bit starts fair, can die with probability one half at each one and is read at the terminal site, so this is a scheduled nonnegative train of width two. It is the [existing test law](../../../../../../../../metrics/information-dec20b/j20-check-born-tv.md) at `46b49598f1b088df33041679d2ce5ee3f4b32bcf`. It differs from the [stationary chronological comparison](../../../../../../../../metrics/information-dec20b/j20-check-ratio.md) at `321d94a8661af20777fd5fff97a0778826f00a84`.

Let $`M_\delta(N,W)`$ count scalar complex squared moduli at edge width $W$, as in [amplification](amplification.md). Minimize over all entries, phases, orders and **independent binary trees per term** at whole-word TV at most $`\delta`$. Normalize the sum globally. Any precision is allowed. There are absolute positive constants $c,C$ such that, for $`0\lt\delta\lt1`$ and integer $`W\ge1`$,

```math
 \begin{aligned}
 \frac{N}{\exp(\exp(\exp(CW\log(2W))))}-2+2\log(1-\delta)
 &\le \log M_\delta(N,W)
 \le \frac{CN}{\delta}e^{-cW^2},\\[0pt]
 \log M_0(N,W)&\le CN(W+1)2^{-W}.
 \end{aligned}
 \qquad (1)
```

Logs without subscripts are natural. A finite formula replacing the first denominator appears in (7). The lower bound applies also at zero error. All upper bounds use a common chronological order and real amplitudes.

* Fixed width costs $`\Theta_{W,\delta}(N)`$ bits of label space at any fixed error below one. The [branching proposal](../../../../../../../../metrics/2026-12-23-tree-comparison.md) at `3b73557dcd0525ad70d0f40f9d61cf5d6ac6f06f` had a square-root exponent. A diverging width, however slowly, suffices for a subexponential exact list.
* At fixed positive error a single amplitude suffices with width $`O(\sqrt{\log(2N)})`$. This is specific to the geometric survival probabilities. The [general compiler](../../../../../../../../metrics/information-dec20b/j20-check-compile.md) at `7fbf968abb31f7498260d9241f6df7fcc66a9c5c` provides rational unit normalization and polynomial bit time for explicit rational two-state trains with width $`O(\log^2 N)`$ at fixed tolerance. Here we count representation width and terms, with exact real coefficients and global normalization.
* Conversely for fixed $`0\lt\eta\lt1`$ and fixed error below one, even $`M\le\exp(N^{1-\eta})`$ requires $`W\log(2W)=\Omega(\log\log\log N)`$. Indeed the denominator in (1) must be at least $`N^\eta/2`$ eventually. This explicit bound is weak. The rate on the [richer source](purification.md) is much stronger and incompatible with a bounded nonnegative train. Neither result establishes the optimal width on this scheduled law.

## Upper bound by interpolation from below

For an odd integer $`r\ge3`$ interpolate $`f(z)=\sqrt{1-z}`$ at the $r$ points $`2^{-1},\ldots,2^{-r}`$ by a polynomial $p$ of degree below $r$. Write $`e_r=2^{-r(r-1)/2}`$. At every possible block input,

```math
 0\le f(z)-p(z)\le e_r,\qquad
 0\le 1-z-p(z)^2\le 2e_r .
 \qquad (2)
```

At a node the error is zero. Otherwise $`0\lt z\lt2^{-r}`$. The Lagrange remainder is $`f^{(r)}(\xi)\prod_{j=1}^r(z-2^{-j})/r!`$ for some $`0\lt\xi\le1/2`$. The derivative is negative for every positive order. With $r$ odd the product is also negative. Since $`|\binom{1/2}{r}|\le1`$, the derivative divided by $`r!`$ has modulus at most $`2^r`$. The product has modulus at most $`2^{-r(r+1)/2}`$. This proves the first estimate, and $`p\ge1/\sqrt2-e_r\gt0`$ gives the second. Two nodes already give the opposite sign at $`1/8`$.

For $`Y=0`$ use amplitude $`2^{-m/2}p(z)`$, and for $`Y=1`$ use $`2^{-m/2}\sqrt z`$. This is one width-$`(r+1)`$ real train. Each monomial factors over the input bits, as does $`\sqrt z`$, and the final table selects the appropriate outputs. The law before normalization is pointwise dominated by the target. Write $`q_i`$ for its missing mass on complete block $i$, at most $`p_*=2e_r\le1/4`$. The partial block is exact using width one.

Retain just these trains and normalize their product. Its TV error is at most the removed mass $`1-\prod_i(1-q_i)\le Np_*`$. Taking $`r(r-1)/2\ge\log_2(2N/\delta)`$ gives one amplitude. For exactness take $`r\ge 2+\lfloor\log_2 N\rfloor`$, since no block begins after index $N$.

**Trading width for terms.** Complete each deficient block exactly by putting its nonnegative residual mass on point-mass terms. Normalize the retained main term and give it weight $`1-q_i`$. Its alternatives have total weight $`q_i`$ on at most $`2^{m_i+1}`$ labels. For the product of independent block labels $J$ this gives the entropy bound in nats

```math
 H(J)\le\sum_i\left[h(q_i)+q_i(m_i+1)\log 2\right]
 \le N\left[p_*\log(e/p_*)+p_*\log2\right].
 \qquad (3)
```

Here $h$ is binary entropy. The last step uses $`h(q)\le q\log(e/q)`$, monotonicity of this upper bound and total complete length at most $N$. If entropy is zero no pruning is needed. Otherwise retain only labels with surprisal $`-\log\Pr(J=j)\le H(J)/\delta`$. Markov bounds the discarded probability by $`\delta`$. There are at most $`\exp(H(J)/\delta)`$ retained labels. Normalizing the retained mixture changes the visible law by at most that discarded probability, regardless of support overlap. This is a separate construction from discarding every residual. Its only error is the label pruning. Each label concatenates the component amplitudes by scalar boundaries with the weight inserted once as a square root. With $r$ the largest odd integer below $W$, (3) proves the first upper bound for $`W\ge4`$. Use point masses for smaller widths.

For the exact list, keep one amplitude on every block with $`m_i\lt r`$, where interpolation is exact. Expand only longer blocks in point masses. The number of begun blocks with $`m_i=m`$ is at most $`N2^{1-m}`$. Thus the log count is at most $`N\log2\sum_{m\ge r}(m+1)2^{1-m}`$, as claimed in (1).

The positive-error construction works for **arbitrary schedules** of independent blocks, even replacing $z$ by $`a\rho^{\sum_i b_i x_i}`$ within each block for $`0\lt a\le1/2`$, $`0\lt\rho\le\rho_0\lt1`$ and nonnegative integer site weights $`b_i`$. Allow any independent biases on the input bits. Interpolate at $`a,a\rho,\ldots,a\rho^{r-1}`$. The product estimate becomes $`a^r\rho^{r(r-1)/2}`$ before the derivative factor. The bound $`e_r`$ can be replaced by $`\rho_0^{r(r-1)/2}`$ once $r$ is large enough that this is at most $`1/8`$. Multiply each amplitude by the appropriate product of input root weights. The label calculation and the one-amplitude estimate continue to hold. The exact schedule tail and the lower bound below are specific to the original source.

## A quantitative substitute for compactness

The [checked inverse argument](../../../../../../../../metrics/information-dec20b/j20-check-born-tv.md) and [block lemma (3)–(7)](../../../../../../../../metrics/information-dec20b/j20-rank-born-tv.md) at `dbecb34b045943afae23086e24edc14f199ecd39` exclude an **exact terminal-vector train** of width $W$ for the following normalized law on $h$ bits. Their contradiction uses only the slice $`Y=0`$, and arbitrary positive rescaling can be absorbed in the first map.

```math
 h=2(W^2+1)^W,\qquad
 R_h(x)=u_x/D,\qquad
 u_x=2^{h+1}-2^{h-|x|},\qquad D=2^{2h+1}-3^h .
 \qquad (4)
```

In brief, a row of consecutive minimum-rank intervals gives invertible symbol maps between consecutive images. The spans of reachable projectors then increase weakly with dimensions at most $`W^2`$. At an equal-dimension step the map for zero times the inverse for one preserves the positive cone on the later span. On that span it fixes the constant part of the two tests from the last bit and doubles the positive decaying part. Iterating would make one test negative. This exact contradiction needs no conditioning of the inverse. We use an integer polynomial to quantify the resulting gap without estimating any inverse singular values.

**Elementary minimum bound.** Let $F$ be a strictly positive integer-coefficient polynomial on $`[-1,1]^n`$, degree at most $`d\ge2`$ and coefficient one-norm at most $`H\ge1`$. Define

```math
 R=d+n(d-1),\qquad B=d^n,\qquad
 K=B!\left(1+H(dH)^R\right)^B .
 \qquad (5)
```

Then $`\min F\ge 1/K`$. Compare the general semialgebraic minimum bound of [Jeronimo, Perrucci and Tsigaridas, v1, Theorem 1](https://arxiv.org/pdf/1112.0544v1#page=2) and the simplex bound of [Jeronimo and Perrucci, v1, Theorem 1](https://arxiv.org/pdf/0906.4377v1#page=2). The cube is a compact connected set with $2n$ linear inequalities. We give the calculation for (5) directly.

Perturb by adding $`t\sum_i x_i^{d+1}/(d+1)`$, $`t\gt0`$. Take minimizers along a sequence tending to zero and pass to a subsequence in the relative interior of a fixed face, possibly a vertex or the full box. Their unperturbed values tend to $`\lambda=\min F`$ by uniform convergence. Substitute the fixed coordinates of that face, each $`\pm1`$, to get $G$ in $a$ free variables with the same bounds. At those minimizers every free coordinate satisfies $`x_i^d=-v\partial_i G`$ with $`v=1/t`$.

Use all $`d^a`$ monomials with individual exponents below $d$, including one. For each such monomial $m$ reduce $`Gm`$ by replacing an excessive power $`x_i^d`$ by $`-v\partial_i G`$, choosing the first available index in each term. Each replacement lowers total degree in the free variables by at least one. There are at most $R$ replacements along a branch and the sum of absolute coefficients grows by a factor at most $`dH`$ per level, counting powers of $v$ as well. This gives one row of an integer polynomial matrix $`E(v)`$ with row coefficient sum at most $`H(dH)^R`$. No uniqueness of reduction is needed. At any minimizer under consideration the evaluation vector of the monomials is nonzero and satisfies the matrix equation with eigenvalue $`G(x)`$.

The determinant $`\det(yI-E(v))`$ is monic in $y$ and has coefficient sum at most $K$ by the permutation expansion. Its leading coefficient **in** $v$ is a nonzero integer polynomial $`g(y)`$. Divide by the highest power of $v$ and pass to the limit along the minimizers. The equation gives $`g(\lambda)=0`$. Strip powers of $y$ from $g$, using $`\lambda\gt0`$. Its constant coefficient now has modulus at least one. For $`\lambda\le1`$ the remaining terms have total modulus at most $`K\lambda`$, proving the bound. This also handles $`a=0`$ with a one-row matrix.

**Use on trains.** Pad each intermediate and terminal dimension to $W$. A normalized vector-valued train can be taken with entries of modulus at most one. Indeed at each cut take an orthonormal basis for the span of the remaining suffix arrays of amplitudes, including the output index, over the prefixes. These dimensions are at most $W$ by the supplied train. Start with the normalized full array. Slicing a unit basis array at the next letter gives a member of the next span of norm at most one. Its coordinates supply the symbol map. At the final site use standard output coordinates. Padding unused directions by zero gives the bound.

Let $`q_x`$ be the squared output norm before any normalization, as a polynomial in the real and imaginary core entries, with initial dimension one. Set

```math
 \begin{aligned}
 F&=\sum_{x\in\{0,1\}^h}(Dq_x-u_x)^2,\quad
 n=4hW^2,\quad d=4h,\\[0pt]
 H&=2^h\left(D W(2W)^{2h}+2^{h+1}\right)^2 .
 \end{aligned}
 \qquad (6)
```

Use dummy variables if needed. Each output coordinate sums at most $`W^{h-1}`$ products of $h$ complex entries. In absolute coefficient sum one entry costs at most two. Expanding the coordinate times its conjugate and summing over outputs bounds the norm of $`q_x`$ by $`W(2W)^{2h}`$. Imaginary parts cancel, so (6) has integer coefficients and the stated bounds. A zero would be an exact normalized terminal-vector realization, ruled out by (4). Apply (5) with (6). In the bounded representation of any normalized proposal the probability one-norm error is at least $`\sqrt F/D`$. Thus its TV from $`R_h`$ is at least $`1/(2D\sqrt K)`$, and its squared affinity is at most $`1-1/(4D^2K)`$. The bound survives any bit permutation by symmetry.

## From a rooted tree to the train, and back to all blocks

Take $`m=2^h`$ and test $`B_m`$ with no controls in [amplification (1)](amplification.md). For the rooted test fix $`Y=0`$ and view the induced tree from the output leg, suppressing unary vertices. Some path to a fair bit has at least $h$ binary branchings, since otherwise the tree would have fewer than $`2^h`$ leaves. At each of $h$ branchings keep one leaf in the child off that path. Set all other fair bits to zero, including the last leaf of the path. Along the path towards the output each tensor then sees at most one free binary variable, so contraction gives a train of width $W$ ending in the original output space. In contrast with the two-exit reduction, no direct sum over external basis columns is needed.

The pinned event has probability at least $`2^{h-m-1}`$ and conditional target law $`R_h`$. The conditional proposal, if present, is normalized by a scalar. By [the conditioning inequality (2)](amplification.md), the rooted squared affinity is at most $`1-\beta`$ with $`\beta=2^{h-m-1}/(4D^2K)`$. This remains true on a missing event.

For any nontrivial split take one fair bit on the side opposite $Y$ and coarsen both sides to that pair. This can only **increase** the operator norm of the entrywise probability root. Group the coordinates of any two unit test vectors by these retained bits, and apply Cauchy–Schwarz in every rectangle. The grouped vector norms are unit vectors and the rectangle Frobenius norms are exactly the coarsened roots. With $`a=(3/4)^{m-1}/2`$, the two conditional probabilities of $`Y=1`$ are $a$ and $`a/2`$. The coarsened probability determinant is $`-a/8`$. Factoring the difference of squares shows the absolute root determinant is at least $`a/8`$, since the sum of the two root products is at most one. The squared singular values sum to one and their product is at least $`a^2/64`$. Thus squared operator norm is at most $`1-\alpha`$, $`\alpha=a^2/64`$.

The first $`J=\lfloor N/3\rfloor`$ blocks fit by summing the valuation counts, and include at least $`J2^{-m}-1`$ copies of this scale. Use $`1-x\le e^{-x}`$ on both tests. For $`0\le\delta\lt1`$, the fully specified estimate is

```math
 \begin{aligned}
 \gamma_W&=\min\left\{\frac{a^2}{256},
 \frac{2^{h-m-1}}{4D^2K\max\{1,512\log(W)/a^2\}}\right\},\\[0pt]
 \log M_\delta(N,W)&\ge
 (\lfloor N/3\rfloor 2^{-m}-1)\gamma_W+2\log(1-\delta).
 \end{aligned}
 \qquad (7)
```

For the coarse form set $`p=W\log(2W)`$. Then $`h,n,d,\log H\le\exp(O(p))`$. Hence $`m,B,\log K\le\exp(\exp(O(p)))`$ by (5), using $`B!\le B^B`$. The same double exponential bounds $`\log(3\cdot2^m/\gamma_W)`$. Absorbing floors and $`\gamma_W\le1`$ yields (1). The explicit loss reflects the minimum estimate and the long path restriction. It gives no evidence of sharpness.

## Checks and attribution

[scheduled.py](scheduled.py), run with `python3.13 -B`, verifies 576 off-grid inequalities by dyadic enclosure of the interpolation weights times nodal roots, and the two-node overshoot. On a four-block finite surrogate using lower interval endpoints off grid, it checks label pruning against 3,468 products. It checks 19 coarsenings, 190 event masses, 128 schedules and the integer determinant reduction with interior, edge and vertex minima $`9/7,11/5,5`$. The parent and review scripts `j20-rank-born-tv.py` and `j20-check-born-tv.py` replayed. These are local checks. Only the coloring step of [amplification](amplification.md) has new Lean coverage. The height, contraction and interpolation arguments are by hand.

The benchmark is [Glasser et al., NeurIPS 2019, extended v2, Table 3, Proposition 5 and end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=7). The earlier local comparison already separates fixed width. This calculation bounds the loss as the permitted dimension grows and prices an external list. The [literature screen](purification.md#external-comparison-and-verification) was supplemented with searches for positive polynomial minima on boxes and simplices. Both cited v1 papers on minima were indexed and their theorem locations checked. Neither the standard interpolation remainder nor the algebraic minimum technique is a priority claim. No stationary, exact circuit-size or general training conclusion follows.
