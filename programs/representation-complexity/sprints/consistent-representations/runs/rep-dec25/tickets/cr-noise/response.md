# A rotation test stable under a separate error in each layer

RANK · `cr-noise` · 26 December 2026 UTC · Candidate hand proof with Lean checks on the new scalar estimates.

The [earlier block proof](../../../../../../../../metrics/information-dec20b/j20-rank-fixed-puri.md) at `a4489ee5042ca5b3663dfa14db6a0461db615451`, [independently checked](../../../../../../../../metrics/information-dec20b/j20-check-fixed-puri.md) at `49fb898233485da96026e5bcfed2776b8775a971`, starts with a mean TV guarantee. It chooses good interpolation points and pays a dimension factor through all layers. Here the hypothesis is different. We will test every programmed word at very small **absolute** error. At a test where the ideal transfer vanishes in several layers the local noise costs multiply. This lets us take $`\log m`$ linear in $k$ and tolerate a noise rate exponentially small in $k$. The estimates below prove this variant directly. The earlier checks do not cover it.

## Statement

For sufficiently large integers $k$ put

```math
 T=100000,\quad d=2^{k-2},\quad r=d^2,\quad m=2^{10^{12} k},
 \quad h=m^{-30000},\quad s=\sin h .
 \qquad (1)
```

Each of $k$ layers receives $`G,g_T,\ldots,g_0\in SO(9)`$ in that order. Let $e$ be the first coordinate vector in nine dimensions. In one layer put $`y=g_T\cdots g_0e`$, $`z=\Pi G^\top y`$, with $`\Pi`$ projecting onto the last eight coordinates. Index those eight by triples of bits $`(i,j,\omega)`$. With $`i_0=i_k=0`$ set

```math
 F(z_1,\ldots,z_k)=\sum_{\omega\in\{0,1\}^k}
 \left(\sum_{i_1,\ldots,i_{k-1}}\prod_{t=1}^k
 z_{t,i_{t-1},i_t,\omega_t}\right)^2 .
 \qquad (2)
```

For real unit-ball inputs $`0\le F\le1`$. The transfer with column $i$ and rows $`(j,\omega)`$ has Frobenius norm at most one. Keep earlier flags as identity factors and project the last state onto zero.

Let $`\mathcal U`$ be the eight coordinate vectors and the 28 normalized sums of two distinct coordinate vectors in eight dimensions. In each layer independently allow three types of test.

* **Ordinary.** All inputs arbitrary. The target input for (2) is $z$.
* **Center.** Require $`y=Ge`$. The target input is zero.
* **Displacement.** Require $`y=G(e\cos h+(0,u)\sin h)`$ for $`u\in\mathcal U`$. The target input is $u$.

Call the value of (2) on the target inputs $q$. Let $l$ count centers and displacements together and $c$ count centers. Negative displacements will enter the proof only through a positive covariance inequality.

**Claim.** There is no function $f$ into $`\mathbb C^d`$ with the following properties.

1. Each rotation separately enters only through a finite measurable encoding, fixed at that position.
2. For each layer and each $`0\le j\le T`$, as the segment $`g_j,\ldots,g_0`$ varies, the functions of **all complementary inputs and the output index** span complex dimension at most $r$.
3. Simultaneously on every test, including every choice of the ordinary inputs,

```math
 m^{3000c}\left(s^{-2l}\|f\|^2-q\right)^2\le m^{-12}.
 \qquad (3)
```

The normalization of $f$ is unrestricted. The uniform requirement allows centers whose probability in a continuous model would be zero. In the application only finitely many distinct words need to be tested.

## Reduction to random columns

At each segment choose a basis of actual segment functions maximizing absolute determinant in any fixed coordinates on their span. The finite encoding makes this possible. Coordinates of any segment have modulus at most one by single-column replacement. Pad by zeros to $r$, interpreting nonexistent representatives as zero functions. Starting with the coordinates of $`g_0`$, prepending each $`g_j`$ applies a matrix $`D_j(g_j)`$ with entries of modulus at most one. Its columns are the coordinates of the old representatives restricted at that rotation, zero for padding. Restriction is a linear map on functions. In particular the final column $B$ satisfies

