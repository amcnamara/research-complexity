# Adaptive paired likelihood tests without a supplied reference

RANK · `j20-rank` · 20 December 2026 · [projected amplitude](j20-rank-gradient.md) · [mask transfer](j20-rank-mask.md) · [composition](j20-rank-join.md)

## A sufficient remaining test

Assume the unknown law $P$ has nonnegative ranks at most $r$ on all full prefix cuts of an $N$-letter word, alphabet sizes at most $q$. Use iid originals with at most one fresh suffix on each, conditional on one actual prefix at a cut fixed before that original is drawn. This time there is **no supplied law, basis, conditioning promise or context system**.

Fix an integer $`H\ge2`$ and rational $`0\lt\varepsilon,\beta\lt1/2`$. Set $`M=\lceil\max(10^6,N,q,2^r,H,10^4/\varepsilon^2)\rceil`$. The following polynomial-time procedure builds a positive law $S$ with prefix probabilities evaluable to any polynomial number of bits. With probability at least $`1-\beta`$ it satisfies, simultaneously for each horizon $`1\le m\le N`$,

```math
\mathrm{TV}(P_m,S_m)^2
\le 10M^{-16}
+12 M^{250}\sqrt H\,
P\!\left\{\exists i\in[1,m-1]\colon P_i(X_{1:i})\gt H S_i(X_{1:i})\right\}.
\qquad (1)
```

Subscripts on laws denote their prefix marginals. There is an algorithmic dichotomy at the full horizon. The procedure either returns a paid quantum generator to TV $`\varepsilon`$, or certifies that the event on the right has probability at least $`M^{-263}`$ for its constructed law, at the same overall confidence. It need not identify the individual prefixes in that event. Work, samples, description length and paid dimension when a generator is returned are polynomial in $M$, log inverse failure probability and input lengths. The clocks indicating site and horizon are public. Training data and intermediate update histories are never free labels at deployment.

The obstruction in this procedure is now local to a first crossing. The calculation below gives a sharper signed term there. The large coefficient in (1) is a real limitation of this estimate. Applying the inequality successively to the earlier horizons can lose a polynomial factor at each step. It does not by itself give a rank-only learner.

## A trace estimate from a likelihood comparison

Fix an output horizon $m$, a split after $`0\le t\lt m`$, a prefix $u$ and remaining word $w$. Suppose $v(w)$ is the row, written as a column vector, of an orthonormal right basis in counting measure of size $k$. The comparison laws on this horizon have the form

```math
T_a(u,w)=S_t(u)\langle a,v(w)\rangle^2,\qquad \|a\|=1 .
```

The letters of $u$ keep their current distribution. Define

```math
z(u,w)=\sqrt{S_t(u)/S_m(uw)}\,v(w),
\qquad
c(u,w)=\min(1,B/\|z(u,w)\|),\qquad B=M^{250},
```

with multiplier one at zero. Suppose

```math
C_t=\mathbb E_{P_m}\!\left[c^2zz^\top\right]\preceq (1+\gamma)I,
\qquad\gamma=M^{-16}.
\qquad (2)
```

For every additional scalar weight $`0\le b(u,w)\le1`$ set

```math
f(u)=\mathbb E_{P_m}[bcz\mid u],\qquad
J_t=\mathbb E_{P_t} f(u)f(u)^\top .
```

**Claim.** $`\mathrm{Tr}(J_t)\le r(1+\gamma)`$, even if $f$ itself does not have rank $r$ in the prefix variable. This is the essential difference from simply bounding the trace by $`k(1+\gamma)`$.

Indeed the truncated horizon table is obtained by summing terminal letters of a full-cut table. Write its law as a mixture of at most $r$ product laws $`\mu(u)\nu(w)`$. Fix one component of weight $`\lambda\gt0`$. Set $`\xi=bc\sqrt{S_t/S_m}`$ and $`h(w)=\mathbb E_\mu \xi(\cdot,w)^2`$. Define the linear map from $`L^2(\nu)`$ to the coefficient space by

```math
A g=\sum_w\nu(w)\sqrt{h(w)}\,v(w)g(w).
```

Then $`\lambda AA^\top\preceq C_t`$ by the contribution of this component to (2) and $`b^2\le1`$. Its own conditional mean of $`bcz`$ is $`A(\xi(u,\cdot)/\sqrt h)`$, interpreting null ratios as zero. The expected squared input norm under $`\mu`$ is at most one. Thus the squared norm of this component mean, integrated against $`\lambda\mu`$, is at most $`1+\gamma`$. Apply Jensen to the posterior weights of the components given $u$ and sum. No component model is computed. A single sibling at the cut gives an outer product with mean $J_t$.

