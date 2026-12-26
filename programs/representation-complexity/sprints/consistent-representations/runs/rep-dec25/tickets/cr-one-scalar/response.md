# Higher moments of a redesigned scalar train

RANK · `cr-one-scalar` · candidate hand proof · 26 December 2026 UTC

## Scales and test

Take the [stationary source, word tests and empirical restriction](windows.md). Fix the tangent dimension $`d\ge4`$ and term count $M$. Let $`\ell=\log\log N`$ and assume

```math
 \frac{\log N}{1+\log(1/r_N)}=\ell\sqrt{\log\ell}.
```

Enlarge the width bound $W$ to at least $`\lceil\log N\rceil`$ while keeping it polylogarithmic. For an integer $`2\le p\le(\log\ell)^{1/10}`$ use

```math
 \begin{aligned}
 R_0&=MW^2,\quad T=10^7 p,\quad m=(2R_0)^{100p(T+2)},\\[0pt]
 h&=m^{-50000p},\quad s=\sin h,\quad b=\lceil 10^6p\log_2 m\rceil .
 \end{aligned}
 \qquad (1)
```

In particular $`L=O_d(p^4\log(2R_0))=o(\ell\sqrt{\log\ell})`$. Every constant power of $`m^p`$ is $`N^{o(1)}`$.

Use Haar $G$ with $`x=Ge`$, a uniform direction $`u\in S^{d-1}`$ independent of $G$, and the circle

```math
 y(t)=G(e\cos t+(0,u)\sin t).
```

Draw the $g$ rotations conditionally on their endpoint $`g_T\cdots g_0 e`$ being $`y(t)`$. This is a disintegration of independent Haar rotations, for instance drawing the later rotations independently and completing the required first column of $`g_0`$ by a uniform frame. For any fixed $t$ the **unconditional joint law** of the $g$ rotations is independent Haar by uniformity of $`y(t)`$. Infinite random inputs are a device for testing the finite alphabet proposals. They are not provided to the trains.

