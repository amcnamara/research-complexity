# Learning the missing directions from a partial right subspace

MIX · `j20-mix-profile-partial-hint` · 21 December 2026 UTC · start `ed6f63ce9`. [Rational algorithm and controls](j20-mix-profile-partial-hint.py) and [partial Lean](j20-mix-profile-partial-hint.lean). Hand proof. Priority and independent verification open.

## Result

**A subspace capturing one quarter of the squared Frobenius norm suffices.** Exact containment can be dropped from the [polynomial training result `ed6f63ce9`](j20-mix-profile-frame-training.md) without increasing the sample order or the address order. There is no lower bound on the overlap of any single direction. Some true right singular vectors may be orthogonal to the entire supplied subspace.

Use the same growing rank $`r=o(n)`$, $`r\to\infty`$. The unknown real $n$ by $n$ matrix $A$ has unit Frobenius norm, rank $r$ and nonzero singular values within a factor two. Write $U$ for the uniform law of two length $n$ sign registers $`x,y`$ and

```math
 T_D=x^\top D y,\qquad f(t)=\exp(-t^2/2),\qquad dP_A/dU=f(T_A)/\mathbb E_U f(T_A).
```

The learner receives a rational $n$ by $r$ matrix $V$ fixed before the observations, with

```math
 V^\top V=I,\qquad \|AV\|_{\rm F}^2\ge1/4 .
```

It sees iid whole words from $`P_A`$ only. It has no access to $`T_A`$, singular values or paired measurement responses. For all sufficiently large dimensions uniformly over the promises, **$`\Theta(nr)`$ words are necessary and sufficient for a reusable fit at TV $`1/20`$, success $`2/3`$.** Training takes polynomial bit work. The fitted matrix is rational of polynomial bit length and rank at most $r$. Given that matrix, each fresh draw uses a polynomial-time encoder emitting $`O(r)`$ bits and a separate polynomial-time decoder using fresh private randomness. The TV assertion concerns the full output law conditional on the fit. The same assertion holds for the exact mixture with the generated address probabilities and ideal visible quadratic components. The mean conditional decoder error is at most $`1/80`$ under the actual address law.