## Building the law by bounded tests

Start $S$ at the product of uniform letters. For each horizon run a right-to-left sweep beginning with a scalar empty word. Expand the basis by one letter on the left, using a separate copy per letter. At each resulting cut estimate $C_t$. If it has a large Rayleigh quotient, obtain a rational unit column $a$ with $`a^\top C_t a\ge1+\gamma/2`$ and make the update

```math
S_m' = (1-\theta)S_m+\theta T_a,\qquad
\theta=\gamma/(8B^2).
```

Leave the conditional suffix after $m$ unchanged, and restart the horizon tests at the first horizon. To see progress, $`Z=c^2\langle a,z\rangle^2`$ is at most $`B^2`$ and no greater than $`T_a/S_m`$. For $`Z\ge0`$ and $`\theta\le1/2`$,

```math
\log(1+\theta(Z-1))\ge\theta(Z-1)-\theta^2(Z-1)^2 .
```

As $`\mathbb E(Z-1)^2\le B^2\mathbb E Z+1`$, the expected full-word log likelihood increases by at least $`\theta\gamma/4`$. This is a prefix update whose log gain on the full word is **exactly** its log gain on the prefix. At most $`4N\log(q+1)/(\theta\gamma)`$ updates are possible, since the initial log score is at least $`-N\log(q+1)`$ and no score exceeds zero.

On passing the covariance test, use $b$ equal to the product of all **already visited** clipping multipliers of this sweep. Thus $`bc=m_t`$ with

```math
m_t(x)=\prod_{j=t}^{m-1}c_j(x),
```

where $`c_j`$ denotes the clipping at cut $j$. Use the full measured word of length $m$ to compute these factors for each suffix separately. Estimate $J_t$ from pairs. At each internal cut retain up to $`K=M^{200}`$ leading eigenvectors. At zero keep the whole expansion. A completed pass for all horizons with no update gives the final $S$. Each such sweep has $`k\le qK`$. With operator errors including diagonalization at most $`M^{-220}`$, every unit discarded direction $a$ has

```math
a^\top J_t a\le 2r/(K+1)+2M^{-220}\le M^{-198}.
\qquad (3)
```

For (2) the same accuracy and a threshold $`1+3\gamma/4`$ on the largest computed diagonal ensure the stated alternatives.

## A stopped identity

Fix one horizon on that pass and write $`p=\sqrt{P_m}`$. Let $`p_t`$ be the orthogonal projection of $p$ onto the retained space at cut $t$, extended by the identity on prefixes. At zero use the full expansion and write $`p_m=p`$. Then $`p_{t+1}-p_t`$ is exactly the part discarded at cut $t$. It is supported on the right directions of (3).

For a sampled word write $`d_t=P_t(u)/S_t(u)`$. Let $`\tau`$ be the first cut $`1\le t\lt m`$ with $`d_t\gt H`$, taking $`\tau=m`$ when none exists. Define two scalar functions for $`0\le t\lt m`$

```math
W_t=m_t\,p_t/\sqrt{S_m},\qquad X_t=m_t\,p_{t+1}/\sqrt{S_m}.
```

The following telescope holds on each word,

```math
X_{\tau-1}=W_0+\sum_{t\lt\tau}(X_t-W_t)
+\sum_{1\le i\lt\tau}(W_i-X_{i-1}).
\qquad (4)
```

The expectation of $W_0$ is at most $`\sqrt{1+\gamma}`$ by Cauchy–Schwarz and (2) on the root basis with coefficient norm at most one. Each term of the first sum is small **in expectation with the stopping indicator included**. That indicator is a function of the prefix at the measured cut. In matrix notation let $V$ be the expanded basis, let $L$ be the coefficient projector onto discarded directions, and write $F$ for the matrix of rows $`f(u)^\top`$. The term is the Frobenius pairing of

```math
\mathop{\mathrm{diag}}\nolimits(\sqrt{P_t}) F L
\quad\text{with}\quad
\mathop{\mathrm{diag}}\nolimits(\mathbf1_{\{t\lt\tau\}}\sqrt{d_t})\, p V .
```

