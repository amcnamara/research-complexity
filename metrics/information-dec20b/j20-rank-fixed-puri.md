# Repeated local flags force more than polylogarithmic scalar Born width at fixed TV

RANK · `j20-rank-fixed-puri` · 20 December 2026 · start `4dad237d6`. Candidate hand proof. Independent review and priority open.

## Claim

For an unbounded sequence of lengths $N$, there are binary probability laws of **constant real local purification bond** such that

```math
 \inf_{\phi}\mathrm{TV}(P_N,|\phi|^2)\longrightarrow1
 \quad\text{for scalar complex Born width at most}\quad
 2^{a(\log_2 N)^{1/6}}
 \qquad (1)
```

for an absolute $`a\gt0`$. Thus even TV $`1/8`$ can require more than any polylogarithm. The order is given. Width is the maximum internal dimension in an open-boundary tensor train. The competitor uses one normalized scalar amplitude, arbitrary phases, arbitrary precision and arbitrary dependence of the cores on position, length and target. The source may discard binary indices locally, summing squares over their values. All other indices that persist between sites count toward the bond. There is no external shared label. TV is half the probability one-norm on the whole word. These are existence comparisons for the law itself.

This concerns both purification columns in [Glasser et al., extended NeurIPS 2019 version, Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) under the [approximation question at the end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8). The [earlier width-two source](j20-rank-born-tv.md), [checked here](j20-check-born-tv.md) `46b49598f`, excludes every constant scalar width at fixed TV. Its nonnegative cuts imply a [polylogarithmic upper bound](j20-rank-born-upper.md) `e57e3ff81`. Here a coherent two-state variable and repeated local discards give a different rate. The [one-flag rotation test](j20-rank-purification.md) `4dad237d6` motivates the estimates below. We give the argument including the required analytic steps without assuming its conclusion.

### Why a different block is needed

After observing past blocks of a scalar train and summing out future blocks, the current block can have a **vector** of terminal amplitudes. Even many independent copies of a sum of four squared real amplitudes can use constant terminal-vector width when those four trains have constant width. Regard the components as a quaternion, multiply quaternions in sequence and use multiplicativity of the squared norm. Each multiplication has a four by four matrix with entries signed components.

The block below contains two disjoint internal paths that can interfere whenever all the discarded bits agree. It keeps both paths available through the block. At the level of a multilinear response, the two paths will test an identity matrix of size $`2^k`$. The hard step is to obtain that multilinear response from a vector of arbitrary functions of the binary words. We use independent rotations in every layer, moments of degree two and four, and estimates for the change of one layer. In particular the errors there propagate **linearly** through the layers.

## A finite multilinear test

Take $`k\ge2`$. Each $`z_t\in\mathbb R^8`$ has coordinates indexed by three bits $`(i,j,\omega)`$. Set $`i_0=i_k=0`$ and define

```math
 F(z_1,\ldots,z_k)=\sum_{\omega\in\{0,1\}^k}
 \left(\sum_{i_1,\ldots,i_{k-1}}\prod_{t=1}^k
   z_{t,i_{t-1},i_t,\omega_t}\right)^2 .
 \qquad (2)
```

On inputs of norm at most one it lies in $`[0,8^k]`$ by counting terms. A change of size $`\delta`$ in each vector changes it by at most $`2k\,8^k\delta`$ there by telescoping.

Let $`\mathcal U`$ consist of the eight coordinate vectors and all pairwise sums of distinct coordinate vectors divided by $`\sqrt 2`$. Suppose a real multilinear map $p$ into $`\mathbb C^d`$ (real linear in each input, with complex output coordinates) satisfies

```math
 \bigl|\|p(z)\|^2-F(z)\bigr|\le 2^{-k^2}
 \qquad (z\in\mathcal U^k).
 \qquad (3)
```

