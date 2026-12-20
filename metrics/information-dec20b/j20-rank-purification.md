# Four terminal amplitudes can cost exponential width to replace by one

RANK · `j20-rank-purification` · 20 December 2026 · start `e57e3ff81`. Candidate hand proof. Independent verification and priority open.

## Result and comparison

For arbitrarily large binary word lengths $N$ there are laws $`P_N`$ of **real local purification bond at most 32** with just one four-valued discarded index at the final site, such that every single open-boundary complex scalar Born train in the given order with

```math
 \mathrm{TV}(P_N,|\phi|^2)\le \varepsilon_N,\qquad \varepsilon_N=2^{-\Theta(N)}
 \quad\text{at the tolerance specified in (2) below}
```

has bond at least $`2^{\Omega(N)}`$. The competing scalar train $`\phi`$ has squared norm one. All tensors may depend on site, law, tolerance and horizon, with arbitrary complex precision and phases. There is no other persistent or local hidden index for the competitor. The error is half the sum of absolute probability differences over all words. In particular there is **no** uniform polylogarithmic bound in $`N/\varepsilon`$ at fixed purification width. The exact conversion also costs exponential bond.

[Glasser et al., NeurIPS 2019, extended version, definitions on pp. 3–4](https://arxiv.org/pdf/1907.03741v2#page=3) allow local purification indices and use one scalar for Born rank. This result concerns the two starred purification entries of [Proposition 3, Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) and the [approximation question at the end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8). Their Proposition 5 gives an exponential exact lower bound against **real** scalar amplitudes with a nonnegative source of width two. The present source has only a purification guarantee. The [nonnegative-cut bound](j20-rank-born-upper.md) `e57e3ff81` implies it cannot have uniformly bounded nonnegative cut ranks, since it would then admit polynomial real Born width at the tolerance here.

**Fixed error is different.** This family itself has bounded scalar width at every fixed positive tolerance, as shown below. The [earlier fixed-TV example](j20-rank-born-tv.md) `2318330e2`, [checked at](j20-check-born-tv.md) `46b49598f`, rules out constant width in general but gives no power-law rate. The present proof leaves open whether polylogarithmic width in $N$ always suffices for fixed TV.

**Proof idea.** For one scalar amplitude, squared distance on a three-dimensional tangent space would need three orthogonal vectors in the real plane if the amplitude were differentiable at a zero. A free phase need not have any derivative. Instead, many independent rotations smooth the second and fourth moments of actual suffix vectors when they are grouped by the point reached. A weighted regression then predicts each scalar response to first order from one linear function of the displacement. The fourth moments allow six responses to be tested on the same vector. This last step is where averaging the suffixes solely as mixed states would lose the obstruction.

## A binary rotation law

Fix integers
```math
 T=100000,\quad c=2000000,\quad C=c(T+4).
 \qquad (1)
```

For every sufficiently large integer $n$ the specific claim is

```math
 b=\lceil C\log_2 n\rceil,\quad N=6(T+2)b,\quad
 \varepsilon=n^{-C},\qquad
 \mathrm{TV}(P_N,|\phi|^2)\le\varepsilon
 \ \Longrightarrow\ \mathrm{bond}(\phi)\gt n .
 \qquad (2)
```

For example, take $n$ through the powers of two so that $`\varepsilon_N=2^{-N/(6(T+2))}`$ exactly and $`n=2^{N/(6C(T+2))}`$.

One rotation in $`SO(4)`$ uses six plane rotations with angles in intervals of length $`\pi`$ or $`2\pi`$. Use the usual spherical coordinates for the first column and complete recursively on the stabilizer. More explicitly, in dimension $k$ successively rotate the planes $`(1,2),(2,3),\ldots,(k-1,k)`$ of the current coordinates to send the first axis to the spherical point, then multiply that frame on the **right** by a rotation fixing the first axis in the input. Use fresh angles for that smaller rotation. Under Haar probability the first column is uniform and given it the completion is uniform, by left invariance. The spherical surface element gives independent polar densities proportional to $`\sin^{k-2},\sin^{k-3},\ldots,\sin`$ on $`[0,\pi]`$, and uniform azimuth on $`[0,2\pi]`$. In particular Haar in these angles has bounded density relative to independent uniform angles. Encode the angles in **matrix product order**, with the midpoint of one of $`2^b`$ equal bins selected by $b$ bits per angle.

Take independent uniform bits as reference. Read blocks for $`g_x,g_T,\ldots,g_0`$, in that order. Write $e$ for the first coordinate unit vector, and use hats for quantities computed at midpoints. Define

```math
 \widehat x=\widehat g_x e,\qquad
 \widehat y=\widehat g_T\cdots\widehat g_0 e,\qquad
 F(x,y)=\tfrac12\|x-y\|^2=1-x^\top y,\qquad
 P_N(w)=2^{-N}F(\widehat x,\widehat y)/Z
 \qquad (3)
```

with $Z$ the reference mean of the midpoint density. It is bounded away from zero. For example the azimuth is uniform over midpoints of a full period and the polar angles on $`[0,\pi]`$ have mean cosine zero by reflection. The first column therefore has mean zero, so $`Z=1`$.

Each component of $`\widehat x`$ or $`\widehat y`$ is an entry of a product of width-four matrices with identity steps on unused sites. Each midpoint angle is a constant plus a sum of bit contributions, so its plane rotation is a product of bit rotations, absorbing the constant at one bit. The four component differences, with a common scale $`2^{-N/2}/\sqrt{2Z}`$, are real scalar trains of width at most eight each. Direct sum on their internal indices with a final output flag for the component and summation of the four squared moduli gives (3). All other flags can be fixed. This counts even the choice of component while it is persistent.

At fixed TV approximate $`\sqrt{1-z}`$ uniformly on $`[-1,1]`$ by a real polynomial in $z$ of fixed degree depending only on the error. Such polynomials exist by uniform polynomial approximation. Here $`z=\widehat x^\top\widehat y`$ has constant train width by summing and multiplying the component trains. The polynomial therefore has constant width too, by direct sums and tensor products. Its error in the reference Euclidean norm is at most the uniform error. Normalizing doubles that error at most and squaring costs at most the normalized vector error in TV by Cauchy–Schwarz.

### Analysis under continuous rotations

Suppose (2) fails for unbounded $n$. Refine the bits independently to uniform angles in their bins. Use the scalar amplitude $`f=2^{N/2}\phi`$ on this product space. Replacing midpoint rotations by true rotations in $F$ costs $`O_T(2^{-b})`$ uniformly by telescoping. Change the reference to independent Haar rotations, writing $`x=g_x e`$ and $`y=g_T\cdots g_0e`$. Its density relative to uniform angles is bounded by a constant depending only on $T$. Thus

```math
 \mathbb E\bigl|\,|f|^2-F(x,y)\bigr|=O_T(n^{-C}).
 \qquad (4)
```

This change of measure only tests an error. There is no rescaling by a nonseparable function, nor is the competing train required to be normalized under Haar. The angles can be recovered almost everywhere from the rotation by the frame recursion. From now on all expectations use Haar or its uniform sphere image, and constants may depend on (1).

## From arbitrary phases to bounded transfers

At cut $j$, the suffix consists of $`g_j,\ldots,g_0`$. Each suffix $r$ defines a complex function $`f_r`$ of the remaining prefix, taking finitely many values on angle bins. All these functions at a given cut span dimension at most $n$ by the bond constraint. Call $r$ good at cut $j$ if the mean error in (4), integrated over the prefix at that suffix, is at most

```math
 \theta_j=n^{-C+(j+1)c}.
```

Bad suffixes have probability $`O(n^{-(j+1)c})`$. A fixed good suffix has probability at most $`n^{-c}`$ of becoming bad when an independent rotation is prepended, by the ratio of consecutive thresholds.

Take a basis of the good functions of maximal absolute determinant in coordinates on their span. There are finitely many candidate functions, though goodness may depend on the exact angles. Use one good suffix representative for each basis function. Every good function has all coordinates of modulus at most one by single-column replacement. These are identities of functions on the finite bins, since each bin has positive Haar probability. Pad coordinates to size $n$.

Given a prepended rotation $g$, restrict each basis function at that rotation. Unless one of the chosen representatives becomes bad, all restrictions are good functions at the new cut. Their coordinate columns form a matrix $`D_j(g)`$ of size $n$ with entries bounded by one, using zero columns for padding. On the exceptional set of probability at most $`n^{1-c}`$ set the entire matrix to zero. These choices are measurable by the finite bin description and integration. Starting with $`b_0`$ the coordinates of $`f_{g_0}`$ on good suffixes and zero otherwise, set

```math
 b_{j+1}=D_j(g_{j+1})b_j,\qquad B=b_T .
```

At the final cut write $`a(g_x)^*`$ for the row of basis evaluations. Except on the union of the initial bad event and the exceptional rotation events, $`a^*B=f`$ exactly, by restriction and linearity. This remains true even if the particular intermediate suffix is bad. On that union $`B=0`$. We have

```math
 \begin{aligned}
 \mathbb E\bigl|\,|a^*B|^2-F(x,y)\bigr|&=O(n^{1-c}),\qquad
 \mathbb E\|a\|^2\le 3n,\\[0pt]
 \|B\|&\le n^{T+1},\qquad
 \Pr(\|B\|\gt\sqrt n)=O(n^{-(T+1)c}).
 \end{aligned}
 \qquad (5)
```

Indeed $`0\le F\le2`$, each final basis representative is good, and each matrix has operator norm at most $n$. On a good final suffix, the surviving coordinates are precisely its unique coordinates and have modulus at most one. In particular $`\mathbb E\|B\|^4\le n^2+O(n^{4(T+1)-(T+1)c})`$.

## Smooth moments of the actual suffix vectors

Write $`B_y`$ for the random column $B$ conditioned on endpoint $y$. Define the two Hermitian positive semidefinite moments

```math
 S_0(y)=\mathbb E B_y B_y^*,\qquad
 H_0(y)=\mathbb E (B_y B_y^*)^{\otimes2}.
```

There are positive semidefinite matrix polynomials $`S,H`$ on the unit sphere of degree at most $`L=n^{10}`$ with uniform operator errors at most $`n^{-500000}`$ almost everywhere for these two moments. Their operator norms and first three derivatives along any unit-speed great circle are at most $`n^{100}`$ for large $n$.

To prove this, at every step use the conditional moment of order $`p=2,4`$ given $`g_j\cdots g_0 e`$. Vectorize the entries, preserving Frobenius norm. Since the incoming endpoint is uniform and independent of the next Haar rotation, the update of the vector function $V$ is

```math
 V'(y)=\int M(g)V(g^{-1}y)\,dg,\qquad
 \|M(g)\|_{\mathrm{op}}\le n^p.
 \qquad (6)
```

Here $M$ is the tensor product of $p$ copies of the transfer matrix $`D_j(g)`$ or its conjugate, ordered to match the entries. This is a transfer of scalar amplitude moments. It keeps the fourth moment of **one** suffix sample.

Degree $`\ell`$ spherical harmonics on the three-sphere form an irreducible complex space for $`SO(4)`$ of dimension $`(\ell+1)^2`$. See [Dai and Xu, Corollary 1.4](https://arxiv.org/pdf/1304.2585#page=3) and [Theorem 7.2](https://arxiv.org/pdf/1304.2585#page=18), also used in [the earlier rotation test](../information-dec20/i20-rank-log.md#large-harmonics-cannot-survive-the-rotation). For the complex assertion, a commuting orthogonal projection sends the reproducing vector at a pole into the stabilizer-fixed line. Invariant homogeneous polynomials depend only on the pole coordinate and the squared perpendicular length, and the Laplace equation fixes the coefficients from the leading one. Transitivity gives the same scalar at every pole, and these vectors span. The harmonic spaces exhaust square-integrable functions by polynomial density and harmonic decomposition.

For a scalar multiplier $`m(g)`$ on this degree, the integral of $`m(g)`$ times the rotation representation has Hilbert–Schmidt norm at most $`\|m\|_2/(\ell+1)`$. Indeed the matrix coefficients multiplied by $`\ell+1`$ are orthonormal by Schur orthogonality, or by averaging matrix units under conjugation and taking traces. Sum the squares of this bound for the entries of $M$. Its pointwise Hilbert–Schmidt norm is at most $`n^p`$ since each base matrix has that norm at most $n$ before taking tensor products. Hence the degree-$`\ell`$ operator in (6) has norm at most $`n^p/(\ell+1)`$. This uses no regularity in $g$.

The initial moment has $`L^2`$ norm at most $`n^{p/2}`$. Point evaluation on a single degree has norm $`\ell+1`$, since the sum of squared basis values is constant by invariance and integrates to dimension. Thus the tail above $L$ after $T$ steps is uniformly bounded by

```math
 n^{p/2+pT}\sum_{\ell\gt L}(\ell+1)^{1-T}
 = O(n^{22-6T})\qquad (p\le4).
```

This holds for the resulting continuous version, equal to the conditional moments almost everywhere. Truncate and add $`n^{-510000}I`$ to keep positivity, obtaining $`S,H`$. To check derivative sizes, (5) bounds the integrated norm of either original moment by $`O(n^2)`$. The degree-through-$L$ projection kernel is bounded in absolute value by $`\sum_{\ell\le L}(\ell+1)^2`$ via Cauchy–Schwarz and invariance. Each restriction is trigonometric of degree at most $L$. Each Fourier coefficient has operator norm at most the supremum, and three derivatives cost at most $`(2L+1)L^3`$ more. These estimates imply the claimed $`n^{100}`$ bounds.

## Regression near a moving zero

Use the parameters

```math
 \tau=n^{-1000},\qquad \lambda=n^{-100},\qquad h=n^{-30000},
 \qquad \rho=n^{-100000}.
```

For positive $W$ let $`H[W]`$ mean the partial trace on the second factor after multiplication by $`I\otimes W`$. This preserves positivity by moving the two square roots of $W$ to opposite sides inside that partial trace. Put

```math
 W=(S+\tau I)^{-1},\qquad A=S+H[W],\qquad
 R=\lambda I-\lambda^2(A+\lambda I)^{-1}.
 \qquad (7)
```

All are functions of $y$. With $`w=1+B_y^*W(y)B_y`$ the true weighted covariance $`A_0(y)=\mathbb E[w B_y B_y^*]`$ differs from $`A(y)`$ by at most $`n^{-490000}`$, using the partial trace norm bound $n$ in operator norm and $`\|W\|\le n^{1000}`$. Also $`\mathbb E w\le n+2`$ pointwise almost everywhere by $`\mathrm{Tr}(WS_0)\le n+1`$. We have $`1\le w\le n^{202000}`$ by (5). Consequently $`\int\|A\|\le n^3`$ for large $n$ by splitting (5) at $`\sqrt n`$. In fact the contribution of $`\|B\|\gt\sqrt n`$ to $`\mathbb E[w\|B\|^2]`$ is $`O(n^{202000+2(T+1)-(T+1)c})`$, and the complement contributes at most $`n(n+2)`$. The weight will control the fourth-moment cost of predicting responses on rare suffixes.

### Generic derivative estimates

Take a uniform oriented orthonormal frame $`(x,v_1,v_2,v_3)`$ in four dimensions. Use the six tangent directions

```math
 \mathcal V=\{v_1,v_2,v_3\}\cup\space
 \{(v_i+v_j)/\sqrt2:1\le i\lt j\le3\}.
```

Primes below denote derivatives along $`y_v(t)=x\cos t+v\sin t`$ at zero. With probability tending to one, simultaneously for these six directions,

```math
 \|A'\|\le n^{41},\qquad \|R''\|\le n^{-39}.
 \qquad (8)
```

Here are details avoiding any uniform lower bound on covariance eigenvalues. Along each circle entries of $`S,H`$ are trigonometric polynomials of degree at most $L$. The adjugate formula for $W$ gives $A$ a common denominator of degree at most $`nL`$ and numerator degrees at most $`(n+1)L`$. Clearing this denominator and applying the adjugate again gives $R$ degrees at most $`2n(n+1)L`$. All denominators are nonzero. Real and imaginary parts and their first three derivatives are real trigonometric quotients of degree at most $`n^{13}`$ for large $n$, by the quotient rule.

For any such real scalar function $u$, the fraction of the circle with $`|u|\le B_*`$ and $`|u'|\gt M_*`$ is $`O(n^{13} B_*/M_*)`$. Split into monotone intervals at the zeros of the derivative numerator, at most twice its degree unless identically zero. The variation within the indicated value range on each interval is at most $`2B_*`$. The frame law is unchanged by a uniform shift on the circle, rotating $x$ and $v$ together. For $A$ use the integral bound to discard $`\|A\|\gt n^{10}`$ with probability at most $`n^{-7}`$, then apply the circle estimate to each real and imaginary entry with $`B_*=n^{10}, M_*=n^{39}`$. For $R$ use $`0\le R\le\lambda I`$ and apply it twice, first with $`B_*=\lambda,M_*=n^{-70}`$, then to the first derivative with $`B_*=n^{-70}, M_*=n^{-41}`$. The union bound over six directions and $`2n^2`$ entries still vanishes. This proves (8). For Taylor remainders, a crude **uniform** bound $`\|A^{(j)}\|\le n^{5000}`$ for $`0\le j\le3`$ suffices. Each inverse derivative uses at most four factors of $W$ and three derivatives of $S$ counted with multiplicity. Combine the preceding polynomial derivative bounds and the factor $n$ for partial trace.

### One prefix testing all six directions

We may choose the frame as above and **one actual prefix** with evaluation vector $a$ of norm at most $n$, so that for $`y=x`$ and all six $`y=y_v(h)`$,

```math
 \mathbb E\bigl[w\,\bigl|\,|a^*B_y|^2-F(x,y)\bigr|\bigr]\le n^{-99000}.
 \qquad (9)
```

Indeed, draw the true prefix endpoint $`x'`$ uniformly in the spherical cap of radius $`\rho`$ about the random $x$ and complete the prefix rotation by its conditional Haar law. Marginally that rotation is Haar, so the norm test follows from (5) with probability tending to one. Each $y$ is uniform. The joint law of this prefix and $y$ is dominated by $`O(\rho^{-3})`$ times independent Haar prefix and uniform point, since the cap volume is bounded below by a constant times $`\rho^3`$. Draw the suffix conditionally on $y$. Equation (5) and the bound on $w$ give mean weighted error against $`F(x',y)`$ at most $`O(n^{202000}\rho^{-3}n^{1-c})`$. Substitution of $x$ for $`x'`$ adds at most $`\rho(n+2)`$. Markov and a union bound prove (9) together with (8). This small jitter avoids evaluating an average error on a null diagonal.

### Linear response

Fix these choices. Let $`A=A(x)`$, $`J=(A+\lambda I)^{-1}`$, and $`d_v=J A' a`$. The map $`v\mapsto d_v`$ is real linear by differentiation. We have $`\|d_v\|\le n^{142}`$. At the center (9) gives $`a^*Aa\le2n^{-99000}`$. For $`y=y_v(h)`$ the following bound holds uniformly on the six tests,

```math
 \mathbb E\left[w\left|a^*B_y/h-d_v^*B_y\right|^2\right]=o(1).
 \qquad (10)
```

To see it, use (7) to replace $`A_0(y)`$ by $`A(y)`$ in the quadratic form at $`a/h-d_v`$, costing $`o(1)`$. Taylor expansion gives the constant, first and second order contributions

```math
 \frac{a^*Aa}{h^2}
 +\frac{a^*A'a-2\Re(d_v^*Aa)}h
 +\frac12 a^*A''a-2\Re(d_v^*A'a)+d_v^*Ad_v+o(1).
```

All omitted terms are $`O(h n^{5000}(\|a\|+\|d_v\|)^2)`$. The first two terms vanish asymptotically. In detail $`\|Aa\|\le(\|A\|a^*Aa)^{1/2}\le2n^{-47000}`$. Positivity at circle times $`\pm n^{-45000}`$ and the second derivative bound give $`|a^*A'a|\le a^*Aa\,n^{45000}+n^{-45000}n^{5000}\|a\|^2=o(h)`$.

Since $`(A+\lambda I)d_v=A'a`$, the remaining expression before the remainder is

```math
 a^*(A''/2-A'JA')a-\lambda\|d_v\|^2 .
```

Direct differentiation of (7) gives $`R''=2\lambda^2 J(A''/2-A'JA')J`$. Thus the first quadratic form equals $`z^*R''z/2`$ for $`z=(A+\lambda I)a/\lambda`$, with $`\|z\|\le n+1`$. It tends to zero by (8). Discard the nonpositive last term to prove (10).

## Transport back to one scalar test

For the same displaced point let $`u=a^*B_y/h`$ and $`v_*=d_v^*B_y`$. Put $`k=(1-\cos h)/h^2\to1/2`$. Equation (9) yields $`\mathbb E[w\,\bigl|\,|u|^2-k\bigr|]=o(1)`$. Clip $u$ radially to the circle of radius $`\sqrt k`$, retaining phase and using any point at zero, and call the result $`u_0`$. Then $`|u-u_0|^2\le\bigl|\,|u|^2-k\bigr|`$. By (10),

```math
 \mathbb E[w|v_*-u_0|^2]=o(1),\qquad
 d_v^* S_0(y)d_v=\mathbb E|v_*|^2=O(1).
```

Consequently $`d_v^*(S(y)+\tau I)d_v=O(1)`$ by the moment approximation and $`\tau\|d_v\|^2=o(1)`$. Weighted Cauchy–Schwarz gives the **pointwise** estimate

```math
 |v_*|^2\le (d_v^*W^{-1}d_v)(B_y^*W B_y)\le O(1) w .
```

This is why the regression uses the extra term in (7). It follows that

```math
 \mathbb E\bigl(|d_v^*B_y|^2-k\bigr)^2
 \le\mathbb E\bigl[|v_*-u_0|^2(|v_*|+\sqrt k)^2\bigr]=o(1).
 \qquad (11)
```

Replace $y$ by $x$ on the left. Only the second and fourth moments enter, evaluated on $`d_v`$ and $`d_v\otimes d_v`$. The change costs $`O((h n^{100}+n^{-500000})(1+n^{568}))=o(1)`$ by the polynomial approximation. Thus one sample $`B_x`$ makes all six squared responses tend to $`1/2`$, by taking a sample with sum of the six squared errors at most twice its mean (or zero for zero mean).

Write $`z_i=d_{v_i}^*B_x\in\mathbb C`$. Their real Gram matrix has rank at most two. Its diagonal tends to $`1/2`$ and the tests $`|(z_i+z_j)/\sqrt2|^2\to1/2`$ force all off-diagonal entries to tend to zero. The determinant would tend to $`1/8`$ although identically zero. This contradiction proves (2). Neither the sign nor the phase of any one entry was specified.

## What the proof uses

**Source and target.** Separate PSD factorizations alone would follow by grouping the local flags on either side. Here (3) actually implements all of them by one train. The output competitor must use a scalar even on its last site. Allowing a vector of four amplitudes there realizes the law exactly. In particular an argument that merely sums away later copies cannot amplify (2) to fixed TV. For this particular family even the product of many independent copies has a bounded terminal-vector control. Regard the four component amplitudes of each copy as a quaternion. Multiplication by that quaternion is a real matrix of size four with entries signed component amplitudes, and it scales squared Euclidean norm by the sum of their squares. Contract those matrices in sequence starting at a fixed unit vector. This needs bounded internal width by direct sum over the sixteen entries of one copy and only a four-vector at the end. It is consistent with a scalar obstruction.

**External scope and significance.** [Goucha and Gouveia, Proposition 3.3](https://arxiv.org/pdf/1909.02417v2#page=8) relate the phaseless rank of an entrywise root to PSD rank. Here PSD rank is already bounded at each cut. [De las Cuevas, Klingler and Netzer, Corollary 30 and Remark 31](https://arxiv.org/pdf/2004.10219v2#page=25) use other norm and gauge hypotheses for their dimension-independent square-root comparisons. [The citation review](j20-timing-glasser.md) distinguishes exact real roots, time-homogeneous processes and unrestricted phases. I found no matching prior upper or lower theorem in those comparisons or a further search for approximate Born rank, phaseless rank and local purification separations. Priority remains unresolved. The conclusion here strengthens the exact comparison for both purification fields to an exponential bond barrier against **one complex scalar** at an explicit positive tolerance. The input and error depend on the horizon. It says nothing about the runtime of a compiler.

**Earlier upper control.** Fixed purification width $r$ implies ordinary full cut rank at most $`r^2`$ by expanding the two crossing indices of the squared network. A direct polynomial bound for fixed $r$ follows by netting conditional suffix laws. At each cut these lie in the row span, have unit mass, and admit a TV $`\delta`$-net of actual rows of size at most $`(1+2/\delta)^{r^2}`$ by packing disjoint half-radius balls in the induced norm. From a stored row output its true first letter and for each positive branch move to a nearest representative of the resulting suffix law. Induction from the end adds at most $`\delta`$ in TV per step. With $`\delta=\varepsilon/N`$ this is a polynomial width model whose hidden state follows deterministically from observed letters. Replacing transition probabilities by their square roots therefore gives a scalar real Born train of that width. Compare [the more general representative argument](../information-dec20/i20-rank-realization-cost.md). Equations (1)–(11) rule out replacing this polynomial by a polylogarithm uniformly. They give no optimal exponent.

## Verification boundary

**Prior exposure.** I knew the three-product exact comparison, the earlier fixed-TV and canonical phase examples, the nonnegative-cut upper and the use of group smoothing for matrix-valued powers in the rotation test. The new test required preserving individual amplitudes with arbitrary phases. The decisive changes were maximal-volume restriction on good suffixes, propagation of fourth moments, and the weight in (7) for transporting scalar errors near zeros. These predictions and their possible failures were recorded in stages on the ticket.

[Python controls](j20-rank-purification.py) run with `OPENBLAS_NUM_THREADS=1 python3.13 -B metrics/information-dec20b/j20-rank-purification.py`. With one bit per angle and one transfer they check all 262144 densities and all 17 internal cuts, with maximum numerical vector-root rank 14. For the 192 orientation-preserving signed permutations in dimension four they check the degree-one orthogonality and convolution direction in (6). They test 48 singular complex fourth-moment contractions with unequal weights, 256 exact rank-one ridge residuals down to $`2^{-256}`$, 4096 planar tests and the asymptotic power budgets. These are small controls, without any search over general competing phases.

[Lean](j20-rank-purification.lean) with Lean 4.19.0, the repository Mathlib path and `--trust=0 -DwarningAsError=true` checks the noncommutative regression identities, scalar fourth-moment inequality and vanishing Gram determinant. The printed axioms use only standard axioms. The main proof, including Haar analysis, bounds on good suffixes, differentiation, clipping, phase quantifiers and selection of common tests, remains by hand. No independent check is assumed.