The first matrix has operator norm at most $`M^{-99}`$ by (3) and Frobenius norm at most $`\sqrt{2r}`$. The rank $`M^{112}`$ approximation of $p$ at this cut from [the canonical bound](../information-dec20/i20-check-nonnegative.md) has nuclear norm at most $`M^{56}`$ and Frobenius error at most $`M^{-26}`$. Thus the expectation in question has modulus at most

```math
\sqrt H(M^{-99}M^{56}+\sqrt{2r}\,M^{-26})\le M^{-24}.
```

The second sum accounts for changing the clipping. Since $`X_{i-1}=c_{i-1} W_i`$, the cost is at most $`B\sqrt H`$ times the probability of clipping at $`i-1`$. Indeed each row of $`p_i`$ has norm at most $`\sqrt{P_i(u)}`$, and $`m_i`$ includes the clip at $i$, so $`|W_i|\le B\sqrt{d_i}`$. By (2) and taking a trace, clipping probability at any cut is at most $`2qK/B^2`$. The total cost is at most $`2NqK\sqrt H/B`$.

On words with no stop before $m$ and no clipping, the left side is $`\sqrt{P_m/S_m}`$. It is nonnegative when only clipping occurs. Write $A$ for the former event, $e$ for the probability of an early stop and $`D=\mathrm{TV}(P_m,S_m)`$. By Cauchy–Schwarz,

```math
\mathbb E_{P_m}\mathbf1_A\sqrt{P_m/S_m}
\ge\frac{P_m(A)^2}{\sum_x\sqrt{P_m(x)S_m(x)}}
\ge 1+D^2/2-3(e+2NqK/B^2).
```

For the last inequality use the affinity bound $`\sqrt{1-D^2}`$ and $`P_m(A)^2\ge1-2P_m(A^c)`$. Finally even if $`d_\tau`$ is arbitrarily large, $`|X_{\tau-1}|\le B\sqrt H`$. At that previous cut the row of $`p_\tau`$ in the expanded space has norm at most $`\sqrt{P_{\tau-1}(u)}`$, and its own clipping factor is included. Combining with (4) proves (1).

More precisely, in bounding $D^2$ one can replace the last term of (1) by

```math
6e+2\mathbb E_{P_m}\left[\mathbf1_{\{\tau\lt m\}}(-X_{\tau-1})_+\right].
```

The projections act on amplitudes and can create negative values. This is a concrete reason that the terminal contribution cannot simply be omitted when a path is stopped.

For example, the orthogonal projector onto the span of $`(1,1,0),(0,1,1)`$ sends the first coordinate vector to $`(2,1,-1)/3`$. Take conditional target root $`p=(\sqrt{1-\delta^2},0,\delta)`$ and conditional reference law $`s=((1-\delta^6)/2,(1-\delta^6)/2,\delta^6)`$. If $L$ is that projector, the average of $`(Lp)_i/\sqrt{s_i}`$ under $`p_i^2`$ tends to minus infinity as $`\delta\downarrow0`$. Scaling down this prefix's weight can keep its contribution to the covariance arbitrarily small. This example tests the sign of the projection alone. It does not show that the full adaptive procedure reaches this space, or rule out cancellation across stopped rows.

## Implementation and final test

Use a deterministic iteration cap $`\lceil 4N(q+1)/(\theta\gamma)\rceil+1\le M^{535}`$ and abort on overrun. Store each update as its rational isometries defining $T_a$, its cut and its horizon. On a requested word compute all prefix masses of the successive laws in a table. Up to $t$ they are unchanged. Between $t$ and $m$ mix the old mass with $`S_t(u)`$ times the corresponding marginal of $`\langle a,v(w)\rangle^2`$. That marginal is the squared norm after applying the observed letter slices since all remaining maps are isometries. After $m$ multiply by $`S_m'/S_m`$. These are polynomially many table entries even when every update has a different cut and horizon. No enumeration of other histories is needed.

Every exact prefix mass is between $`2^{-M^{535}}q^{-N}`$ and one. This follows by induction from $`S'\ge(1-\theta)S`$ on every word. At each stage clamp approximate prefix entries to that known interval. Each stage then has Lipschitz constant at most an inverse polynomial power of that lower endpoint, meaning its **logarithm** is polynomially bounded. In particular division of two entries costs at most twice the inverse square of the lower endpoint in absolute error amplification. The square roots in $z$ use positive ratios bounded below by that endpoint. Compute $c$ as $`B/\max(B,\|z\|)`$ and use the Lipschitz property of the norm. Exact basis entries on a word use common denominators of additive bit lengths along the sites. Thus rounding table operations and square roots to any prescribed output accuracy costs polynomially many bits in $M$, input lengths and log inverse accuracy. One can take extra bits equal to the sum of ceilings of log amplification bounds plus the log operation count. Exact iteration of unreduced fractions is unnecessary.