Then $`2d\ge2^k`$ for large $k$. Here is the two-list argument, using SYNTH's stability observation for the disjoint-path test. Realify the outputs. The coefficient of a word of coordinate choices in $p$ is its value on that tuple of coordinate vectors. If adjacent hidden bits are incompatible or an endpoint is wrong, its squared norm is at most $`2^{-k^2}`$. Consider the lists of coefficients $`u_\omega,v_\nu`$ obtained by taking all internal bits zero and all internal bits one respectively, with arbitrary discarded strings. For each pair the two chosen coordinates differ at **every** layer. Extract the coefficient in the squared norm multiplying both chosen coordinates at each layer by applying the following operation in all $k$ layers to the relevant quadratic function of that input.
```math
 2f((e_i+e_j)/\sqrt2)-f(e_i)-f(e_j).
```
For the difference of the candidate and target the resulting error is at most $`4^k 2^{-k^2}`$. For $F$ the result is twice the indicator $`\omega=\nu`$. Indeed the only compatible ordered pairs following these two coordinate choices are the two complete paths, forward or exchanged. Switching the assignment at any internal boundary makes **both** paths incompatible there. In $`\|p\|^2`$ these other assignments contribute at most $`2^k 2^{-k^2}`$ in absolute value by Cauchy–Schwarz. Hence the cross Gram matrix $`(\langle u_\omega,v_\nu\rangle)`$ differs from identity by less than one in maximum absolute row sum for large $k$. Its rank is $`2^k`$, proving the assertion. This uses no tensor train constraint on $p$.

## Binary block, tolerance and repetition

Take

```math
 \begin{aligned}
 m&=2^{k^4},\quad T=100000,\quad c=10^7 k,\quad C=c((T+1)k+2),\\[0pt]
 b&=Ck^4,\qquad \epsilon=m^{-C},\qquad d=2^{k-2},\qquad r=d^2 .
 \end{aligned}
 \qquad (4)
```

All estimates are for sufficiently large $k$. In particular $`r^{O(k)}`$ and $`\exp(O(k^2))`$ are $`m^{o(1)}`$. We keep the large fixed constants to separate the precision scales.

Each layer contains $`T+2`$ rotations in $`SO(9)`$ in order $`G,g_T,\ldots,g_0`$. Write $e$ for the first unit vector in $`\mathbb R^9`$ and $`\Pi`$ for projection onto its last eight coordinates. For this layer use

```math
 y=g_T\cdots g_0e,\qquad z=\Pi G^\top y.
 \qquad (5)
```

Encode a rotation by 36 plane angles. In dimension $j$ apply successive plane rotations $`(1,2),(2,3),\ldots,(j-1,j)`$ to move the first vector to a spherical point, then multiply this frame on the right by an independent rotation fixing the first input axis. Recurse on the remaining $`j-1`$ coordinates. Haar measure is obtained by choosing the first column uniformly and the completion uniformly by left invariance. The angles for that column have independent polar densities proportional to $`\sin^{j-2},\ldots,\sin`$ on $`[0,\pi]`$ and a uniform azimuth on $`[0,2\pi]`$, by the spherical surface element. Thus Haar density relative to independent uniform angles is bounded by a fixed constant, and the angle parameters are recovered almost everywhere. The letter order within a rotation is the factor order of the matrix used in (5), reversing the factors and negating the angles for $`G^\top`$. Encode an angle by $b$ binary digits selecting the midpoint of one of $`2^b`$ equal bins.

A block has length $`s=36(T+2)kb`$. Use density $`F(\widehat z)/Z`$ relative to uniform bits, where hats denote midpoint evaluation and $Z$ is the reference mean. The normalizer $Z$ is at most $`8^k`$ and positive for large $k$. Under independent Haar rotations the unrounded mean of $F$ is $`2^{2k-1}9^{-k}`$ by diagonal second moments. Midpoint changes cost $`O_T(k8^k 2^{-b})`$ uniformly by telescoping rotations and (2). Haar is dominated by a constant to the power $k$ times uniform angles.

Every coordinate in (5) is a width-nine real scalar train, choosing the local order for the first rotation to be the product order for $`G^\top`$ and encoding $G$ accordingly. Each midpoint angle is a constant plus a sum of bit contributions, so each plane rotation factors along its bits. Carry at most eight such coordinate trains in direct sum during a layer. Join them on their first and last bits with the incoming and outgoing bit $i$, sending $`\omega_t`$ to a binary discarded index at the last bit of the layer. Thus internal width at most 72 and interlayer width two suffice for (2). The scalar normalizer and uniform amplitude are absorbed into cores. Concatenate independent blocks by scalar boundaries, keeping these same resource bounds.

**Block assertion.** There is no approximation within TV $`\epsilon`$ by a train of width at most $d$ with squared output norm in $`\mathbb C^d`$. This means a normalized law obtained by squaring the norm of the output of one vector-valued train. The terminal index counts toward the dimension bound. The remainder of the proof establishes this assertion.

