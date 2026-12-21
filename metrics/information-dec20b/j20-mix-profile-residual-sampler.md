# Implementing the intermediate Gaussian threshold from a rational matrix

MIX · `j20-mix-profile-residual-sampler` · 21 December 2026 UTC · start `6fe0ecb51`. [Reference code](j20-mix-profile-residual-sampler.py) using [the earlier two-stage sampler](j20-mix-profile-deployment.py). [Partial Lean](j20-mix-profile-residual-sampler.lean). Hand proof, independent verification and priority open.

## Result

Use the [split model `66fd442aa`, (6)](j20-mix-spectral-profile-limit.md#explicit-thresholds-and-the-cost-between-them) at $`c=3`$ and residual mass $`v=1/4`$. The reference is uniform on two independent length $n$ sign vectors $`x,y`$. The target density is proportional to $`\exp(-3(x^\top A y)^2/2)`$. We have a rational matrix $A$ of unit Frobenius norm and the number $`r=o(n)`$ of leading singular values. Their squared mass tends to $`3/4`$, they are within a factor two, and the rest have maximum $`O(n^{-1/2})`$. The standard diffuse case has $`r\to\infty`$. No singular vectors or real preprocessing are given.

**For every fixed rational slack $`0\lt e\le1/4`$**, an encoder uses the matrix and rank to emit $`O_e(r)`$ bits and a separate decoder uses those same public inputs, the address and fresh randomness. Both run in polynomial bit work. The output has whole-word TV at most

```math
 d(3/4)+e,\qquad d(3/4)= 2[\Phi(\sqrt{7/4}\,u)-\Phi(u)]\simeq 0.134535,\qquad u=\sqrt{\log(7/4)/(3/4)} \qquad (1)
```

for all sufficiently large $n$. Given an address the specified law is one visible quadratic Gibbs law with pins allowed. The decoder's TV from that component is at most $e$ in mean under the actual address law. There is no external table, shared randomness or advisory distribution of labels. All trial words are internal to the encoder. The threshold is inherited from `66fd442aa` in the diffuse regime. This is an implementation result. There is no new count converse.

## Deterministic frame recovery

Write $`A=C_*+B_*`$ for the exact leading and remaining singular parts and $`\Pi`$ for the leading left projection. The implementation never computes these real quantities. Put $`D=16r AA^\top`$ and

```math
 s=(n+6)\lceil\log_2(2n)\rceil,\qquad F=I-(I+D^s)^{-1}.
```

Eventually the top $r$ eigenvalues of $D$ are at least two, the rest at most $`1/2`$. This follows from the factor-two and residual assumptions. Thus $`\|F-\Pi\|_{\rm op}\le2^{-s}`$.

Select $r$ columns of $F$ successively by greatest Euclidean distance to the span selected so far, resolving ties by index. Before the last selection there remains a unit vector of the leading subspace orthogonal to the selected span. Testing the columns against it gives sum of squared projections at least $`1/4`$, so every selected distance is at least $`1/(2\sqrt n)`$. The column volume is at least $`(2\sqrt n)^{-r}`$. Since the selected matrix has operator norm at most one, its smallest singular value is at least that volume. If $Q$ projects onto its span, then

```math
 \|(I-\Pi)Q\|_{\rm op}\le 2^{-s}(2\sqrt n)^r,\qquad \|Q-\Pi\|_{\rm F}=\sqrt2\|(I-\Pi)Q\|_{\rm F}=O(n^{-5}).
```

The second equality uses equal ranks. This deliberately pays for worst-case pivot conditioning through the power, rather than requiring a polynomial condition number. Compare the determinant motivation in [Gu and Eisenstat, strong rank-revealing QR, section 3](https://math.berkeley.edu/~mgu/MA273/Strong_RRQR.pdf#page=5). The crude argument above suffices here.

Set $`C=QA`$ and $`B=A-C`$. The uniform pointwise errors in the two scores against the exact split are $`O(n^{-4})`$ by the operator bound. Moreover $`\|B\|_{\rm F}\le1`$ and $`\|B\|_{\rm op}=O(n^{-1/2})`$. Write

```math
 C=U^\top S V,\qquad H=x^\top C y,\qquad Z=x^\top B y .
```

Use [the rational frames of `8d3e698e6`](j20-mix-profile-deployment.md#a-rational-factorization-and-a-discrete-observation). The rows of $U$ are an orthogonal basis of the selected span scaled to lengths in $`(1/2,1]`$. For $`L=(UU^\top)^{-1}UA`$ apply the same factorization to $`L^\top=V^\top S^\top`$. Then $`U,V`$ have orthogonal rows in the same length range and $`\|S\|_{\rm F}\le4`$. The rank is $r$ since the selected span lies in the range of $A$. Powering a rational matrix with a common denominator to polynomial exponent uses polynomial bit lengths by bounding each numerator by the sum of products. Inversion and orthogonal projection use determinant ratios of polynomial length. Even the iterated residuals in greedy orthogonalization are original columns minus projections via Gram matrices of selected original columns. All comparisons and tie rules are rational. This gives deterministic recomputation at either end.

## Density to implement

Let $`b=12/7`$, $`\alpha=60/49`$. The intermediate density before normalization, relative to the uniform word, is built from

```math
 \psi(h,z)=\exp(-\alpha h^2-bhz) =\exp(3z^2/5-\alpha(h+7z/10)^2). \qquad (2)
```

Under the limiting independent normals the unweighted residual density contains $`\exp(-2z^2)`$. Multiplying by the target tilt or (2) respectively gives exponents

```math
 -\tfrac72(z+3h/7)^2-6h^2/7,\qquad -2(z+3h/7)^2-6h^2/7 .
```

After normalization the first marginal agrees, the conditional mean agrees, and the residual variance ratio is $`4/7`$. This gives exactly (1) without slack by the normal interval test of `66fd442aa`.

### Limit and tails

The joint CLT from that result applies directly if $`r\to\infty`$. The same upper calculation even covers bounded $r$ along a subsequence. In fact along every subsequence take a further one where $H$ converges weakly, using its bounded second moment. The limiting residual is normal of variance $`1/4`$ independent of the limiting head. To check this for a possibly nonnormal head, use the exact split and condition on $x$. At fixed two frequencies put $`p,q`$ equal to the corresponding multiples of $`C_*^\top x,B_*^\top x`$. Then $`p\cdot q=0`$, $`\|p\|`$ is tight, $`\|q\|^2`$ tends in probability to the second frequency squared times $`1/4`$ and $`\|q\|_\infty\to0`$ in probability. The last two assertions follow from the quadratic variance and fourth moment bounds for fair signs as in [`6fefb762c`](j20-mix-spectral-tail.md#low-rank-suffices).

For bounded norms split off the coordinates $`|p_i|\gt\delta`$ for fixed small $`\delta`$. Their number is bounded and adding $`q_i`$ changes the product of their cosines by $`o(1)`$ without any division. On the rest use $`\log\cos u=-u^2/2+O(u^4)`$. The summed remainder is $`O(\delta^2)+o(1)`$ and the remaining cross term tends to zero by orthogonality. Thus the full product for $`p+q`$ differs from that for $p$ times $`\exp(-\|q\|^2/2)`$ by a vanishing amount after $`\delta\downarrow0`$. Boundedness and tightness give the claim. The calculation above uses only the residual normal and independence, so works with any resulting head limit.

Use $`R=1+\lceil\log_2(1024/e)\rceil`$ and

```math
 \chi(h)=\min(1,(R-|h|)_+),\qquad g(h,z)=\chi(h)\psi(h,z).
```

For fixed $e$, the product expectation of $`e^{uZ}`$ for any fixed $u$ stays bounded by the determinant estimate [`bdf00afc4`, (2)](j20-mix-dense.md#uniform-estimates). Thus any continuous function bounded by a fixed multiple of $`\exp(O_R(|Z|))`$ is uniformly integrable. In particular put

```math
 J(z)=\max_{|h|\le R}\psi(h,z),\qquad L(z)=J(z)+\max_{|h|\le R}|\partial_h\psi(h,z)|.
```

Then $`L(z)`$ is a global Lipschitz bound for $g$ in its first argument. For the limiting residual $`G\sim N(0,1/4)`$, (2) gives $`J(G)\le e^{3G^2/5}`$ and $`L(G)\le 2e^{3G^2/5}`$ since $`\sqrt{2\alpha/\exp(1)}\lt1`$. Also $`\mathbb E e^{6G^2/5}=\sqrt{5/2}`$. We conclude for all sufficiently large $n$ that

```math
 \mathbb E J(Z)^2\le 2,\qquad \mathbb E L(Z)^2\le 12 . \qquad (3)
```

Here the fixed taper is important. No finite-dimensional exponential moment of $`Z^2`$ was assumed.

Let $`P_g`$ be the word law with normalized density $`g(H,Z)`$. Along each convergent subsequence the limiting mass before taper in the normal calculation is $`\mathbb E e^{-6H_\infty^2/7}\ge e^{-6/7}`$ by Jensen and the second moment bound. The taper loses at most $`\exp(-6(R-1)^2/7)\le e/1024`$ in this calculation. The full word TV to the target is half the uniform expectation of the absolute difference of normalized densities, so uniform integrability and the joint limit apply. Thus eventually

```math
 \mathbb E g(H,Z)\ge1/3,\qquad \mathrm{TV}(P_g,P)\le d(3/4)+e/32 . \qquad (4)
```

## A finite list for both registers

Use [the observation rule of `8d3e698e6`, (1)–(3)](j20-mix-profile-deployment.md#a-rational-factorization-and-a-discrete-observation) separately on $`Ux,Vy`$. Here take

```math
 \sigma=2^{-\lceil\log_2(65536/e)\rceil},\qquad \beta=\sigma^{-2},\qquad k=\left\lceil\frac{\log_2(16384r/e)}{20}\right\rceil, \qquad q=2^{4k},\quad m_0=\lceil r/k\rceil .
```

For one register use $`m_0`$ consecutive blocks of at most $k$ coordinates. Within each choose the deterministic vector $a$ of the cited rule so $`a\cdot h`$ is nonzero modulo $q$ for every nonzero integral vector of absolute sum at most $k$. Use an index $`l=(j,z)`$ with one shift $`j_i`$ in $`[0,q)`$ per block and an integer vector $z$ of length $r$. Write $`d_j`$ for the concatenated fractional parts of $`j_i a/q`$. The observation and weight are

```math
 w_l=\sigma(z+d_j),\qquad K_l(u)=q^{-m_0}(2\pi)^{-r/2}\exp(-\beta\|w_l-u\|^2/2).
```

The single-register mass differs from one by at most $`(1+2^{-20k})^{m_0}-1\le e/8192`$, by the frequency exclusion just recalled. The unnormalized second moment matrix of $`(w_l-u)/\sigma`$ under these weights is at most $4I$ as in the parent. Use the product weights $`K=K_{l_x}(Ux)K_{l_y}(Vy)`$ and sum over both labels in what follows. Thus $`|\sum K-1|\le\rho=e/2048`$ uniformly.

Put $`\widehat H=w_{l_x}^\top S w_{l_y}`$. Expand the difference from $H$ in the two observation errors and their product. The second moment bound and the mass bound two on the other label, with $`\mathbb E Uxx^\top U^\top\preceq I`$ and likewise for $V$, give

```math
 \mathbb E\sum K(\widehat H-H)^2 \le 3\sigma^2(8+8+16\sigma^2)\|S\|_{\rm F}^2\le1600\sigma^2 .
```

Here and below the outer expectation is over the fair word. By (3) and Cauchy the absolute error in replacing $`g(H,Z)`$ by $`\sum K g(\widehat H,Z)`$ is at most $`40\sigma\sqrt{24}+\rho\sqrt2`$ in mean. Restrict now to

```math
 \mathcal I=\{\|z_x\|_1+\|z_y\|_1\le D_0\},\qquad D_0=\left\lceil 2^{24}r/(\sigma e^2)\right\rceil .
```

By the parent's bound $`8r/\sigma`$ per register and the other mass bound two, the weighted expected length is at most $`32r/\sigma`$. The mass discarded is at most $`\sqrt{4\cdot32r/(\sigma D_0)}\lt e/256`$ by Cauchy with $J$ in (3). Thus the joint measure

```math
 2^{-2n}\mathbf1_{\mathcal I} K g(\widehat H,Z) \qquad (5)
```

has unnormalized word marginal within $`e/64`$ in absolute sum of the measure with density $`g(H,Z)`$. Its mass $`p_*`$ is at least $`1/4`$ by (4). After normalization the word TV from $`P_g`$ is at most $`3e/64`$ by the triangle inequality.

Pin the spins in each register whose corresponding columns of $`U,V`$ respectively have squared norm above $`1/(4\beta^2)`$. The sum of squared column norms gives at most $`8\beta^2r`$ pins in all. The ideal address distribution $`\pi`$ is the marginal of normalized (5) on both labels and the pinned values. Their fixed order is public. A flag, the shifts, a sign and terminated unary magnitude per integer, and these values need at most

```math
 1+8km_0+4r+D_0+8\beta^2r=O_e(r)
```

bits. Use a flag alone to request a uniform law on fallback. Every ordinary address with positive weight has $`|\widehat H|\lt R`$. Given it, (5) on the remaining signs is exactly the visible quadratic with pins and score

```math
 -\frac\beta2(\|Ux-w_{l_x}\|^2+\|Vy-w_{l_y}\|^2)-b\widehat H x^\top B y . \qquad (6)
```

All other factors are constant at this address.

## Drawing the address

In a trial draw both registers fairly, then sample the indices according to the normalized product weights $K$ for this word. As in [the parent encoder](j20-mix-profile-deployment.md#encoder-without-component-normalizers), first weight each shift by the product of its integer sums in the block, then sample the integers conditionally. Require $`\mathcal I`$ and accept with probability

```math
 \chi(\widehat H)\min(1,\psi(\widehat H,Z)/M),\qquad M=\lceil4096/e\rceil .
```

Keep only the indices and pinned signs. **Clipping affects the address probabilities only.** The decoder uses (6) unchanged.

Compare the accepted trial measure times $M$ with (5). Before dividing by the sum of $K$, clipping loses at most $`\mathbb E\sum K J(Z)^2/M\le4/M`$. Dividing by the sum changes the absolute mass by at most $`\rho\mathbb E J(Z)\le\rho\sqrt2`$, by summing first at each word. Total absolute error is below $`e/256`$. Therefore the trial success probability is at least $`1/(5M)`$, and the successful address law is within $`e/64`$ TV of $`\pi`$. Run at most $`T=\lceil128M/e\rceil`$ trials and use the uniform flag on failure, at extra cost at most $`5M/T\le5e/128`$.

## Sampling the coupled component

Use one joint heat bath for (6). On $m$ free spins the interaction before diagonal removal is the free principal submatrix of

```math
 \begin{pmatrix} -\beta U^\top U & -b\widehat H B \\ -b\widehat H B^\top & -\beta V^\top V \end{pmatrix}.
```

The pins contribute known fields. On the two diagonal blocks after zeroing the diagonal, the top eigenvalue of the signed entrywise hyperbolic tangent is at most $`5/16`$ by [`2333df672`, (1)](j20-synth-projection-sampler-prior.md). Each block uses a positive semidefinite contraction with diagonal bounded by $`1/(4\beta^2)`$. The off-block part has norm at most $`v_0=bR\|B\|_{\rm op}\le 1/8`$ eventually. Its entrywise hyperbolic tangent differs by a matrix with absolute row sums at most $`v_0^3`$, using the maximum entry bound $`v_0`$ and squared row norm bound $`v_0^2`$. Hence the full signed top eigenvalue is at most $`5/16+v_0+v_0^3\lt1/2`$. By [Guo, Spielman and Zhang, v2, Theorem 3](https://arxiv.org/pdf/2610.18639v2#page=3) this gives a gap at least $`1/(2m)`$ for every field.

Start aligned with the combined field. The interaction before diagonal removal has spectrum in $`[-\beta-1/8,1/8]`$, so the log inverse starting probability is at most $`m\log 2+(\beta+2)m/2`$. As in the [gap estimate](j20-synth-projection-sampler-prior.md#bit-implementation), use

```math
 K_0=2m((2+\beta)m+2+\lceil\log_2(32/e)\rceil)
```

updates for ideal TV at most $`e/64`$. Use no updates for zero free spins and a single one for one spin. This bound is uniform over ordinary addresses that can be emitted.

## Finite precision and error

Use the [parent's dyadic conventions](j20-mix-profile-deployment.md#finite-bit-accounting) with

```math
 R_0=2\lceil\log_2(2^{20}rT/e)\rceil,\qquad N=1+2n+2r+q+k+R_0+T+M+K_0,\qquad P_0=8\lceil\log_2(2^{20}N/e)\rceil,\qquad \eta=2^{-P_0}.
```

The integer tables keep distances at most $`R_0`$ from the floor of the center solely for sampling. The list still uses $`\mathcal I`$. Approximate $`\exp(-|u|)`$ from below within $`2\eta`$ for $`u=\log\psi`$. When $`u\gt0`$, use the function $`t\mapsto\min(1,1/(Mt))`$ of this approximation, taking value one at zero. It is $M$-Lipschitz. For nonpositive $u$ just divide by $M$. Multiplying by the taper and rounding down costs at most $`(2M+1)\eta`$ overall on this coin. The same dyadic procedure on the absolute log odds implements each heat bath without a small denominator. The sum of numerical TV errors for the encoder and one decoder by sequential coupling is bounded by

```math
 16Tr\exp(-R_0^2/4)+ \eta[T(10r(2R_0+1)+2m_0q+2M+1)+K_0(2n+4)]\le e/64 .
```

Indeed the bracket is at most $`64N^3`$ and $`R_0^2/4\ge\log(2^{20}rT/e)`$. All loops and stored integers are polynomial in input bit length and $`1/e`$. The dimension at which the spectral and distributional guarantees hold can depend on the promised sequence and fixed slack.

The actual address law is within $`e/64+5e/128+e/64\lt e/8`$ TV of $`\pi`$. Conditional decoding costs at most $`e/32`$ even uniformly, including the exact uniform fallback. Together with (4) and the $`3e/64`$ cost for (5), this proves (1).

## Reproduction and limits

[Python](j20-mix-profile-residual-sampler.py) provides `Residual(A,r,e).address(bits)` and separately `Residual(A,r,e).decode(label,bits)`. Supply a fresh source of fair bits to the second call. The small deterministic trial uses a fully pinned four by four example. Before pinning, 2,048 exact conditional log odds check the signed interaction. The tests compare 909 clipped coins and verify 65 rational spectral parameter choices with $`r=3u^2`$ and $`n=r+(u^2-1)^2`$. These are arithmetic checks. They give no practical speed estimate. [Lean](j20-mix-profile-residual-sampler.lean) verifies the identities `envelope`, `matched`, `target` and inequalities `clip`, `signedGap` at trust zero with standard axioms. The asymptotic analysis and the algorithms remain hand arguments.

The parent implementation uses a pure low-rank statistic and independent registers after addressing. Here both registers are measured, the desired weight can exceed one, and a signed residual remains in the component. The taper, bounded clipping loss and joint spectral estimate address those three changes. The integration identity and the mixing theorem are reused. This comparison concerns the address and fresh conditional sampling interface only. No lower bound on direct sampling or claim of priority follows.
