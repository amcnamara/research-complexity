# Sampling both the address and the quadratic component of a Gaussian profile

MIX · `j20-mix-profile-deployment` · 21 December 2026 UTC · start `3db6ae7b8`. Uses the [conditional sampler estimate `2333df672`](j20-synth-projection-sampler-prior.md) from SYNTH. [Two separate bit algorithms](j20-mix-profile-deployment.py) and [partial Lean](j20-mix-profile-deployment.lean). Hand proof, independent review and priority open.

## Decision

**Yes.** Take a rational $n$ by $n$ matrix $A$ of rank $`r\ge1`$ and unit Frobenius norm. Let $`x,y`$ be two registers of $n$ signs with product uniform reference $`U_0`$. The target is

```math
 \frac{dP}{dU_0}=\frac{f(x^\top A y)}{p},\qquad f(t)=e^{-t^2/2},\qquad p=\mathbb E_{U_0}f(x^\top A y)\ge1/2.
```

The last inequality uses $`\mathbb E_{U_0}(x^\top Ay)^2=1`$ and $`e^{-u}\ge1-u`$. Fix public rational $`0\lt\epsilon\le1/4`$.

* A randomized encoder given $A$ emits an address of at most $`O_\epsilon(r)`$ bits. The public algorithm and $A$ specify one visible quadratic Gibbs law per address. Pinning specified spins uses closure.
* A decoder given only $A$ and that address, using **fresh** private bits, samples the corresponding component with mean conditional TV at most $`\epsilon/2`$ under the actual address probabilities. The complete output has TV at most $`\epsilon`$ from $P$. Both algorithms have worst-case polynomial bit work in the rational input length and $`1/\epsilon`$. The same public tolerance is built into both.
* All persistent random choices, including discrete shifts and pinned signs, are in the address. There is no exponential table, random advice, common random seed or call to a component normalizer. The encoder uses trial words and retains only the address. Direct rejection from $`U_0`$ could sample the target alone but would supply no such two-stage representation.

The upper construction needs no flatness. For the requested $`\log n=o(r)`$, $`r=o(n)`$ and nonzero singular values within a factor two, the price is **$`\Theta(r)`$ bits for sufficiently small fixed TV**. Indeed $`\|A\|_{\rm op}\le2/\sqrt r`$. At $`\log M=o(r)`$ the [full-score comparison `bdf00afc4`, (1)](j20-mix-dense.md) gives the lower error threshold

```math
 d(1)=2\big[\Phi(\sqrt{2\log 2})-\Phi(\sqrt{\log 2})\big]\gt0
```