Grant it temporarily and take $`J=m^{3C}`$ independent blocks. In a scalar proposal condition on any past of positive probability, replacing its past by the contracted incoming vector. Summing over future blocks gives a positive semidefinite terminal form on the last bond of this block. Its square root and a scalar normalization give exactly an allowed terminal-vector law. Its affinity $`\sum\sqrt{P Q}`$ with the target block is at most $`\sqrt{1-\epsilon^2}`$ by Cauchy–Schwarz applied to the difference of squares of roots. Successively summing from the last block bounds full affinity by $`(1-\epsilon^2)^{J/2}`$, with null histories contributing zero. TV is at least one minus affinity, which tends to one. Now $`N=Js`$ has $`\log_2 N=\Theta(k^6)`$, proving (1) for sufficiently small $a$.

## Simultaneous interpolation on good inputs

Suppose instead that a block approximation exists along an unbounded sequence. Multiply the vector amplitude by $`2^{s/2}\sqrt Z`$ and call this bin function $f$. Refine each angle independently to a uniform point in its bin and use true rotations in the target. Under independent Haar rotations,

```math
 \mathbb E\Delta\le m^{-C+o(1)},\qquad
 \Delta=\bigl|\|f\|^2-F(z_1,\ldots,z_k)\bigr|.
 \qquad (6)
```

Indeed the discrete error in reference mean is at most $`2 Z\epsilon`$ and the angle replacement and density bounds above apply. No factoring of Haar weights into the competitor is needed.

The $G$ rotations will remain unpinned. In layer $t$ call $`(g_j,\ldots,g_0)`$ a segment of length $`j+1`$, $`0\le j\le T`$. When this segment is fixed, the resulting functions $f$ of all remaining inputs span complex dimension at most $r$. This follows by expanding the two bounding bond indices of the contiguous segment, including the terminal index at the very end. The functions include **all** output coordinates. The construction below gives independent random columns $`B_t\in\mathbb C^r`$ from the rotations of the complete segments, and a multilinear extension in their coordinates. We need control after substituting any subset of coordinate vectors for these columns.

Process layers in increasing order. A pin in an earlier layer fixes its complete segment to a chosen basis representative there, leaving its $G$ free. Define

```math
 p=(t-1)(T+1)+j+1,\qquad \theta_p=m^{-C+pc}.
```

Call the segment good if for **every** choice of earlier pins, including no pins, the average of $`\Delta`$ with the segment and those pins fixed is at most $`\theta_p`$. Average the remaining independent Haar inputs. For each $j$ take a maximal absolute determinant basis of the good segment functions in coordinates on their span, choosing one actual good representative per basis element. The complete segment basis supplies the possible pins. The empty basis is allowed for zero span. There are finitely many distinct bin functions, so the determinant maximum exists. Single-column replacement bounds all coordinates of good functions by one in modulus. Pad the coordinate vectors to $r$ by zeros. All identities of functions on bins hold on all words since every bin has positive probability.

For the initial segment $`j=0`$ the failure probability is at most $`m^{-c+o(1)}`$. Indeed the mean with any earlier pins was at most $`\theta_{p-1}`$ by goodness of the last such pin, or (6) for no pins, with the harmless $`m^{o(1)}`$ factor. There are at most $`(1+r)^k`$ choices. Markov and the union bound give the estimate, including $`t=1`$. Likewise for any fixed good segment, prepending one Haar rotation makes it bad with probability at most $`(1+r)^k m^{-c}`$, by averaging over that rotation for each earlier pin choice. In particular complete segments are bad with probability at most $`m^{-c+o(1)}`$.

Start with the initial coordinates on good inputs and zero otherwise. For each next $g$, restrict the current basis functions at $g$ and express them in the next basis. If any current representative becomes bad, set the entire map to zero. Otherwise the columns of this $r$ by $r$ matrix $`D_j(g)`$, including zero padding, have entries bounded by one in modulus. The exceptional rotations have probability at most $`m^{-c+o(1)}`$. The test uses only $g$ and the fixed basis choices. The maps are measurable by finite bin evaluation and integration. The product acting on the initial column gives $`B_t`$ with

```math
 \|B_t\|\le r^{T+1},\qquad
 \Pr(\text{initial or transfer failure in layer }t)\le m^{-c+o(1)}.
 \qquad (7)
```

Without failure, restriction and linearity show that $`B_t`$ represents the exact complete segment function, even if the particular intermediate segments are bad. On failure the column is zero.

For fixed $`\mathbf G=(G_1,\ldots,G_k)`$, form the complex multilinear vector function $`\mathcal L_{\mathbf G}`$ whose coefficients on basis tuples are the actual values of $f$ at those pins, zero for padded indices. Evaluating at the $`B_t`$ equals $f$ if every transfer succeeds, and zero on failure. The same holds with any subset pinned, considering failure only in the other layers. Indeed each good basis expansion acts as an identity in **all other inputs**, including every subsequently substituted complete segment. Thus (6) with error at most $`m^{-2c+o(1)}`$ holds for $f$ with any pins, by $`\theta_{(T+1)k}=m^{-2c}`$ using (4). After interpolation this gives