Write $`B_y`$ for the random column of [windows (6)](windows.md#rank-before-observations) given endpoint $y$. It depends on the trial and on the rotations there. Write $`P_*`$ for $`P_{j,z,G}`$ in that equation. Set

```math
 X_0=P_* B_x/s,\qquad X_+=P_* B_{y(h)}/s .
```

All integrations below include $`\mu`$, the subprobability on trials and exteriors from [windows (3)](windows.md#simultaneous-empirical-control), and the displayed rotation sampling, unless qualified. For the law ratio $`R=Q/P`$ on target support, the following bounds hold.

```math
 \mathbb E\|X_0\|^2\le m^{-500000p},\qquad
 \mathbb E\|X_+\|^{2k}\le (1+m^{-10000p})\,\mathbb E_P R^k
 \quad(1\le k\le p).
 \qquad (2)
```

Indeed in [windows (1)](windows.md#programs-for-the-tangent-test) the ideal norm is zero or $s$ respectively. At a center use (4) there including the additive $`3N^{-1/5}/\rho`$ before dividing by $`s^2`$. At a displacement all program probabilities are $`\rho s^2(1+O(m^{-800000p}))=N^{-o(1)}`$. Apply (5) there before dropping column failures. The normalized squared amplitude changes from $R$ only by the indicated relative rounding error on successful columns. Consequently

```math
 \mathbb E\min(1,\|X_+\|^2)\ge 1-\mathrm{TV}(P,Q)-o(1).
 \qquad (3)
```

If $`Q\ll P`$ and $`\mathbb E_P R^2=O(1)`$, then $`\mathbb E\|X_+\|^2=1+o(1)`$ as well. Apply the bounded-function part of (5) there to $`\min(A,R)/A`$ for any fixed $`A\ge1`$, pay the failures and send $A$ to infinity by the second-moment bound.

## The comparison

On a space of mass $`1-o(1)`$ there are vectors $`V_+`$ and $V$ with the following properties. Extend missing values by zero. The exclusions can be made independently of $u$ and of the random endpoint columns conditional on $`j,z,G`$.

* $`\mathbb E\|X_+-V_+\|^2=o(1)`$, counting exclusions also, whenever $`\|R\|_{L^p(P)}\le p^2`$ or $`p=2`$ with a bounded second moment.
* On the included space alone, the squared residual is at most $`m^{-20}`$ in expectation, even without these assumptions.
* $`V=A_*u`$ with a real $`M\times d`$ matrix independent of $u$.
* For $`1\le k\le p`$ the following hold.

```math
 \begin{aligned}
 \left|\mathbb E\|V_+\|^{2k}-\mathbb E\|V\|^{2k}\right|&\le m^{-1000p},\\[0pt]
 \left(\mathbb E\|V_+\|^{2p}\right)^{1/(2p)}
 &\le\left(\mathbb E\|X_+\|^{2p}\right)^{1/(2p)}+o(1).
 \end{aligned}
 \qquad (4)
```

For the first assertion, the excluded measure below is $`O(m^{-1})`$ and the bound follows by Hölder and (2). We prove the comparison directly. It extends the [second and fourth moment regression](../cr-noise/response.md#choice-of-frames-and-regression) at `660c4b8c42f6272e3ce9fa19bd9fd5a320ba0abb` to a slowly growing moment order and averaged errors. The regularization will act on **tensor powers of the column**.

## Smoothing conditional moments

For $`1\le k\le p+1`$ the matrices $`C_k^0(y)=\mathbb E (B_y B_y^\top)^{\otimes k}`$ admit positive semidefinite sphere polynomial approximants $`C_k`$ of degree at most $m$, with uniform operator error $`m^{-10^6p}`$ off a null set. They and their first three derivatives along unit-speed great circles have norms at most $`m^6`$.

Here are details uniform in $p$. Vectorize the moment. After the initial rotation its integrated $`L^2`$ norm is at most $`R_0^k`$. Each next rotation updates the moment by

```math
 U_{\rm new}(y)=\int D(g)U(g^{-1}y)\,dg,\qquad \|D(g)\|_{\rm HS}\le R_0^{2k}
```

by taking $`2k`$ copies of the transfer matrix and using the uniform previous endpoint. Degree-$`j`$ spherical harmonics on $`S^d`$ have dimension $`a_j=\binom{j+d}{d}-\binom{j+d-2}{d}\asymp_d (j+1)^{d-1}`$ and form an irreducible representation of the rotations. See [Dai and Xu, Corollary 1.4](https://arxiv.org/pdf/1304.2585v1#page=3) and [Theorem 7.2](https://arxiv.org/pdf/1304.2585v1#page=18). For complex coefficients the commuting orthogonal projection argument is unchanged since invariant harmonics at a fixed pole form one complex line. An orthogonal projection commuting with rotations is scalar on all evaluation vectors by transitivity, and they span. Density follows from polynomial approximation and harmonic decomposition.

On this degree the update has norm at most $`R_0^{2k}/\sqrt{a_j}`$. Indeed the matrix coefficients of the rotation action times $`\sqrt{a_j}`$ are orthonormal by averaging matrix units. Use Bessel on every scalar entry of $`D(g)`$ and bound the resulting integrated operator by its Hilbert–Schmidt norm. Point evaluation costs $`\sqrt{a_j}`$ by invariance and integration. Thus the tail above $m$ is bounded uniformly by

```math
 R_0^{k+2kT}\sum_{j\gt m} a_j^{(1-T)/2}\le m^{-2\cdot10^6p}.
```

This uses $`d\ge4`$, (1) and $`\exp(O_d(T))\le m`$ for large $N$. Symmetrize and add $`m^{-1500000p}I`$ for positivity, using continuity and full support of surface area. The original moments are bounded by $m$ using the deterministic column bound. Restrict the approximants to great circles. Bounding each Fourier coefficient by the uniform norm costs at most another $`(2m+1)m^3`$ for derivatives through order three, as claimed.

## Controlling the higher moment despite large columns

Use the weight below at a sample $B=B_y$, writing $`b_p=B^{\otimes p}`$. Set

```math
 \begin{aligned}
 \tau&=m^{-1000p},\quad H(y)=(C_p(y)+\tau I)^{-1},
 \quad w_y=1+b_p^\top H(y)b_p,\\[0pt]
 A(y)&=C_1(y)+C_{p+1}(y)[H(y)],\\[0pt]
 \lambda&=m^{-120},\quad J(y)=(A(y)+\lambda I)^{-1},\quad
 Z(y)=\lambda I-\lambda^2 J(y).
 \end{aligned}
 \qquad (5)
```

The brackets contract the last $p$ factors against $H$ by partial trace. This preserves positivity by sandwiching with its positive square root there. We have $`1\le w_y\le m^{1002p}`$ and

```math
 \left\|A(y)-\mathbb E w_y B_y B_y^\top\right\|\le m^{-900000p},\qquad
 \mathbb E w_y\le 2+R_0^p .
 \qquad (6)
```

The partial trace costs at most $`R_0^p\|H\|`$ on the approximation errors. The expectation uses $`\mathrm{tr}(H C_p)\le R_0^p`$. Hence $`\|A\|\le m^2`$ by the pointwise column bound. On a circle the first three derivatives of $A$ are bounded by $`m^{5000p}`$ using up to four inverse factors, the dimension bound and the moment polynomial estimates.

## Local regression

Exclude $`\|P_*\|_{\rm HS}\gt m^2`$ at cost at most $`m^{-2}`$ by [windows (6)](windows.md#rank-before-observations). At cost $`O(m^{-2})`$ more, uniformly in the trial, require at $x$ for all unit tangent directions

```math
 \|A'(0)\|\le m^{40},\qquad \|Z''(0)\|\le m^{-50}.
 \qquad (7)
```

Indeed on each circle the adjugate formula gives trigonometric quotients for the entries of $A$ with common nonzero denominator, of degrees at most $`(R_0^p+2)m`$. Clearing the denominator in the next inverse gives degrees at most $`m^4`$ for $Z$. Entries and their first two derivatives have numerator and denominator degrees bounded by $`m^6`$. On a circle such a real function has absolute value at most $a$ and derivative exceeding $b$ in absolute value on a fraction at most $`O(m^6 a/b)`$. Split at zeros of the derivative numerator, use the variation within the range on each monotone interval, and handle constants directly. Haar invariance makes the origin uniform around the circle for any fixed frame direction. For entries of $A$ use $`(m^2,m^{38})`$. For entries of $Z$ use $`(m^{-120},m^{-85})`$, then for their derivatives use $`(m^{-85},m^{-53})`$. Here $`0\preceq Z\preceq\lambda I`$. A union over matrix entries and the fixed coordinate directions and normalized pair sums suffices. The first derivative is linear in the direction. The second is quadratic since the acceleration of the great circle at the origin is minus the pole times the squared tangent speed. Polarization in fixed dimension gives (7). All moment null exceptions can be ignored by the uniform marginals and Fubini.

On the included set define, with matrices at $x$ unless otherwise indicated,

```math
 D_u=P_* A'(0)J(x),\qquad V_+=D_u B_{y(h)},\qquad V=D_u B_x.
```

The derivative varies linearly with $u$ for the same center sample. We have $`\|D_u\|_{\rm HS}\le m^{162}`$. The shift from $`V_+`$ to $V$ in each moment through order $`2p`$ costs at most

```math
 m^{324k}(h m^6+2m^{-10^6p})\le m^{-1000p},
```

by tracing the moment difference against $`(D_u^\top D_u)^{\otimes k}`$. This proves the first line of (4).

Fix a row $`a^\top`$ of $`P_*`$, put $`v=J A'(0)a`$, and average the two quadratic forms of $`A(y(\pm h))`$ at $`a/s\mp v`$. Taylor expansion gives

```math
 \frac{a^\top A a}{s^2}
 +a^\top(A''/2-A'JA')a-\lambda\|v\|^2 + O(m^{-10000p}\|a\|^2).
```

The terms odd in $h$ cancel with opposite choices of sign, using $`(A+\lambda I)v=A'a`$. The remainder bound follows from the first three derivative bounds, $`\|v\|\le m^{160}\|a\|`$ and $`h/s=1+O(h^2)`$. Twice differentiating (5) gives $`Z''=2\lambda^2 J(A''/2-A'JA')J`$. By (7) the middle quadratic form is at most

```math
 m^{-50}(\|a\|^2+\lambda^{-2}\|A\|a^\top A a).
```

The extra coefficient of $`a^\top A a`$ is below $`s^{-2}`$. Drop the nonpositive term, double the average and discard the nonnegative residual for the negative direction. Substitute (6), whose errors multiplied by $`O(s^{-2}+m^{320})`$ remain negligible. Sum over rows to obtain, conditionally on the frame, direction and exterior,

```math
 \mathbb E w_{y(h)}\|X_+-V_+\|^2
 \le 4m^{1002p}\,\mathbb E\|X_0\|^2 + m^{-40}.
 \qquad (8)
```

Thus the integrated weighted residual is at most $`m^{-30}`$ on the included set by (2).

## From weighted square error to a higher norm

At fixed frame, direction and exterior let $`Y=\mathbb E\|V_+\|^{2p}`$ and $`E=\mathbb E w_{y(h)}\|X_+-V_+\|^2`$. Pointwise Cauchy–Schwarz in the metric defining the weight gives

```math
 \|V_+\|^{2p}\le w_{y(h)}(Y+m^{-500p}).
```

Indeed $`b_p b_p^\top\preceq w_{y(h)}(C_p+\tau I)`$. Trace against $`(D_u^\top D_u)^{\otimes p}`$. The ridge and moment error cost at most $`2\tau m^{324p}`$. Consequently

```math
 Y\le Y^{1-1/(2p)}\|X_+\|_{L^{2p}}
       +Y^{1/2}(Y+m^{-500p})^{(p-1)/(2p)}E^{1/2}.
```

Use $`\|V_+\|\le\|X_+\|+\|V_+-X_+\|`$, then Hölder for the first term and Cauchy–Schwarz with $`\|V_+\|^{2p-2}\le w_{y(h)}(Y+m^{-500p})^{(p-1)/p}`$ for the second. For $`Y\ge m^{-500p}`$ divide by $`Y^{1-1/(2p)}`$ to bound $`Y^{1/(2p)}`$ by $`\|X_+\|_{L^{2p}}+2\sqrt E`$.

To integrate this bound one needs small $E$ **at the conditioning values**, not merely on average. Exclude also those triples $`j,z,G`$ with $`4m^{1002p}\mathbb E\|X_0\|^2\gt m^{-40}`$. This costs at most $`m^{-2}`$ by (2) and is independent of $u$ because $x$ and its conditional column law are fixed before the direction. Now $`E\le2m^{-40}`$ uniformly by (8). In the smaller $Y$ case the conditional norm is already at most $`m^{-250}`$. Minkowski over the conditioning variables proves the second line of (4). These final exclusions are included in the definition of $`V_+,V`$ throughout. No moment of the proposal has been replaced by a bounded one without an explicit hypothesis.