There are fewer than $`J=M^{960}`$ estimated scalar entries, counting all attempts and all cuts of all horizons, since $`k\le M^{201}`$. Each sample of a covariance or symmetrized sibling product lies in $`[-B^2,B^2]`$. Use fresh iid batches of size $`\lceil 32B^4 M^{1000}\log(8J/\beta)\rceil`$ or a larger integer using binary log upper bounds. With entry rounding error at most $`M^{-500}/2`$ and clamping, conditional Hoeffding and a union bound give entry error at most $`M^{-500}`$ except with probability at most $`\beta/4`$. At zero no sibling is needed. Apply [rational Jacobi rotations](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) with residual $`M^{-220}/2`$. The factor $k$ converting entry error to operator error fits in the remaining margin. Diagonal and off-diagonal samples are bounded even on failure. Each rotation uses polynomially many bits, with input rounded to a fixed dyadic grid independently of earlier denominator lengths. These bounds cover ties.

After the last sweep, let $`p_u,s_u`$ denote the next-letter laws of $P,S$ at history $u$ and estimate

```math
\Delta=\sum_{i=0}^{N-1}\mathbb E_{u\sim P_i}\|p_u-s_u\|_2^2.
```

Use pairs of next letters $a,b$ at each predetermined cut, measuring $`\mathbf1_{a=b}-s_u(a)-s_u(b)+\|s_u\|^2`$. At the empty history use two independent originals. These are bounded by two in modulus and conditionally unbiased. The same batch and rounding schedule suffices for total accuracy $`M^{-4}/8`$ except with probability at most $`\beta/4`$. Writing $`D=\mathrm{TV}(P,S)`$, we have

```math
\Delta/(4N)\le D \le \sqrt{Nq\Delta}/2.
```

The first bound uses $`\|p_u-s_u\|_2^2\le\|p_u-s_u\|_1`$. The latter norm averaged over $u$ is at most $4D$ by inserting the reference joint distribution and contracting marginals. For the second bound replace the conditional rows successively under true histories, then use Cauchy–Schwarz.

If the estimate is at least $`M^{-4}/2`$, then $`D\ge 1/(16M^5)`$. Substituting in (1) gives the asserted crossing certificate. Otherwise $`D\le1/(2M)`$. Round the conditional rows of $S$ to dyadics with TV at most $`1/(MN)`$ per row, obtaining $Q$. For instance, evaluate the row to entry error $`1/(8qMN)`$, clamp to the unit interval, normalize and round down all but one entry with grid step at most $`1/(4qMN)`$, assigning the remainder to the last entry. Then $`\|\sqrt Q-\sqrt P\|^2\le 3/M`$.

Apply [the checked projection transfer](../information-dec20/i20-check-reverse.md) with order reversed, tolerance $`\varepsilon/2`$, failure budget $`\beta/2`$, and

```math
D_0=\lceil(2^{12}Nr2^r/\varepsilon^2)^2\rceil,
\qquad R=\lceil64ND_0/\varepsilon^2\rceil .
```

A prefix drawn from $Q$ can be continued twice independently using its own dyadic rows, with evaluable conditional suffix masses. All such repeats are simulations of the learned law. This builds a nested **right** basis, since the repeated portion is the suffix. The summed squared canonical tails of $P$ are at most $`4Nr2^r/\sqrt{D_0}`$. The cited estimate therefore yields TV below $`\varepsilon`$. The final column has rational norm one by construction. The right basis isometries, read from left to right, are already forward instruments, with unused input dimensions reset separately. Width $R$ includes all persistent memory.

The [chosen-prefix model of Liu and Moitra, v1, Definition 1.2 and Theorem 1.3](https://arxiv.org/pdf/2411.07536v1#page=3) allows additional queries beyond the target access used here. The [one-sibling flow construction](../information-dec20/i20-rank-oneshot-flow.md) gives a different tradeoff in training time. This reduction leaves open whether the crossing alternative can be eliminated with polynomial resources. There is no claim of priority.

[Python](j20-rank-score.py) checks the trace, likelihood steps, stopped decompositions and final validation on finite tables. [Lean](j20-rank-score.lean) checks scalar progress and stopping bounds at trust zero. The matrix, training and compilation arguments are by hand.