```math
 \mathbb E\bigl|\|\mathcal L_{\mathbf G}(\text{pins},B)\|^2-F(z)\bigr|
 \le m^{-c+o(1)} .
 \qquad (8)
```

The integrand on failure is bounded by $`8^k`$. Interpret a padded pin as a zero input in (2), making both terms zero.

## Smoothing suffix moments within each layer

Work in one layer, writing $`B_y`$ for its random column conditioned on the endpoint in (5). The true second and fourth moments are

```math
 S_0(y)=\mathbb E[B_y B_y^*],\qquad
 H_0(y)=\mathbb E[(B_y B_y^*)^{\otimes2}].
```

They admit positive semidefinite matrix polynomial approximants $`S,H`$ on the eight-sphere, of degree at most $`L=m^{10}`$ with operator errors at most $`m^{-500000}`$ almost everywhere. The approximants and their derivatives of orders one through three along great circles of unit speed have norm at most $`m^{200}`$.

Here is the full estimate. At each step the preceding endpoint is uniform independently of the new rotation. The vectorized conditional moment of order $`p=2,4`$ therefore updates by

```math
 V_{\rm new}(y)=\int M(g)V(g^{-1}y)\,dg ,
```

with $`M(g)`$ a tensor product of $p$ copies of $`D_j(g)`$ or its conjugate, and $`\|M(g)\|_{\rm HS}\le r^p`$. Vectorization uses the Hilbert–Schmidt norm. The initial moment has integrated $`L^2`$ norm at most $`r^{p/2}`$.