by [`66fd442aa`, (6)](j20-mix-spectral-profile-limit.md#explicit-thresholds-and-the-cost-between-them). Here $`\Phi`$ is the standard normal CDF. Apply this to the exact address mixture, whose TV is bounded by the sum of the output error and the mean conditional error. For example, requiring both errors at most $`1/20`$ forces $`\Omega(r)`$ bits, since $`d(1)\gt0.16`$. This is a restriction on the representation interface. It gives no runtime lower bound on general sampling.

## A rational factorization and a discrete observation

Take orthogonal rows of a rational $r$ by $n$ matrix $U$ spanning the column space of $A$, with row lengths in $`(1/2,1]`$. Set

```math
 V=(UU^\top)^{-1}UA,\qquad A=U^\top V,\qquad \|U\|_{\rm op}\le1,\quad \|U\|_{\rm F}^2\le r,\quad \|V\|_{\rm F}\le2 .
```

Use rational orthogonalization of independent columns and rescale by powers of two. All reduced numerators and denominators have polynomial bit sizes. Indeed before rescaling each residual is a column minus its projection via the Gram matrix of the preceding independent original columns. Clear input denominators and use determinant bounds and Cramer's rule to bound bit lengths, including nonzero norms squared away from zero by an inverse power of two with polynomial exponent. During each projection on the stored orthogonal rows, summing at most $n$ such rational terms also has polynomial bit length.

Put $`\sigma=2^{-\lceil\log_2(128/\epsilon)\rceil}`$ and $`\beta=\sigma^{-2}`$. Only the first register is measured. We want a short address describing $w$ near $Ux$, so that the second register can use a **single quadratic** score $`-(w^\top Vy)^2/2`$. A coordinatewise grid of fixed spacing with a fixed offset can have systematic normalization error growing with $r$. We average the offsets within small blocks using a deterministic integration rule.

Set

```math
 b=\left\lceil\frac{\log_2(2048r/\epsilon)}{20}\right\rceil,\qquad q=2^{4b},\qquad m=\lceil r/b\rceil .
```

Divide the coordinates into $m$ consecutive blocks of sizes $`d\le b`$. In each use a deterministic vector $`a\in\{0,\ldots,q-1\}^d`$ satisfying

```math
 h\cdot a\not\equiv0\pmod q \quad\text{for every integer }h\text{ with }0\lt\|h\|_1\le b . \qquad (1)
```

Choose the entries successively. At coordinate $i$ enforce the exclusions whose last nonzero entry is $`h_i`$. Each excludes at most $`\gcd(q,h_i)\le b`$ values. There are at most $`2^b\binom{2b}b\le 8^b`$ vectors by signs and weak compositions. Since $`b8^b\lt 2^{4b}`$, the first permitted value always works. Enumerate these vectors directly by remaining absolute sum. Both the count and $q$ are polynomial in $`r/\epsilon`$. The [rank-one integration identity of Achtsis and Nuyens, (1)](https://web.maths.unsw.edu.au/~josefdick/MCQMC_Proceedings/MCQMC_Proceedings_2010_Preprints/AchtsisNuyens-final.pdf#page=1) gives the Fourier cancellation used below. No novelty in the quadrature principle is claimed.

A discrete index $`l=(j,z)`$ contains one $`j_i\in\{0,\dots,q-1\}`$ per block and $`z\in\mathbb Z^r`$. Let $`d_j`$ concatenate the componentwise fractional parts of $`j_i a/q`$ on each block. Set

```math
 w_l=\sigma(z+d_j),\qquad K_l(u)=q^{-m}(2\pi)^{-r/2}\exp\left(-\frac{\|w_l-u\|^2}{2\sigma^2}\right).
```

For every $`u\in\mathbb R^r`$ we have

```math
 \left|\sum_l K_l(u)-1\right|\le\rho=\epsilon/512 . \qquad (2)
```

Indeed periodizing the unit Gaussian in grid units gives Fourier coefficients $`e^{-2\pi^2\|h\|^2}`$ by integrating the translated cells. The series converges absolutely. Averaging the $q$ offsets leaves only frequencies with $`q\mid h\cdot a`$. By (1), the error per block is at most

```math
 \sum_{\|h\|_1\gt b}e^{-2\pi^2\|h\|^2} \le e^{-16 b}\left(\sum_{k\in\mathbb Z}e^{-2k^2}\right)^d \le 2^{-20b}.
```

Use $`2\pi^2\gt18`$, $`k^2\ge |k|`$ for integers and the geometric series. Multiplying block sums gives (2) since $`m2^{-20b}\le\epsilon/2048`$.

With $`N_l=(w_l-u)/\sigma`$, completing the square at $`u+\sigma v`$ gives

```math
 \sum_l K_l(u)e^{v^\top N_l}\le(1+\rho)e^{\|v\|^2/2}.
```

For each unit $v$ apply this at $`v,-v`$ and use $`s^2\le e^s+e^{-s}`$. Thus

```math
 \sum_l K_l(u) N_l N_l^\top\preceq4 I . \qquad (3)
```

The spectral bound here prevents a factor $r$ in the error of the predicted score.

## The ideal finite list

Keep only $`\|z\|_1\le H=\lceil2048r/(\sigma\epsilon)\rceil`$. The unnormalized joint weight on $`(x,y,l)`$ is

```math
 2^{-2n}\mathbf1_{\{\|z\|_1\le H\}} K_l(Ux) f(w_l^\top V y). \qquad (4)
```

Before truncation the mean absolute difference of the summed density from $`f(x^\top Ay)`$ is at most $`\rho+5\sigma`$. Indeed $f$ is one-Lipschitz. Use Cauchy with total weight at most $`1+\rho`$ and squared discrepancy bounded in mean by $`4\sigma^2\|V\|_{\rm F}^2\le16\sigma^2`$ from (3) and isotropy of $y$. For truncation use

```math
 \mathbb E_x\sum_l K_l(Ux)\|z\|_1 \le 8 r/\sigma .
```

This follows from $`z=Ux/\sigma+N_l-d_j`$, $`\mathbb E\|Ux\|^2\le r`$, (2), (3), $`\|d_j\|_1\le r`$ and Cauchy. The discarded mass is therefore at most $`\epsilon/256`$. In total the unnormalized error is at most $`\rho+5\sigma+\epsilon/256\lt\epsilon/16`$. Write $`p_*`$ for the mass in (4). Then $`p_*\ge1/3`$ and the normalized word error is at most $`\epsilon/8`$ by the triangle inequality, dividing the unnormalized error by $`p\ge1/2`$.

Append to the label the values of $x$ on

```math
 S=\{i:(U^\top U)_{ii}\gt 1/(4\beta^2)\},\qquad |S|\le4\beta^2 r .
```

For each resulting label the exact component factors into independent draws

```math
 \begin{aligned} x&\ \propto\ \mathbf1_{\{x_S=\text{pinned signs}\}} \exp(-\beta\|Ux-w_l\|^2/2),\\[0pt]
 y&\ \propto\ \exp(-(w_l^\top Vy)^2/2). \end{aligned}\qquad (5)
```

Here proportionality describes the two probability masses. Both are visible quadratic laws in closure. Specified signs are recoverable with finite fields to arbitrary TV accuracy if desired. Charge one flag bit, $4bm$ shift bits, a sign and unary magnitude with terminator per integer, and the pins. With deterministic right padding the total is at most

```math
 1+4bm+2r+H+|S|=O_\epsilon(r). \qquad (6)
```

The flag permits a uniform fallback component. The order of pins and all vectors $a$ are deterministic functions of the public data.

## Encoder without component normalizers

In one conceptual trial draw uniform $x$. Sample $l$ from the **untruncated** weights $`K_l(Ux)`$ normalized for this $x$. Reject if $`\|z\|_1\gt H`$. Otherwise draw an independent uniform $y$ and accept with probability $`f(w_l^\top Vy)`$. Emit $l$ and the pins, erasing both trial words. Under exact operations the single-trial accepted measure on words and indices is (4) divided pointwise by $`\sum_l K_l(Ux)`$. Its unnormalized absolute error from (4) is at most $`\rho`$, since summing before the acceptance factors gives exactly the absolute normalization discrepancy for each $x$. Thus success probability is at least $`1/4`$, and the accepted address law differs from the ideal marginal $`\pi`$ by TV at most $`3\rho`$. This bound is needed because normalizing the observation given $x$ can otherwise distort the component mixture.

Use at most $`B=\lceil64/\epsilon\rceil`$ trials, returning the flag for uniform on failure. The extra error is at most $`(3/4)^B\le1/(1+B/4)\le\epsilon/16`$.

Each block is sampled separately. For each of its $q$ candidate shifts, the sum of the integer weights is the product over its coordinates of

```math
 \sum_{k\in\mathbb Z}\exp(-(k-c)^2/2),\qquad c=(Ux)_i/\sigma-(d_j)_i .
```

Choose the shift proportional to these products, then each integer independently according to its summand. Merely drawing the shifts uniformly would remove the cancellation of the conditional normalizers.

## Decoder and the role of the address weights

Recompute the two matrices and decode the label. If the flag requests uniform, return a uniform word. For the other labels sample the two registers independently.

### First register

For $`m_0`$ free signs the first conditional law in (5) has interaction matrix $`-\beta P`$ with $P$ the free principal block of $`U^\top U`$ and a known field including the pinned values. Thus $`0\preceq P\preceq I`$ and the maximum diagonal $`\delta`$ is at most $`1/(4\beta^2)`$. By [SYNTH `2333df672`, (1)](j20-synth-projection-sampler-prior.md) the random single-site heat bath has gap at least $`1/(2m_0)`$ for every field. More explicitly [Guo, Spielman and Zhang, v2, Theorem 3](https://arxiv.org/pdf/2610.18639v2#page=3) require the top eigenvalue of the **signed entrywise** hyperbolic tangent of the zero-diagonal interaction $J$ to be below one. Here

```math
 \lambda_{\max}(\tanh J)\le\beta\delta+\beta^3\delta^2\le5/16 .
```

Removing the diagonal contributes at most $`\beta\delta`$ to the top eigenvalue. Bound the absolute row sum of the entrywise cubic remainder by $`\beta^3\delta^2`$ via $`|P_{ij}|\le\delta`$ and $`P^2\preceq P`$.

Start aligned with the known field. The initial inverse probability has log at most $`m_0\log2+\beta m_0/2`$. Use

```math
 K=2m_0\left((1+\beta)m_0+2+\lceil\log_2(16/\epsilon)\rceil\right)
```

updates for ideal TV error at most $`\epsilon/32`$ by the [gap computation](j20-synth-projection-sampler-prior.md#bit-implementation). Zero free sites need no updates and one needs just one exact heat bath update. This is polynomial even with $`\beta=O(\epsilon^{-2})`$.

### Second register

The decoder tries at most $`L=\lceil128/\epsilon\rceil`$ independent uniform second registers with acceptance $`f(w_l^\top Vy)`$ and uses uniform on failure. Put $`a_l=\mathbb E_y f(w_l^\top Vy)`$. Its conditional TV error is at most $`(1-a_l)^L`$. Some individual labels can have small $`a_l`$. The key is that the ideal label weights, summed over pins, are exactly

```math
 \pi(l)=\mathbf1_{\{\|z\|_1\le H\}}a_l\,\mathbb E_x K_l(Ux)/p_* .
```

Therefore the **mean** conditional error is at most

```math
 \sum_l\pi(l)(1-a_l)^L \le\frac{1+\rho}{(L+1)p_*}\le\epsilon/32 . \qquad (7)
```

Indeed $`(L+1)a(1-a)^L\le1`$ on $`[0,1]`$ by summing the first $`L+1`$ terms of the geometric series for the first success. The same acceptance factors that permit sampling the address pay for rare slow second components. No uniform conditional guarantee on this side is asserted.

## Finite bit accounting

Here are the numerical conventions of [`Code`](j20-mix-profile-deployment.py). All arithmetic except the finite coins below is rational. Keep the terms with $`|k-\lfloor c\rfloor|\le R`$ where $`R=2\lceil\log_2(65536rB/\epsilon)\rceil`$. In every coordinate the nearest term has weight at least $`1/2`$ and the omitted relative mass is at most $`8e^{-R^2/4}`$ by summing the two tails. This holds for every shift. Renormalizing the joint shift and integer law on the retained choices thus costs at most $`8r e^{-R^2/4}`$ per trial. This center-dependent truncation is solely a sampling error. The **list definition** keeps the center-independent cutoff (4).

Take $`P_0=8\lceil\log_2(65536(1+n+r+q+b+R+B+L+K)/\epsilon)\rceil`$, $`\eta=2^{-P_0}`$.

1. For $`x\ge0`$ return a dyadic lower approximation of $`e^{-x}`$ of absolute error at most $`2\eta`$. Return zero when $`x\ge P_0`$. Otherwise use $`\ell=P_0+2\lceil\log_2 P_0\rceil+4`$ and start from $`1-x/2^\ell`$ rounded down to $`P_0+\ell+8`$ fractional bits. Square $`\ell`$ times rounding down at the same precision and return $`P_0`$ fractional bits. The analytic error before rounding is at most $`x^2/2^\ell`$ by $`-u-u^2\le\log(1-u)\le-u`$ for $`0\le u\le1/2`$. Rounding losses before the final output sum to at most $`2^{\ell+1}2^{-P_0-\ell-8}`$ by the Lipschitz constant two of squaring on $`[0,1]`$.
2. For each integer coordinate the unnormalized mass loss relative to its truncated sum is at most $`4(2R+1)\eta`$. Products lose at most the sum of relative losses. Because errors are downward, the same bound summed over the coordinates controls TV after normalizing the whole block law. In particular one uses the **same** dyadic entries for the shift weights and the subsequent conditional draws. Integer products over at most $b$ coordinates require polynomial bit length.
3. Use $`P_0`$ uniform bits and cumulative weights for any finite table of size $D$. This costs at most $`D\eta`$ TV by endpoint rounding. For a heat bath compare the sign favored by the log odds to the other one using weights $`1,e^{-|\text{log odds}|}`$, so even very large fields present no small denominator. Truncate and round the latter by step 1. Site selection uses the same finite table convention.

By sequential coupling, a bound on the combined numerical errors, allowing all encoder trials and one decoder, is

```math
 8Br e^{-R^2/4}+ \eta\left[B(5r(2R+1)+mq+2)+K(n+4)+2L\right]\le\epsilon/32 .
```

For example, with $`N=1+n+r+q+b+R+B+L+K`$ the bracket is at most $`32N^3`$ and $`\eta\le(\epsilon/(65536N))^8`$. The tail term uses $`R^2/4\ge\log(65536rB/\epsilon)`$. All loop counts and integer lengths are polynomial. Deterministic right padding in (6) can be implicit since the integers are self-delimiting and the pin count is known.

The actual address law $`\widehat\pi`$ has TV from $`\pi`$ at most $`3\rho+\epsilon/16+\epsilon/32\lt\epsilon/8`$. Write $`E_l`$ for the conditional decoding TV with the pins understood as part of the index. Then $`\mathbb E_\pi E_l\le3\epsilon/32`$ by the two decoder bounds and numerical error, hence $`\mathbb E_{\widehat\pi}E_l\le3\epsilon/32+\epsilon/8\lt\epsilon/2`$. The output TV from $P$ is bounded by $`\epsilon/8`$ for (4), plus $`\mathrm{TV}(\widehat\pi,\pi)`$ and the actual mean conditional error. This proves the advertised guarantee.

## Scope and verification

[`66fd442aa`, (5)](j20-mix-spectral-profile-limit.md#constructing-the-whole-word-law) gives a list by integration, allowing free real evaluations and component masses. Here the addresses have an explicit deterministic interpretation and an efficient sampler. [Koehler, Lee and Risteski, Theorem 1.1](https://proceedings.mlr.press/v178/koehler22a/koehler22a.pdf#page=4) charges the negative spectral mass in an exponential. [`2333df672`](j20-synth-projection-sampler-prior.md#why-the-choice-of-theorem-matters) shows a limitation of that bound even after diagonal shifts on flat frames. The theorem of Guo, Spielman and Zhang supplies the conditional mixing estimate after the pins. Our additional operations are the small-block integration rule, posterior weights generated by trials, the complete bit charge and the second-register averaging. The rules of numerical integration and the spectral mixing theorem are prior work. The comparison makes no general runtime lower bound or priority claim.

[Python](j20-mix-profile-deployment.py) gives `Code(A,epsilon).address(bits)` and `Code(A,epsilon).decode(address,bits)`. Supply separate fresh fair bit sources implementing `bits(k)`. The tests use pseudorandom draws for reproducibility. They check 17,668 exact frequency exclusions, 404 exponential approximations against higher precision, 240 exact posterior identities and a numerical grid probe. They rebuild the decoder for a rational frame with one free first spin and dense signed Walsh frames of ranks one and nine. The latter have entries given by a sum of an odd number of signs divided by $`n\sqrt r`$ and no zero entries. These small cases pin the entire first register under the conservative cutoff. They exercise the interface and arithmetic without measuring asymptotic speed. For an unpinned dense family let $`n=2^{4j}`$ and $`r=(2^j-1)^2`$ and take the orthogonal projection onto the first $r$ Walsh modes divided by $`\sqrt r`$. All entries are nonzero rationals by oddness. For any factorization above, $`U^\top U`$ is bounded by this orthogonal projection in positive semidefinite order, so every diagonal is at most $`r/n`$. At tolerance $`1/20`$ the code checks the unpinned spectral and shift-bit bounds for $`30\le j\le45`$ using the exact dimension formulas without constructing the large matrices. The [SYNTH checks](j20-synth-projection-sampler-prior.py) separately test the spectral input. [Lean](j20-mix-profile-deployment.lean) verifies `paidTail`, `posteriorProduct` and `directional` at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. The analytic, algorithmic and complexity arguments remain handwritten.