```math
 \|B\|\le r^{T+1},\qquad r^{4(T+1)}\le m^{1/100}.
 \qquad (4)
```

A zero-dimensional space causes no difficulty. For fixed probe rotations $G$, take the multilinear function $`\mathcal L`$ of $k$ columns whose coefficients are the values of $f$ at tuples of complete representatives. Then $`f=\mathcal L(B_1,\ldots,B_k)`$ pointwise. Indeed the identities expressing a segment in its basis hold at every setting of all the other variables. For the same reason a unit coordinate column can be substituted in any layer as an ordinary input at that representative. Such a substitution is called a pin. A padded pin gives zero on both sides.

The following estimates use independent Haar rotations for the segment only. The columns and transfer matrices were obtained before choosing any probe rotations. Let $`B_y`$ denote a sample conditioned on endpoint $y$, using the conditional law of the whole segment. For example one may disintegrate on the sphere using a uniform frame over the prescribed first column. We use this notation off a null set, avoided below.

## Smooth conditional moments

For clarity we give the numerical margins for the new $m$. Write

```math
 S_0(y)=\mathbb E B_y B_y^*,\qquad
 H_0(y)=\mathbb E (B_y B_y^*)^{\otimes2}.
```

There are positive semidefinite matrix polynomials $S,H$ on the unit eight-sphere of degree at most $`L=m^{10}`$ approximating these moments to operator error $`m^{-500000}`$ almost everywhere. Along any unit speed great circle the approximants and derivatives through order three have norms at most $`m^{200}`$.

Indeed the vectorized order $`p=2,4`$ moment after each successive rotation updates by

```math
 V_{\rm new}(y)=\int M(g)V(g^{-1}y)\,dg,\qquad
 \|M(g)\|_{\rm HS}\le r^p .
```