Degree $`\ell`$ harmonics on the eight-sphere have dimension $`q_\ell=\binom{\ell+8}8-\binom{\ell+6}8\asymp(\ell+1)^7`$ and are irreducible under $`SO(9)`$. See [Dai and Xu, Corollary 1.4](https://arxiv.org/pdf/1304.2585#page=3) and [Theorem 7.2](https://arxiv.org/pdf/1304.2585#page=18). For the complex version, any commuting orthogonal projection sends the evaluation vector at a pole into the line fixed by the pole stabilizer. An invariant homogeneous polynomial depends only on the coordinate along that pole and squared perpendicular length, with harmonicity fixing all coefficients from the leading one. Transitivity then gives the same scalar at every pole, and the evaluation vectors span. Harmonic sums are dense by polynomial approximation and harmonic decomposition.

On this degree the integrated operator has norm at most $`r^p/\sqrt{q_\ell}`$. Indeed the matrix coefficients of this irreducible unitary representation multiplied by $`\sqrt{q_\ell}`$ are orthonormal by averaging matrix units and taking traces. Apply Bessel to each entry of $M$ against these coefficients, and sum to bound the squared Hilbert–Schmidt norm. Evaluation on this degree costs $`\sqrt{q_\ell}`$ by invariance and integration of the sum of squared basis functions. Thus the final tail is bounded uniformly for the continuous version by

```math
 r^{p/2+pT}\sum_{\ell\gt L} q_\ell^{(1-T)/2}
 \le m^{-600000}
```

for large $k$. Truncate and add $`m^{-510000}I`$ to both moments for positivity. The projection kernel through $L$ is bounded by $`\sum_{\ell\le L}q_\ell=O(L^8)`$, and the pointwise bound for the final moments from (7) is $`r^{4(T+1)}=m^{o(1)}`$. Restrictions to great circles are trigonometric polynomials. Bounding Fourier coefficients by the supremum norm, three derivatives cost at most $`(2L+1)L^3`$ more. This proves the asserted estimates.

### A generic frame and a weight for each unprocessed column

Take

```math
 \lambda=m^{-100},\quad \tau=m^{-1000},\quad h=m^{-30000},
 \quad s_h=\sin h,\quad \rho=m^{-100000}.
```

Write $`H[W]`$ for the partial trace on the second factor of $`H(I\otimes W)`$. This is positive for positive $W$ by cycling its square roots inside that partial trace. Define

```math
 W=(S+\tau I)^{-1},\qquad
 A=S+H[W],\qquad R=\lambda I-\lambda^2(A+\lambda I)^{-1},\qquad
 w_y=1+B_y^* W(y) B_y .
 \qquad (9)
```

Pointwise almost everywhere the weight satisfies $`1\le w_y\le m^{1100}`$ by (7), and $`\mathbb E w_y\le r+2`$ by the second moment approximation. The true weighted covariance $`\mathbb E[w_y B_y B_y^*]`$ differs from $`A(y)`$ by at most $`m^{-490000}`$, since partial trace costs at most $r$ in operator norm and $`\|W\|\le m^{1000}`$. In particular $`\|A\|\le m^{o(1)}`$ by (7) and the expected weight. Along every circle $A$ and its first three derivatives have norm at most $`m^{6000}`$. The derivatives of the inverse use at most four copies of $W$ and at most three derivatives of $S$ counted with multiplicity, and the product rule with $H$ suffices.

Choose a Haar frame $U$ and set $`x=Ue`$, $`v=U(0,u)`$ for each $`u\in\mathcal U`$. Use $`y_v(t)=x\cos t+v\sin t`$. With probability tending to one simultaneously in all layers and these directions, the derivatives at zero satisfy

```math
 \|A'\|\le m^{41},\qquad \|R''\|\le m^{-39}.
 \qquad (10)
```

Indeed the adjugate formula on each circle gives trigonometric quotients for $A$ of degrees at most $`(r+1)L`$ with common denominator from $W$. Clearing it and applying the adjugate again gives degrees at most $`2r(r+1)L`$ for $R$. Denominators are nonzero, and real and imaginary parts through three derivatives have degrees at most $`m^{13}`$. For any such real function $`f_0`$, the circle fraction where $`|f_0|\le B_*`$ but $`|f_0'|\gt M_*`$ is $`O(m^{13} B_*/M_*)`$. Split at the zeros of the derivative numerator, at most twice the degree unless identically zero. Variation in the indicated range on one monotone interval is at most $`2B_*`$. The random frame law is invariant under shifting the origin on this circle. Apply the estimate to the entries of $A$ with thresholds $`m^{10},m^{39}`$. For $R$ use $`0\le R\le\lambda I`$ and the threshold pairs $`m^{-100},m^{-70}`$ and then $`m^{-70},m^{-41}`$ for the first derivative. A union bound over $`O(kr^2)`$ real entries and tests proves (10).

## Initial tests at the small displacements

We now fix the frames and a single tuple $`\mathbf G`$ of actual first rotations. A layer can be tested in any of the following ways.

* A **pin** uses a coordinate vector in the interpolating space $`\mathbb C^r`$, and as target input in (2) uses the corresponding value of (5) at that complete segment with the fixed $G$. A padded pin uses target zero.
* A **center** uses the random vector $`B_x/s_h`$ and target zero.
* A **displacement** uses $`B_{y_v(\pm h)}/s_h`$ and target $`\pm u`$.

The randomness for the last two types is independent over layers, conditioned on their indicated endpoints. Give each random vector the weight $`w_y`$ of (9) **before** scaling the vector. For a configuration write $`W_*`$ for the product of all its weights, $X$ for the value of $`\mathcal L_{\mathbf G}`$, and $q$ for (2) at its target inputs. Let $`M=8^k`$, so $`0\le q\le M`$. We may arrange (10) and all of the following simultaneously,

```math
 \mathbb E W_*(\|X\|^2-q)^2\le m^{-100},\qquad
 \mathbb E W_*\|X\|^2\le m^{-100}\quad\text{if any center is used}.
 \qquad (11)
```

To justify this selection, take independent frames and draw each actual $G$ by multiplying its $U$ by an independent Haar perturbation within operator distance $`\rho`$ of identity. Marginally $G$ is Haar. The normalized perturbation law is dominated by $`O(\rho^{-36})`$ times Haar since $`SO(9)`$ has dimension 36 with smooth positive volume density in local coordinates at identity. Equivalently use the ordered product of 36 small plane rotations whose differential at zero is a basis of the skew matrices. For any single configuration the requested endpoints are independently uniform across unpinned layers. Use the conditional segment laws given those endpoints, independently of the perturbations. Given their frames the conditional densities of the actual $G$ satisfy the stated bound. Thus the joint draw of $`\mathbf G`$ and all unpinned segment variables is dominated by $`(O(\rho^{-36}))^k`$ times the independent reference in (8). Each endpoint avoids the null exceptions in the moment bounds.

In (8) divide both squared norms and the target by $`s_h^{2l}`$, with $l$ the number of unpinned layers. Compare first to the **actual** scaled target $`q'`$ using (5) divided by $`s_h`$ in each unpinned layer. The unweighted mean absolute discrepancy, averaged also over frame and perturbation, is bounded by

```math
 m^{(3600000+60000)k-c+o(1)}.
```

The number of configurations is at most $`(r+73)^k=m^{o(1)}`$. Markov gives a simultaneous conditional mean error at most $`m^{-5000000k}`$ with probability tending to one. In particular every fully pinned coefficient has norm at most $`\sqrt{M+1}`$. Here and below fully pinned means all layers use basis representatives or padding.

By (7), multilinearity and this coefficient bound, $`\|X\|^2\le m^{61000k}`$ uniformly, including after conditioning on any of these endpoints. Indeed each random input has norm at most $`r^{T+1}/s_h`$ and summation over at most $`r^k`$ coefficients costs $`m^{o(1)}`$. Also $`q'\le M s_h^{-2k}`$ and $`W_*\le m^{1100k}`$. Hence even the weighted mean **squared** discrepancy against $`q'`$ is at most $`m^{-1000000k}`$. Finally, each scaled unpinned input in $`q'`$ differs from its desired point by at most $`\rho/s_h`$, since replacing $G$ by $U$ gives exactly zero or $`\pm u`$ after scaling. All norms here are at most two, so by expanding (2), $`|q'-q|\le \exp(O(k))\rho/s_h`$. Its weighted square costs at most $`(r+2)^k`$ times its square by independence. If a center is present the target is zero and Cauchy–Schwarz gives the energy bound too, with ample slack. This proves (11). Fix such a choice of frames and rotations.

## Replacing a layer by a linear response

The following estimates are conditional on the sampled vectors in all layers except the one currently being replaced. Write the resulting map in the current input as $`P:\mathbb C^r\to\mathbb C^d`$, and put $`B_*=\|P\|_{\rm HS}^2`$. Its columns are obtained by testing the current layer at pins. In this section use the local abbreviation $`s=s_h`$ in place of the earlier block-length notation, $`y_\pm=y_v(\pm h)`$, $`A=A(x)`$, $`J_0=(A+\lambda I)^{-1}`$ and

```math
 D=P A' J_0,\qquad
 X_\pm=P B_{y_\pm}/s,\qquad
 X_0=P B_x/s,\qquad V_\pm=\pm D B_{y_\pm}.
```

The new response to the positive direction will be $`D B_x`$. It is linear in the real input $u$ because the directional derivative is. No choice of $P$ is used to define the new **input column** $`A'J_0 B_x`$.

### A symmetric residual estimate

Use conditional expectations at the three endpoints. Set $`\sigma=m^{-30}`$ and $`e_0=\mathbb E w_x\|X_0\|^2`$. Then

```math
 L_++L_-\le 4 e_0+\sigma B_*,\qquad
 L_\pm=\mathbb E w_{y_\pm}\|X_\pm-V_\pm\|^2 .
 \qquad (12)
```

For one row $`a^*`$ of $P$, put $`d_v=J_0 A'a`$, of norm at most $`m^{141}\|a\|`$. The residual for each sign is the quadratic form of the weighted covariance on $`a/s\mp d_v`$. Replace this covariance by $`A(y_\pm)`$ at cost $`O(m^{-490000}(s^{-1}+m^{141})^2\|a\|^2)`$. Average the two signs to cancel **all** first-order cross terms with the center. By Taylor expansion the result is

```math
 \frac{a^*Aa}{s^2}+
 a^*A''a/2-2\Re(d_v^*A'a)+d_v^*Ad_v+
 O(m^{-1000}\|a\|^2).
```

The remainder uses $`h/s=1+O(h^2)`$, the uniform derivative bound $`m^{6000}`$ through order three, and $`h m^{6000}(1+m^{141})^2\le m^{-20000}`$. The middle three terms equal

```math
 a^*(A''/2-A'J_0A')a-\lambda\|d_v\|^2,\qquad
 R''=2\lambda^2 J_0(A''/2-A'J_0A')J_0.
```

These identities follow by $`(A+\lambda I)d_v=A'a`$ and differentiating the inverse. Consequently their sum is at most

```math
 \tfrac12 m^{-39}\|(A+\lambda I)a/\lambda\|^2
 \le m^{-39}\left(\|a\|^2+\lambda^{-2}\|A\|a^*Aa\right).
```

In this last bound the coefficient on $`a^*Aa`$ is $`o(s^{-2})`$. Replace the center covariance back using (9), sum over rows and double. This gives (12) for all large $k$. The use of both signs prevents division of earlier center errors by a further small displacement.

### Scalar errors for the entire terminal norm

Let $q$ be the target for the current positive displacement, unchanged by sign. Define

```math
 E_+=\mathbb E w_{y_+}(\|X_+\|^2-q)^2,\qquad
 E_0=\mathbb E w_x\|X_0\|^4,\qquad
 U_+=\mathbb E w_{y_+}\|X_+\|^2 .
```

There is an absolute constant $K$ such that, for $`V=D B_x`$ with **no** weight for the processed layer,

```math
 \begin{aligned}
 \mathbb E\|V\|^2
 &\le K(U_++e_0+\sigma B_*),\\[0pt]
 \mathbb E(\|V\|^2-q)^2
 &\le K(r+2)(M+1)
   \bigl(E_++E_0+e_0+\sigma(B_*+B_*^2)\bigr).
 \end{aligned}
 \qquad (13)
```

First prove the bounds at $`y_+`$. By (12) and the triangle inequality, $`\mathbb E\|V_+\|^2\le2U_++2L_+`$. Weighted Cauchy–Schwarz row by row gives

```math
 \|V_+\|^2\le w_{y_+}\,\mathrm{Tr}\bigl(D(S(y_+)+\tau I)D^*\bigr)
 \le w_{y_+}(2U_++2L_++\sigma B_*).
```

Here $`\|D\|_{\rm HS}^2\le m^{282} B_*`$, so both the moment error and the ridge $`\tau`$ fit the budget. Put $`p=\|V_+\|`$ and $`t=\|X_+\|`$. The elementary bound

```math
 (p^2-q)^2\le 2(t^2-q)^2 + 8(p^2+q)(p-t)^2
 \qquad (p,t,q\ge0)
 \qquad (14)
```

follows by splitting at $`t^2=p^2+2q`$. Above this threshold $`t^2-q\ge p^2+q`$. Below it use $`(p+t)^2\le2(p^2+t^2)\le4(p^2+q)`$ and split the difference at $`t^2`$. Thus the quadratic error at $`V_+`$ costs at most

```math
 2E_++8(2U_++2L_++\sigma B_*+q)L_+ .
```

Use $`U_+\le(r+2)q+\sqrt{(r+2)E_+}`$, $`e_0^2\le(r+2)E_0`$, (12) and $`2ab\le a^2+b^2`$ on the product with $`\sqrt{(r+2)E_+}`$. This proves (13) at $`y_+`$. In particular we charge $`e_0`$ itself and its square, avoiding successive square roots of the previous error.

To move to $x$, the second moment changes by at most $`(h m^{200}+2m^{-500000})\|D\|_{\rm HS}^2`$. For the fourth moment use $`D\otimes D`$ in the same calculation, giving the same factor times $`\|D\|_{\rm HS}^4`$. The costs including the cross term with $q$ are absorbed by (13). This is where the fourth moment of one sample, as opposed to two independent copies of its covariance, is needed.

## Simultaneous replacement and contradiction

A processed layer now uses the random input $`A'_u J_0 B_x`$, with target $`u\in\mathcal U`$ and weight one. Here $`A'_u`$ is the derivative in direction $`U(0,u)`$ for that layer, and $`J_0`$ is its center inverse. For all directions use the **same** column $`B_x`$. Equivalently, preassign one independent column at each layer and apply the specified linear maps.

After $j$ replacements let $`a_j`$ be the maximum weighted squared discrepancy in (11) over all configurations using processed tests at those layers and any allowed unprocessed tests elsewhere. Let $`b_j`$ be the maximum energy in (11) restricted to configurations still having at least one unprocessed center, zero for an empty class. Weights are exactly those of the unprocessed random inputs. There is an absolute $`K_1`$ such that while $`a_j,b_j\le1`$,

```math
 a_{j+1}+b_{j+1}\le [K_1(r+2)(M+1)]^{K_1}
 \big(a_j+b_j+(r+2)^k\sigma\big).
 \qquad (15)
```

Indeed, integrate (13) over the other sampled layers with their remaining weights, of total expected product potentially as large as $`(r+2)^k`$. The three terms $`E_+,E_0,e_0`$ integrate to at most $`a_j,a_j,b_j`$ respectively. For the energy bound a center remains elsewhere, so $`U_+`$ also integrates to at most $`b_j`$. For pin $i$ of the layer being replaced write $`q_i`$ for the target with this pin. Then

```math
 B_*=\sum_i\|P e_i\|^2,\qquad
 B_*^2\le 2r\sum_i\big((\|P e_i\|^2-q_i)^2+M^2\big).
```

Thus $`B_*+B_*^2`$ integrates to at most
```math
 (r+2)^k(1+4r^2 M^2)+4r^2 a_j .
```

This accounting uses pins only on unprocessed indices. The predictor uses the same $`A'_u J_0`$ regardless of all other tests, so the induction estimates apply to the conditional matrices $P$ in (13). In particular large derivative bounds occur only multiplied by the small transport error. There is no product of $k$ inverse ridge factors on previous discrepancies.

From (11) and (15) we obtain
```math
 \max_{0\le j\le k}(a_j+b_j)\le m^{-30+o(1)}
```
by induction, since the accumulated factors are $`\exp(O(k^2))`$. The assumption for the iteration is therefore maintained. At $`j=k`$ the expected sum of squared discrepancies over at most $`36^k`$ tests tends to zero faster than $`2^{-2k^2}`$. Select one tuple of center columns with that sum at most $`2^{-2k^2}`$. The resulting map of the real inputs is multilinear, with values in the original terminal space $`\mathbb C^d`$. It satisfies (3), contradicting $`2d=2^{k-1}`$. This proves the block assertion and hence (1).

## Significance and remaining checks

**Resource comparison.** A bounded purification gives ordinary cut ranks bounded by the square of its width, by expanding both copies of the crossing index. At fixed tolerance this implies a polynomial scalar upper bound in $N$ by covering the actual conditional suffix laws in their fixed-dimensional row spaces, as detailed at the end of [the one-flag record](j20-rank-purification.md#what-the-proof-uses). The representative state is a deterministic function of each generated prefix, so taking square roots of the transition probabilities gives a single scalar train. In contrast, (1) excludes every polylogarithm, and [the separate nonnegative bound](j20-rank-born-upper.md) gives a polylogarithm at bounded nonnegative cut ranks. The construction uses repeated summation over a new binary flag while two internal amplitudes can still interfere. The bound measures the size of a bond. Its logarithm measures the bits to select a bond index. The resulting bound is intermediate between polylogarithmic and polynomial. No polynomial lower bound or permutation-invariant separation follows.

**Earlier results and exposure.** I knew the earlier terminal-vector and rotation arguments, including the quaternion control. The initial attempt to amplify a scalar obstruction by examining rare individual blocks lacked fourth-moment control of the scalar output after future words were summed away. A sparse sum of independent squared displacements also has no disjoint-path cross test. The ticket records the subsequent predictions about repeated irreversible updates, disjoint paths, simultaneous pinning and errors in (12)–(15). I used [SYNTH's two-list stability transfer](j20-synth-path-stability.md) `cf7d43b6d` for (3), with its deterministic unit-probe argument reproduced above. I use no Gaussian or mean-error variant. No conclusion of the single-flag lower bound is a premise here.

**Prior art.** [Glasser et al., Proposition 5](https://arxiv.org/pdf/1907.03741v2#page=7) fix a nonnegative source and lower bound exact real Born rank. The [Adhikary et al. AISTATS 2021 comparisons, Theorems 4.1–4.2](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) involve uniform nonterminating models. [De las Cuevas, Klingler and Netzer, Corollary 30 and Remark 31](https://arxiv.org/pdf/2004.10219v2#page=25) distinguish entrywise $`\ell_p`$ estimates for $`p\gt1`$ with square-root gauge assumptions from dimension-dependent probability one-norm costs. The nonuniform complex scalar competitor here may depend on the entire supplied finite law. The target is fixed whole-word TV with a growth rate. Further searches under approximate Born rank, fixed TV and multilinear tensor networks and [the earlier citation review](j20-timing-glasser.md) furnished no matching statement. Priority remains unresolved.

**Verification.** [The controls](j20-rank-fixed-puri.py) run with `OPENBLAS_NUM_THREADS=1 python3.13 -B metrics/information-dec20b/j20-rank-fixed-puri.py`. They check 499 exponent budgets, 1859 interpolation and pin tuples including a failure visible only after earlier pinning, 80 symmetric covariance expansions with nonzero center, and 919269 configurations through successive replacements for a three-layer model. These are finite numerical tests. [Lean](j20-rank-fixed-puri.lean) with Lean 4.19.0, the repository Mathlib path and `--trust=0 -DwarningAsError=true` checks (14), a symmetric cancellation identity, the scalar pin budget and the mixed-term estimate. Printed axioms are standard. The simultaneous interpolation, harmonic estimates, weighted regression, error induction, cross-coefficient argument and repetition are by hand. Independent verification remains open.
