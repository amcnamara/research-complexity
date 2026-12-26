# Testing the actual compressed segments

RANK · `cr-one-scalar` · candidate hand proof · 26 December 2026 UTC

## A restriction on an entire family of readouts

Use the [ten-letter stationary law](windows.md#a-fixed-stationary-instrument) with $`d=4`$ or any fixed $`d\ge4`$. Take the assigned survival and any fixed $M$ with $`1\le M\lt d`$. Set $`\ell=\log\log N`$ and $`s_N=\ell\sqrt{\log\ell}`$. Consider [the previous segment construction](../cr-thinning/segments.md#a-segment-of-variable-gaps) at `99a02dc8820dca3b13242080d56408595ba9483e` applied to this instrument. There is just one primitive component. Take block size one. Long erased gaps reset **exactly**. Use the stated segment length $`B=\lceil B_0\ell\rceil`$ in occupied tokens, with $`B_0`$ any sufficiently large fixed constant, and a gap threshold $`G_0=O(\log N)`$ at least one. The cluster cutoff is at least $`(T+2)B`$ for all sufficiently large $N$ with the fixed $T$ below. All these choices are permitted by that construction.

Consider an isolated cluster of $`T+2`$ full segments. Allow a scalar readout to be an arbitrary multilinear function of the $`T+2`$ local vectors of entries of the compressed Kraus matrices. Allow changing those vectors to **any** functions of their own segment, with $q$ real coordinates each. The functions, multilinear coefficients and constant terms in affine maps may depend on the entire exterior and position of the cluster. Include a constant coordinate if needed. Apply this restriction only on the fully visible clusters specified below. Use an arbitrary global normalization.

**Result.** If $`M q^{T+2}\log(2q)=o(B)`$, the resulting list of $M$ squared scalar readouts has

```math
 \liminf_{N\to\infty}\mathrm{TV}(P,Q)\ge c_{M,d}
 \qquad (1)
```

with [the spherical constant](tails.md). In particular every fixed local coordinate count is covered. A single projection of the terminal vector fails at TV $`1/100`$ on this actual source for $`d=4`$.

Indeed for one cluster the previous vector collects entries of products of the chosen segment Kraus matrices, applied to a fixed initial factor. Within a fixed exterior, the Clifford matrix for the cluster is linear in that vector. Both the preceding and following register maps are fixed. Every linear projection of the terminal register is therefore multilinear in the segment entries. Their number per segment is bounded solely in terms of the memory dimension, including real and imaginary parts, regardless of the **local** Kraus gauge. Multiply by the square roots of mask probabilities, constant on the test. We will also allow a polylogarithmic number of lexicographic intervals with separately chosen readouts. A change of gauge involving other unpinned segments can create extra dependence and must meet the same rank test to be covered.

## The more general test

Choose the fixed $`T=10^5`$ and let $`B`$ be any growing integer at most $`s_N/(100(T+2))`$. Use the [gate slots](windows.md#programs-for-the-tangent-test) with

```math
 b=\left\lfloor\frac{B-3}{1+D(3D+1)}\right\rfloor,\quad
 h=2^{-b/10},\quad s=\sin h,\qquad D=d+1.
```

Reserve $`T+2`$ consecutive segments of $B$ visible sites, starting at a first occupied site after $`G_0`$ consecutive erasures, and ending before another $`G_0`$ erasures. Put Start before the first slot. Pad at the beginning of each slot with Clear until the segment length including any Start is $B$. A segment now depends on exactly one rotation, in order $`g_0,\ldots,g_T,G`$ with the final slot loading $`\Pi G^\top`$. Every test is a single actual word. Both end gaps apply $`\Delta`$ after removing their mask factors. With $`a(w)`$ as in [windows (1)](windows.md#programs-for-the-tangent-test), this word has map $`\rho a(w)^2\Delta`$, where

```math
 \rho=(1-r_N)^{2G_0}(r_N\gamma^2)^{(T+2)B}\ge N^{-1/50}
```

for sufficiently large $N$. This uses $`r_N\log N\to0`$. There are $`N^{o(1)}`$ possible programs even including the two fixed gaps. The empirical argument of [windows (2)–(5)](windows.md#simultaneous-empirical-control) still applies, with trial length $`O(\log N)`$ and $`3N^{-1/5}/\rho\le3N^{-9/50}`$. In (5) there the relative count errors are now at most $`N^{-1/6}`$ at the displacements since $`s=N^{-o(1)}`$. Use only disjoint trials in the second half, with a free position in between.

After fixing each exterior $z$, consider the function of the rotation labels and term index given by the actual globally normalized amplitudes. Across each initial segment $`g_0,\ldots,g_i`$ versus the remaining rotations **and term index**, suppose the ordinary real matrix rank is at most $r$, with

```math
 r\log(2r)=o(B).
 \qquad (2)
```

The bound must hold on every tested cut of the same functions. It suffices on a subset of trial-exterior pairs of $`\mu`$ mass $`1-o(1)`$, chosen independently of the inserted rotations. We claim (1) under (2) alone. The multilinear readouts above have ranks at most $`M q^{T+2}`$ by expansion. For the lexicographic extension discard first-half prefixes containing an interval boundary inside their completions. Each prefix has probability at most $`(1-r_N)^{\lfloor N/2\rfloor}`$ by the mask. Thus the removed mass is negligible even for different boundaries per term. A trial is later than the retained prefix, so its interval is fixed. These arguments allow arbitrary behavior away from the tested programs.

## Fitting a linear response before quantizing

Enlarge $r$ to at least $`\lfloor\sqrt B\rfloor`$, keeping (2). Use [the column construction](windows.md#rank-before-observations) separately on each pair $`j,z`$ with $`R_0=r`$ and $`K=(2r)^{20}`$. The initial integral now averages Haar inputs at fixed $`j,z`$. Its average under $`\mu`$ is at most two by (4) there. Drop pairs where the initial integral exceeds $K$. The same restriction and Markov argument gives failure probability $`o(1)`$ for the remaining rotations, and $`\int\|P_*\|_{\rm HS}^2 dG\le rK^{T+2}`$ at every retained pair. The trial and exterior are fixed **before** this choice of columns. All that is needed afterward is independence of the column construction from the probe $G$.

Put $`m=(2r)^{100(T+2)}`$. Use the [frame distribution](response.md#scales-and-test) with this new $h$. Define $`X_0,X_+`$ as there, with failed columns set to zero. By the uniform insertion bounds,

```math
 \mathbb E\|X_0\|^2=O(2^{-2b}/s^2+N^{-9/50}/s^2),\qquad
 \mathbb E\|X_+\|^2\le1+o(1),\qquad
 \mathbb E H(\|X_+\|^2)\ge1-\mathrm{TV}(P,Q)-o(1).
 \qquad (3)
```

Here $`H(x)=\min(1,x)`$ for nonnegative $x$. Discarding a set of small target measure can lose only a small amount of clip expectation, even for arbitrary likelihood tails.

Use the exact conditional covariance $`A(y)=\mathbb E B_y B_y^\top`$, taking its smooth version. The [harmonic estimate](response.md#smoothing-conditional-moments) for order two shows that the series past degree $m$ is bounded in derivatives through order three on every circle by

```math
 r^{1+2T}\sum_{j\gt m} (2j+1)j^3 a_j^{(1-T)/2}\le m^{-10000}.
```

The additional factor bounds the trigonometric derivatives of the degree-$`j`$ term. This gives a $`C^3`$ version along circles, with derivatives depending linearly and quadratically on tangent direction at orders one and two. These properties follow by uniform convergence of the derivatives of the partial sums. Use the continuous version, positive semidefinite by full support. It has norm at most $m$ and derivatives through order three bounded by $`m^6`$.

Use $`J=(A+m^{-120}I)^{-1}`$ and $`Z=m^{-120}I-m^{-240}J`$. Outside measure $`o(1)`$ in the frame $G$, uniformly over tangent directions, we have $`\|A'\|\le m^{40}`$ and $`\|Z''\|\le m^{-50}`$. To check the latter apply [the circle argument](response.md#local-regression) to the degree-$`m`$ truncation plus $`m^{-9000}I`$. Its relevant degrees are below $`m^4`$ before differentiation. Use the same first- and second-derivative thresholds there. Replacing this polynomial by $A$ changes $`Z''`$ by at most $`m^{-7000}`$ by the inverse difference identity, since each inverse costs $`m^{120}`$ and the differentiated formula uses at most three inverse factors. The retained margin in the thresholds absorbs this change.

Exclude also $`\|P_*\|_{\rm HS}\gt m^2`$ at negligible cost. Set $`D_u=P_* A'(0)J(x)`$, $`V_+=D_u B_{y(h)}`$, $`V=D_u B_x`$ on the included set, zero otherwise. The exclusions so far apart from column failures are independent of $u$ at a fixed frame. The failures themselves are encoded in the column. Now $`\|D_u\|_{\rm HS}\le m^{162}`$ and $V$ is a linear image of $u$ with independent matrix. Apply the [symmetric Taylor calculation](response.md#local-regression) with weight one, using **the exact covariance** in every term divided by $`s^2`$. Its remainder is bounded by $`O(h m^{400})=o(1)`$ after the rows are summed, and the coefficient of the center energy is at most four. It follows from (3) that

```math
 \mathbb E_{\rm included}\|X_+-V_+\|^2=o(1).
 \qquad (4)
```

A small polynomial truncation error in the covariance itself could have been much larger than $`s^2`$. Only the derivative selection used the polynomial approximation.

## Transporting a bounded test without a likelihood bound

Round each coordinate of the running column to mesh $`m^{-500}`$ after every rotation. Each true transition has operator norm at most $r$, so the total Euclidean error is at most $`(T+1)\sqrt r\, r^T m^{-500}\le m^{-498}`$. All reachable rounded columns lie in a ball of radius $`2m`$. Treat these possibilities as states of a deterministic machine, completing transitions outside its reachable set arbitrarily. There are at most

```math
 S=(6m^{501})^r,\qquad \log S=O_T(r\log(2r))=o(b)
```

states. This machine is used **only in the analysis**. It reads a rotation as one input, since the whole slot has already been substituted.

Let $`\pi(y)`$ be the probability vector of its final state conditional on endpoint $y$. The initial conditional probability vector has integrated Euclidean norm at most one in $`L^2`$. In the same rotation convolution as above, each step now uses a deterministic transition matrix with Hilbert–Schmidt norm at most $`\sqrt S`$. Thus on circles the first derivative of the final probability vector has norm at most

```math
 S^{T/2}\sum_{j\ge1}(2j+1)j a_j^{(1-T)/2}\le C_{d,T} S^{T/2}.
```

Consequently the conditional distributions at $`y(h)`$ and $x$ differ in one-norm by at most $`C_{d,T} h S^{(T+1)/2}=o(1)`$. This upper bounds the difference of expectations of any function of the rounded state taking values in $`[0,1]`$, even when chosen separately for each trial, exterior, frame and direction. Use the clip of the squared norm after $`D_u`$. Undoing the rounding at either endpoint costs at most $`2m^{162}m^{-498}`$, since $`v\mapsto H(\|v\|^2)`$ is 2-Lipschitz. Thus $`\mathbb E H(\|V_+\|^2)=\mathbb E H(\|V\|^2)+o(1)`$. The unrounded second moments differ by $`O(h m^{330})=o(1)`$ directly by covariance smoothness.

Combining (3)–(4), $`\mathbb E\|V\|^2\le1+o(1)`$ and $`1-\mathrm{TV}(P,Q)\le\mathbb E H(\|V\|^2)+o(1)`$. The independent uniform direction bound [tails (1)](tails.md) proves (1).

In particular at TV $`1/100`$ and $`M=1,d=4`$, if the maximum tested rank over exteriors and trials is $r$, then $`r\log(2r)=\Omega(B)`$ by a contrary subsequence. On the actual previous segment length this eliminates bounded coordinate interfaces. One may also take $`B=\lfloor s_N/(100(T+2))\rfloor`$ to give the stronger rank requirement for those longer test intervals. Even then a polylogarithmic bond is allowed to exceed this requirement. The transport of the rounded law is the step losing the exponential in $r$.

## A width-one control with the actual register

Take the four unit vectors $`e_1,e_2,(e_1+e_2)/\sqrt2,(e_1-e_2)/\sqrt2`$ in dimension two. Give letter $x$ the completely positive map $`X\mapsto\mathrm{tr}(X)xx^\top/4`$. The sum is $`\Delta`$ with stationary state $`I/2`$. The clean law is independent uniform, and the visibly thinned observations are independent too. One real product amplitude gives TV zero by taking the local square roots.

Apply the [segment and register recipe](../cr-thinning/segments.md#removing-the-cluster-flags) to this same instrument. Use the exact two Kraus matrices $`x e_j^\top/2`$ for a cluster consisting of one occupied site. This is a permitted factor of its Choi matrix. Indeed the incoming gap is zero in the first token, and the two normalized vectorized matrices are an orthonormal basis of the support. The resulting vector of coordinates of the products with the initial square root is linear in $x$. After fixing the other sites a scalar projection of the Clifford register is also linear in $x$, whatever other cluster factors are used. For masks rejected by the construction the vector is zero.

With probability tending to one there is an isolated singleton in the second half of the word. For example test disjoint groups of $`2G_0+1`$ there, requiring the middle site retained and all others erased. The mean count is of order $`Nr_N/G_0\to\infty`$ by $`r_N G_0=o(1)`$. Choose the first such singleton by the mask alone. Once again we may discard the negligible mass of first-half prefixes straddling lexicographic interval boundaries.

Pin the mask and all other letters. The chosen letter is uniform under the target. With the global normalization already absorbed, on this fiber the four likelihood ratios of the scalar projection are

```math
 a(1+\cos 2t),\quad a(1-\cos 2t),\quad
 a(1+\sin 2t),\quad a(1-\sin 2t)
```

for some $`a\ge0`$ and angle $t$, by writing its two real coefficients in polar form. Their mean is $a$. Summing the two absolute differences within each pair lower bounds the **half** mean absolute deviation from one by $`a(|\cos 2t|+|\sin 2t|)/4\ge a/4`$. Thus these fibers cost at least one quarter of their proposal mass. The exceptional fibers cost at least half their proposal mass minus half their vanishing target mass. The full TV is at least $`1/4-o(1)`$.

This control uses exactly the kind of register in the proposed construction. It also exhibits why the obstruction to that register's linear projection cannot be used as a lower bound on a fully redesigned scalar. On the product control one can change even the singleton factors to remove the effect of these directions on the **output law** by choosing the trivial one-state instrument for it.

## Checks

[Singleton.lean](Singleton.lean) verifies the algebraic four-letter charge and assembly with exceptional mass. Lean 4.19.0 with mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` and `--trust=0 -DwarningAsError=true` uses only `propext`, `Classical.choice` and `Quot.sound` or subsets. [singleton.py](singleton.py) with `python3.13 -B` and NumPy checks the actual toggle register on five independent singleton clusters, retaining only the reachable labels. It tests 128,000 fibers of globally normalized scalar readouts, the exact product redesign at four survival settings and the deterministic rounding estimate on 2,700 small products. The general angular test, limit arguments and representation implications are hand proofs.