The preceding endpoint is uniform independent of the new rotation. The matrix $M$ is a tensor product of $p$ transfer matrices or their conjugates. The initial vectorized moment has integrated $`L^2`$ norm at most $`r^{p/2}`$. Degree-$`j`$ spherical harmonics have dimension $`a_j=\binom{j+8}8-\binom{j+6}8\asymp(j+1)^7`$ and are irreducible under $`SO(9)`$. See [Dai and Xu, v1, Corollary 1.4](https://arxiv.org/pdf/1304.2585v1#page=3) and [Theorem 7.2](https://arxiv.org/pdf/1304.2585v1#page=18). For complex harmonics a commuting orthogonal projection sends the evaluation vector at a pole into its own line, since the stabilizer-invariant harmonics there have dimension one by the harmonic recurrence. Transitivity and the spanning evaluation vectors then force a scalar. Harmonics span densely by polynomial approximation and harmonic decomposition.

On degree $j$ the operator norm of the integral update is at most $`r^p/\sqrt{a_j}`$. The matrix coefficients of the irreducible action multiplied by $`\sqrt{a_j}`$ are orthonormal by averaging matrix units. Bessel's inequality entrywise on $M$ bounds the Hilbert–Schmidt norm of the integrated operator. Point evaluation on that degree costs $`\sqrt{a_j}`$ by transitivity and integration. Hence the tail past $L$ has uniform norm at most

```math
 r^{p/2+pT}\sum_{j\gt L}a_j^{(1-T)/2}\le m^{-600000}.
```

Here (4) absorbs the prefactor, and the absolute constants raised to the fixed $T$ do not grow with $k$. Add $`m^{-510000}I`$ to each truncated moment for positivity, using continuity and the almost-everywhere estimate. The projection kernel is bounded by $`O(L^8)`$ by the same dimension sum. By (4) the original moments are bounded by $`m^{1/100}`$. Restricting a polynomial to a circle gives a trigonometric polynomial. Bounding Fourier coefficients by its supremum, three derivatives cost at most $`(2L+1)L^3`$ more. These estimates give the claimed margins.

## Choice of frames and regression

Within a layer, use pointwise matrices and a sample weight

```math
 \begin{aligned}
 \lambda&=m^{-100},\qquad W=(S+m^{-1000} I)^{-1},\\[0pt]
 A&=S+H[W],\qquad J=(A+\lambda I)^{-1},\qquad R=\lambda I-\lambda^2 J,\\[0pt]
 w_y&=1+B_y^* W(y) B_y .
 \end{aligned}
 \qquad (5)
```

Here $`H[W]`$ is the partial trace on the second factor after multiplying by $`I\otimes W`$. It is positive by sandwiching with the positive square root of $W$ inside that trace. Then $`1\le w_y\le m^{1100}`$, $`\mathbb E w_y\le r+2`$ and

```math
 \left\|A(y)-\mathbb E w_y B_yB_y^*\right\|\le m^{-490000}.
```

Use $`\mathrm{tr}(WS)\le r`$ and charge at most $`r m^{1000}`$ for the partial trace with $W$. Thus $`\|A\|\le m`$ by (4) and continuity. The first three derivatives of $A$ along a great circle have norm at most $`m^{6000}`$ by differentiating the inverse in (5), using at most four copies of $W$ and three positive-order derivatives of $S$.

For each layer choose its probe $G$ so that, at $`x=Ge`$, along all the circles $`y(t)=x\cos t+G(0,u)\sin t`$ with $`u\in\mathcal U`$,

```math
 \|A'(0)\|\le m^{41},\qquad \|R''(0)\|\le m^{-39}.
 \qquad (6)
```

The points $`x,y(\pm h)`$ must also satisfy the moment estimates. To see existence, the adjugate formula gives entries of $A$ as trigonometric quotients of degrees at most $`(r+1)L`$ on each circle. Clearing the denominator in the next inverse gives degrees at most $`2r(r+1)L`$ for $R$. The denominators do not vanish. Real and imaginary parts, including derivatives through order three, have numerator and denominator degrees at most $`m^{13}`$. On a circle, the fraction where such a real function has modulus at most $a$ but derivative modulus exceeding $b$ is $`O(m^{13}a/b)`$. Split at the zeros of its derivative numerator, except for a constant function, and bound variation within the relevant range on each monotone interval. A Haar probe is invariant under rotating the origin along the circle. Apply this bound to entries of $A$ at thresholds $`(m^{10},m^{39})`$ and to $R$ then its derivative at $`(m^{-100},m^{-70})`$ and $`(m^{-70},m^{-41})`$. Here $`0\le R\le\lambda I`$. A union over $`O(kr^2)`$ tests and passage to operator norm give (6) with probability tending to one. Each listed point is marginally uniform, so the null exceptions can be avoided. The uniform hypothesis (3) lets us use the chosen probes themselves.

Fix all other layer columns. Let $P$ denote their resulting linear output map on this layer, $`b_*=\|P\|_{\rm HS}^2`$. Abbreviate $`y_+=y(h)`$, $`y_-=y(-h)`$ and define

```math
 D=P A'(0)J(x),\qquad X_+=P B_{y_+}/s,\qquad X_0=P B_x/s,
 \qquad V_+=D B_{y_+},\qquad V=D B_x .
```

The new input $`A'(0)J(x)B_x`$ is linear in $u$ for a **common** sample $`B_x`$, independent of $P$. This is the only place the response is constructed.

**Weighted residual.** With $`\sigma=m^{-30}`$,

```math
 L_+=\mathbb E w_{y_+}\|X_+-V_+\|^2
 \le4m^{1100}\mathbb E\|X_0\|^2+\sigma b_*.
 \qquad (7)
```

For a row $`a^*`$ of $P$, put $`v=J(x)A'(0)a`$, of norm at most $`m^{141}\|a\|`$. Average the quadratic forms of $`A(y(\pm h))`$ at $`a/s\mp v`$. By symmetric Taylor expansion the result is

```math
 \frac{a^*Aa}{s^2}
 +a^*(A''/2-A'JA')a-\lambda\|v\|^2
 +O(m^{-1000}\|a\|^2),
```

where the unmarked matrices are at zero. The linear terms in $a/s$ cancel in the average, $`(A+\lambda I)v=A'a`$, and $`h/s=1+O(h^2)`$. The third derivative bound times $`O(h(1+m^{141})^2)`$ fits the remainder. Differentiating gives $`R''=2\lambda^2 J(A''/2-A'JA')J`$. By (6) the middle quadratic form is at most

```math
 m^{-39}\left(\|a\|^2+\lambda^{-2}\|A\|a^*Aa\right).
```

The coefficient added to $`a^*Aa`$ is smaller than $`s^{-2}`$. Replacing approximate weighted covariances by the actual ones costs $`O(m^{-490000}(s^{-1}+m^{141})^2\|a\|^2)`$. Drop the nonnegative negative-direction residual, double the average and sum over rows. The center weight is at most $`m^{1100}`$, giving (7).

## Transfer without a dimension factor on the previous error

All expectations here are still just over the current layer. Let $q$ be the target with its positive displacement. Define **unweighted** quantities

```math
 E_+=\mathbb E(\|X_+\|^2-q)^2,\quad U_+=\mathbb E\|X_+\|^2,\quad
 E_0=\mathbb E\|X_0\|^4,\quad t=\sigma b_*.
```

Then $`(U_+-q)^2\le E_+`$ and $`L_+^2\le32m^{2200}E_0+2t^2`$ by (7). Pointwise Cauchy–Schwarz with $`S(y_+)+m^{-1000}I`$ gives

```math
 \|V_+\|^2\le w_{y_+}\mathrm{tr}\big(D(S(y_+)+m^{-1000}I)D^*\big)
 \le w_{y_+}(2U_++2L_++t).
```

Indeed the trace without the ridge and with the true covariance is $`\mathbb E\|V_+\|^2`$, bounded by $`2U_++2L_+`$ since $`w\ge1`$. The ridge and moment approximation cost at most $t$ by $`\|D\|_{\rm HS}^2\le m^{282}b_*`$.

For nonnegative $a,b,q$ one has
```math
 (a^2-q)^2\le 2(b^2-q)^2+8(a^2+q)(a-b)^2.
```

Project $b$ onto the interval joining $a$ and $`\sqrt q`$, which only reduces the right side, then factor the difference of squares. With $`a=\|V_+\|`$, $`b=\|X_+\|`$ this costs $`2E_++8(2U_++2L_++t+q)L_+`$ in expectation. Only the residual needs a weight.

Moving from $`V_+`$ to $V$ changes the fourth and second moments by at most

```math
 (h m^{200}+2m^{-500000})
   (\|D\|_{\rm HS}^4+2q\|D\|_{\rm HS}^2)
 \le t^2+qt
```

in the expression for squared discrepancy. This uses $`D\otimes D`$ on the fourth moment of the **same** sample. Thus

```math
 \begin{aligned}
 \mathbb E(\|V\|^2-q)^2
 &\le2E_++8(2U_++2L_++t+q)L_++t^2+qt\\[0pt]
 &\le2000\left(E_++m^{2210}E_0+m^{-50} b_*^2+m^{-10}q^2\right).
 \end{aligned}
 \qquad (8)
```

The last step is [Residual.lean, transfer](Residual.lean) with Young parameter $`m^{10}`$ and $`Z=m^{2200}E_0`$. Bound the product of $`U_+-q`$ with $`L_+`$ by their squared terms, then pair $q$ with $`L_+`$ and $t$ at that parameter. The small additive term is proportional to $`q^2`$. This matters when another center is present.

## Charging the number of remaining centers

In each unprocessed layer use a pin, $`B_x/s`$ with zero target input, or $`B_{y_+}/s`$ with target input $u$. In each processed layer use $`A'(0)J(x)B_x`$ with target input $u$. Draw the randomness independently across layers. Write $Y$ for $`\mathcal L`$ on these columns and take the maximum

```math
 a_j=\max m^{3000c}\,\mathbb E(\|Y\|^2-q)^2
```

over those configurations with the first $j$ layers processed and $c$ center tests among the rest. The choice of $G$ and the complete representative bases is fixed. By multilinearity the initial scaling of $Y$ is $`s^{-l}`$, so (3) implies $`a_0\le m^{-12}`$.

For a configuration after the next replacement let $c$ count its remaining centers. Integrate (8) in the other columns and multiply by $`m^{3000c}`$.

* The first term costs at most $`a_j`$. The center term costs at most $`m^{2210-3000} a_j`$ because testing the current layer at its center increases the earlier center count by one.
* With $`e_i`$ a pin, $`b_*^2\le r\sum_i\|P e_i\|^4`$. Its expectation after scaling is at most $`2r^2(a_j+1)`$. To see this subtract and add the squared-norm target of that pin. Its square after scaling is at most one, since any other center forces it to zero. Consequently the third term costs at most $`m^{-10}(a_j+1)`$.
* The last term costs at most $`m^{-10}`$ by the same zero-target property.

With [Residual.lean, iteration](Residual.lean), these bounds yield

```math
 a_{j+1}\le6000(a_j+m^{-10}),\qquad a_k\le m^{-8}.
 \qquad (9)
```

The second bound follows by summing the geometric recurrence and (1). The preceding displacement error has a **constant** multiplier per layer, while the large center coefficient is paid out of the initial suppression of each center. Merely bounding configurations with any center by one common error would lose this property.

## Rank contradiction

Preassign one center sample in each processed layer for all directions. The expected sum of squared errors on $`\mathcal U^k`$ is at most $`36^k m^{-8}`$. Thus some fixed tuple yields a real multilinear map $p$ into $`\mathbb C^d`$ with absolute squared-norm errors at most $`\delta=2^{-10k}`$ on this set.

For completeness, the last step needs only exponentially small precision. Realify the output. For each flag word $`\omega`$, take the coefficient $`u_\omega`$ on the coordinate tuple using all hidden internal bits zero. For each flag word $`\nu`$, take $`v_\nu`$ using all hidden internal bits one. Endpoints are zero for both. At every layer the two coordinates differ. In the quadratic at that input apply

```math
 2f((e_i+e_j)/\sqrt2)-f(e_i)-f(e_j)
```

for the corresponding two distinct coordinates. Applying this extraction in all layers to the squared-norm error costs at most $`4^k\delta`$. On (2) the extracted coefficient is $`2\,\mathbf1_{\omega=\nu}`$. Only the two unswitched ordered choices are compatible hidden paths, and their flags must agree. In the candidate they give $`2\langle u_\omega,v_\nu\rangle`$. Any switching makes both mixed paths incompatible at some internal boundary. Each such coefficient vector has squared norm at most $`\delta`$ by the coordinate tests, so all switched products cost at most $`2^k\delta`$ together.

The cross Gram table differs entrywise from identity by at most $`(4^k+2^k)\delta/2`$, giving strict diagonal dominance. Its rank is therefore $`2^k`$, but its vectors have real dimension at most $`2d=2^{k-1}`$. This proves the claim.

## Checks and scope

The proof uses the earlier harmonic smoothing and regression idea. It changes the test, the interpolation hypotheses, the scalar error calculation, the induction and the final precision. There is no claim here about the original mean-error block at this new precision. The separate stationary experiment must enforce (3) pointwise.

[Residual.lean](Residual.lean) checks the second inequality of (8) and the scalar step in (9) with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Run `lake env lean --trust=0 -DwarningAsError=true` on its absolute path in the matching environment. Both `#print axioms` results list only `propext`, `Classical.choice` and `Quot.sound`. The moment estimates, functional identities, applicability of these inequalities and the remaining arguments are by hand.