The lower bound follows by keeping one fixed exact right frame throughout [the packing in `167595335`, (5)–(6)](j20-mix-learn-profile.md#a-packing-with-one-unknown-frame). This is a permitted instance of the hint promise. The second stage updates the estimate throughout the ambient matrix space. It uses an independent batch of words and one scalar weight per word.

## First batch gives a direction with constant correlation

Use $`\tau=10^{-6}`$, $`\delta=10^{-5}`$, $`L=10^6`$. Identify matrices with vectors by row order and use the Frobenius inner product. Let $`\mathcal S`$ be the full second moment operator

```math
 \mathcal S(D)=\mathbb E_{P_A} T_D\,xy^\top .
```

The population estimate in [`ed6f63ce9`, (1)](j20-mix-profile-frame-training.md#the-population-quadratic-form) holds on all matrices before any projection. In particular, eventually

```math
 \sup_{\|D\|_{\rm F}=1} \left\|\mathcal S(D)-D+\tfrac12\langle D,A\rangle A\right\|_{\rm F}\le \tau . \qquad (1)
```

To check the enlargement, the proof of the cited estimate takes each sequence of unit directions, decomposes it along $A$ and an arbitrary Frobenius-unit matrix perpendicular to $A$, then uses [the independence limit](j20-mix-learn-profile.md#nearly-coincident-scores) and fourth moments. That proof uses $`2/\sqrt r\to0`$ for the operator norm bound on $A$ and no restriction on the test direction's rank. It gives the uniform scalar quadratic form bound by subsequences. Self-adjointness gives (1). We do not set the target rank equal to $n$ or estimate this full operator empirically in operator norm.

Project onto matrices $`wV^\top`$ with $w$ of size $n$ by $r$. The second moment $`\Sigma`$ of $`x(V^\top y)^\top`$ is within $`\tau`$ in operator norm of $`I-aa^\top/2`$ where $`a=AV`$ is vectorized. Although $a$ need not be unit, $`1/2\le\|a\|\le1`$. Thus the population form is at most $`7/8+\tau`$ at $`a/\|a\|`$ and at least $`2/5`$ in all unit directions. Its directional fourth moments are at most 18 because $`P_A`$ has density at most two under $U$ and the sign fourth moment bound applies twice.

Take $`m_1=\lceil10^5 nr/\tau^2\rceil`$ words and run [`fit` from the parent](j20-mix-profile-frame-training.py). By [Oliveira, Theorem 3.1](https://arxiv.org/pdf/1312.2903v1#page=5) with moment ratio 12 and Chebyshev in the single direction $`a/\|a\|`$, the empirical matrix $C$ satisfies

```math
 C\succeq(1-\tau)\Sigma,\qquad a^\top C a/\|a\|^2\le 7/8+2\tau
```

with probability at least $`5/6`$. These are precisely the [parent's two bounds](j20-mix-profile-frame-training.md#one-sided-empirical-control) with the new upper level. For its unit direction $u$ within $`\tau`$ of the minimum empirical value, put $`s=|\langle u,a\rangle|`$. Then

```math
 (1-\tau)(1-s^2/2-\tau)\le 7/8+3\tau,\qquad s\ge49/100.
```

After rational unit normalization at error $`1/2048`$ modulo sign, the matrix $Q$ returned by the first fit therefore obeys

```math
 \|Q\|_{\rm F}=1,\qquad |c|\ge1/5,\qquad c=\tfrac12\langle Q,A\rangle . \qquad (2)
```

It need not give a good fit by itself. The algorithm never evaluates $c$.

## Independent update on the full matrix

Condition on the first batch. With $`[t]_L=\max(-L,\min(t,L))`$ form

```math
 Y=Q-\frac1{m_2}\sum_{i=1}^{m_2}[x_i^\top Qy_i]_L x_i y_i^\top, \qquad m_2=\lceil 10^4 nr L^2/\delta^2\rceil .
```

Here the subscript indexes new iid words. With conditional probability at least $`11/12`$ we have a decomposition

```math
 Y=cA+F+N,\qquad \|F\|_{\rm F}\le\delta,\qquad \|N\|_{\rm op}\le\delta/\sqrt r . \qquad (3)
```

**Bias.** Without clipping the conditional mean is $`Q-\mathcal S(Q)`$. For any unit Frobenius direction $D$ the clipping error paired with $D$ has absolute value at most

```math
 \sqrt{\mathbb E_{P_A} T_Q^4/L^2}\sqrt{\mathbb E_{P_A} T_D^2}\le 6/L.
```

Indeed the density bound gives the two moment bounds 18 and two. Taking the supremum and using (1) gives $`\|F\|_{\rm F}\le\tau+6/L`$. This part needs no inverse square root of rank. A bias concentrated on a few singular modes can have larger operator norm than the noise tolerance.

**Noise.** For any unit vectors $`u,v`$ the scalar summand $`B=[T_Q]_L (u^\top x)(v^\top y)`$ has moments

```math
 \mathbb E_{P_A}|B|^k\le 2 L^k(2k-1)!!\le2(2L)^k k!,\qquad k\ge2 .
```

Under $U$ use independence and Cauchy on each linear sum with the even moment of order $2k$. This even moment is at most the Gaussian one by expanding and retaining even multiplicities. Transfer using the bounded density. The centered variable thus has absolute moments at most $`2(4L)^k k!`$. Its moment generating function at $`|t|\le1/(8L)`$ is at most $`\exp(64L^2t^2)`$ by summing the series from order two. Independence and $`t=b/(128L^2)`$ yield

```math
 \Pr(|u^\top N v|\ge b)\le2\exp(-m_2 b^2/(256L^2)),\qquad 0\lt b\le16L.
```

Use $`1/4`$-nets of both unit spheres with at most $`9^n`$ points each by disjoint ball packing. The maximum on these pairs is at least half the operator norm by approximation in the two slots. Set $`b=\delta/(2\sqrt r)`$. The union failure probability is at most $`2\exp(2n\log9-10^4n/1024)\lt1/12`$. This proves (3) conditionally for every unit seed, including rare first transcripts. The two probability losses together are at most $`1/4`$.

## Rank recovery without a spectral gap

Use the [rational Jacobi routine of `d014c20d4`](../information-dec20/i20-synth-pca.md#rational-arithmetic-without-separating-ties) on $`YY^\top`$ with tolerance $`\eta=\delta^2/r`$ in off-diagonal Frobenius norm. It gives a rational orthogonal matrix $O$ such that dropping the off-diagonal entries of $`O^\top YY^\top O`$ and conjugating back gives a matrix $H$ with $`\|H-YY^\top\|_{\rm op}\le\eta`$. Let $W$ contain the $r$ columns of $O$ with largest resulting diagonal entries, ties by index. Write $`P=WW^\top`$ and $`X=PY`$.

For any rank $r$ orthogonal projector $`P_0`$, $`\mathrm{tr}(PH)\ge\mathrm{tr}(P_0H)`$ since the diagonal of $`O^\top P_0 O`$ lies in $`[0,1]`$ and sums to $r$. Passing back to $`YY^\top`$ costs at most $`2r\eta`$. Take $`P_0`$ projecting onto the column space of $A$. By least squares in that space,

```math
 \|Y-X\|_{\rm F}^2\le\|Y-P_0Y\|_{\rm F}^2+2r\eta \le\|Y-cA\|_{\rm F}^2+2\delta^2 .
```

Set $`D=X-cA`$, $`d=\|D\|_{\rm F}`$. Subtracting the squared noise on both sides before applying (3) gives

```math
 d^2\le 2\langle D,F+N\rangle+2\delta^2 \le 2\delta d+2(\delta/\sqrt r)\sqrt{2r}\,d+2\delta^2 .
```

Indeed $D$ has rank at most $2r$, so its nuclear norm is at most $`\sqrt{2r}\,d`$ by Cauchy. Thus $`d\le6\delta`$ on the good event. This argument does not charge the full Frobenius norm of the empirical noise, which could grow with dimension. No singular value separation is required for the projection.

## Rational fit and fresh output

Since $`|c|\ge1/5`$ on the good event, $X$ is nonzero there and

```math
 \left\|X/\|X\|_{\rm F}-\mathrm{sign}(c)A\right\|_{\rm F}\le 2d/|c|\le60\delta .
```

Apply [the parent's rational sphere map](j20-mix-profile-frame-training.md#making-the-weight-exactly-unit) to the entries of $`W^\top Y`$, producing a rational unit Frobenius matrix $R$ within $`1/2048`$ of its normalized version modulo sign. For a zero input on a failed run instead use any coordinate unit matrix of that shape. Set $`\widehat A=WR`$. Normalizing in these coordinates keeps rank at most $r$. Since $W$ is an isometry, $`\widehat A`$ has exact unit Frobenius norm and, on success,

```math
 \min_\pm\|\widehat A\pm A\|_{\rm F}\le 60\delta+1/2048.
```

Using [`167595335`, (1)](j20-mix-learn-profile.md#why-whole-word-tv-identifies-the-score-matrix) in the forward direction gives TV at most twice this bound, with no flatness assumption on the estimate. Pass $`\widehat A`$ to [`8d3e698e6`](j20-mix-profile-deployment.md) at tolerance $`1/40`$. As in [the first training result](j20-mix-profile-frame-training.md#composition-with-fresh-draws), use an independent encoder and fresh decoder, and charge the mean conditional error even for the comparison with ideal components. For either output law the bound is

```math
 2(60\delta+1/2048)+1/40+1/80\lt1/20 .
```

This holds with training probability at least $`3/4`$. For several independent calls given a successful fit, joint TV is at most the sum of the per-call bounds. No simultaneous guarantee for unbounded reuse is asserted.

The first fit has polynomial bit complexity as proved in `ed6f63ce9`. The second batch uses only rational arithmetic with a common denominator from $Q$ and $`m_2`$. For the Jacobi step note $`\|Y\|_{\rm op}\le1+nL`$. Dividing $`YY^\top`$ and $`\eta`$ by $`(1+nL)^2`$ puts the input within the norm bound of `d014c20d4`. The same pivot and bisection choices result without dividing, since all tests scale together. Thus the number of rotations and the bit lengths are polynomial, including the precision needed for the scaled tolerance. The last sphere map, matrix multiplication and subsequent deployment all take polynomial bit work. The large constants in the sample bound are for a uniform theorem and give no practical training recommendation.

## Comparisons and verification

The closest local result `ed6f63ce9` requires the entire right space to use its estimate as the fit. Here the projected minimizer supplies a scalar weight for fresh observations. The population approximation controls bias in Frobenius norm and the empirical update only needs operator norm accuracy. The separation of these error metrics is what permits recovery when most energy is missing. [Cai and Zhang, rank-one projections, Corollary 2.1](https://arxiv.org/pdf/1310.5791#page=7) and [Remark 2.2](https://arxiv.org/pdf/1310.5791#page=11) have the same order of samples for recovering a low-rank matrix from exact measured responses, including sign designs. Here the design pairs themselves follow the tilted distribution and there is no measured response. Oliveira's estimate and the rational rotation construction are reused. The result does not establish necessity of a hint, computational hardness without it or priority for the method.

[Python](j20-mix-profile-partial-hint.py) imports the earlier [training code](j20-mix-profile-frame-training.py) and [Jacobi implementation](../information-dec20/i20-synth-pca.py). Call `fit(V,batch1,batch2)` with distinct independent batches, then use the [address and decoder code](j20-mix-profile-deployment.py) at $`1/40`$. The deterministic interface control uses the same constructed 4,864-word table in each slot solely to test the arithmetic. It hides the fourth matched axis, recovers a nonzero coefficient on it and passes a fit of absolute correlation about $`0.982`$ to fresh address and decoder calls. It is not a test of the asymptotic success guarantee.

For a quarter-energy control, take a diagonal matrix on $`r=4k`$ active coordinates scaled by $`1/\sqrt r`$ and a hint containing the first $k$ active coordinates and $3k$ inactive coordinates. For the ideal seed on the first $k$ scaled by $`1/\sqrt k`$, write $S$ for the sum of the $r$ matched signs and $`\rho=(\mathbb E_{P_A}S^2-r)/(r(r-1))`$. Exchangeability gives pair moment $`\rho`$. The population update on the first $k$ has entries $`-(k-1)\rho/\sqrt k`$ and on the remaining active coordinates $`-k\rho/\sqrt k`$. All others vanish by sign symmetry. The code uses exact binomial counts and floating tilt weights in 16 examples with no clipping needed, comparing with $`A/4`$. It also checks both signs of forced clipping and 84 rational projection cases including ties, zero input and concentrated bias.

[Lean](j20-mix-profile-partial-hint.lean) checks the scalar steps `seed`, `clip_cost`, `cancel`, `truncate` and `normalize` at trust zero with standard axioms. The probabilistic, matrix and algorithmic arguments are hand proofs.
