# Logarithmic ordinary cut ranks can force superpolynomial quantum memory

RANK · `i20-rank-log` · 20 December 2026 · start `81534c225` · [representative upper bound](i20-rank-realization-cost.md) · [earlier positive-map obstruction](i20-rank-stationary.md) · [spacing](i20-rank-spacing.md)

## Claim and model

For infinitely many horizons $N$ there are binary laws with **exact ordinary rank $`O(\log N)`$ at every full prefix cut** such that every quantum generator of dimension at most

```math
2^{c(\log_2 N)^{6/5}}
```

has whole-word TV error tending to one, for an absolute $`c\gt0`$. The lower bound includes classical generators with that many labels. It applies to arbitrary time- and horizon-dependent completely positive instruments, any initial state, arbitrary local discarded environments, and all persistent classical control charged as part of the dimension. The generator has no external persistent seed or readback of outputs. The target may depend on the horizon. Padding by deterministic zeros preserves the lower bound.

The proof uses many independent copies of a rotation experiment. A simulator that is accurate on one copy must transfer its memory through many independent random rotations. At some step it loses very little relative entropy. We turn that small loss into an approximate relation between **linear spaces of matrix-valued functions** on the sphere. High spherical harmonics then require a large memory space. The last binary measurement, even after arbitrary later rotations, excludes low-degree amplitudes by a fixed nonnegative quartic that is not a sum of squares.

## The binary law and an auxiliary continuous experiment

For large integer $n$ put

```math
p=n^5,\qquad T=2^{3p},\qquad b=10p,\qquad J=2^{4p}.
```

Take $J$ independent copies. Within one copy start at the first unit vector in $`\mathbb R^n`$. Output encodings of $`T+1`$ independent rotations $`g_0,\ldots,g_T`$, then one terminal bit. After the rotations the current unit vector is $`x=g_T\cdots g_0 e_1`$. The final probability of one is

```math
f(x)=\tfrac14 F((x_1,x_2,x_3),(x_4,x_5,x_6)),\qquad
F(u,v)=\sum_{i=1}^3(u_i^2+u_{i-1}^2)v_i^2-2\sum_{i\lt j}u_i u_j v_i v_j ,
```

with cyclic subscripts. This is [the earlier Choi form](i20-rank.md). For clarity write its matrix in $v$ as diagonal $`2u_i^2+u_{i-1}^2`$ minus $`uu^\top`$. For positive $`a_i=u_i^2`$ the criterion $`\sum_i a_i/(2a_i+a_{i-1})\le1`$ follows by clearing denominators and AM–GM on the three cyclic terms of type $`a_i^2a_j`$ whose product is $`(a_1a_2a_3)^3`$. Continuity gives all cases. On a unit vector the diagonal representation gives $`0\le f\le1`$. Its Lipschitz constant on the unit ball is absolute.

### Angles and rank

Use Haar probability on $`SO(n)`$. One can sample it by first choosing the first column uniformly on the sphere, then choosing an independent Haar rotation in its orthogonal complement in a chosen frame. This is invariant under left multiplication, by conditional invariance under the stabilizer. Recursing uses $`n(n-1)/2`$ plane rotations in a fixed order. Indeed a uniform unit vector in dimension $k$ is given in spherical coordinates by successive adjacent plane rotations from the first axis, with independent polar angles having densities proportional to $`\sin^j\theta`$ on $`[0,\pi]`$ for $`j=k-2,\ldots,1`$, followed by a uniform azimuth on $`[0,2\pi)`$. The surface element follows by slicing at the first polar angle, where the remaining sphere scales by $`\sin\theta`$. The same product of plane rotations gives the required frame.

For the **finite target**, bin every angle into $`2^b`$ equal intervals, emit the binary index in $b$ sites with its exact probability mass, and use the midpoint rotation. Thus

```math
N=J\big((T+1)bn(n-1)/2+1\big),\qquad \log_2 N=7p+O(\log n).
```

At complete angle boundaries ordinary rank is at most $`1+n^4`$, by tracking a scalar and $`x^{\otimes4}`$. The accumulated density of the observed bins multiplies both. The terminal bit or its complement is linear on these coordinates. At a cut inside an angle, each matrix entry updating them is a trigonometric polynomial of degree at most four times the bin mass. Integrating the finite Fourier expansion of $`\sin^j`$ over an interval centered at the midpoint shows the latter is a trigonometric polynomial of degree at most $n$ in that midpoint. The midpoint is a sum of a prefix-dependent and a suffix-dependent angle, with a constant. Each Fourier term thus factors across the split. Expanding the incoming coordinate and frequency gives rank at most $`(1+n^4)(2n+9)`$. Complex and real ordinary ranks agree for a real matrix. Independent copies have product cuts at their boundaries and do not increase the interior ranks.

### Jitter for the proof

For analysis only, refine each observed index by independently drawing an angle inside its bin according to the original conditional law. This is a common stochastic postprocessing of target and simulator and cannot increase TV. The refined target rotations now have exactly Haar distribution. Replacing the midpoint terminal probability by the probability computed from these true rotations changes TV by at most

```math
O((T+1)n^2 2^{-b})=o(2^{-p})
```

by telescoping the operator norm differences of the factors and using the Lipschitz bound. The replacement defines the ideal continuous experiment. No continuous random input has been supplied to the simulator.

Suppose a simulator of dimension $`d\le 2^{np/20000}`$ has TV at most $`2^{-p}`$ on one finite copy. Its refined law is within $`\epsilon=2^{1-p}`$ of the ideal experiment for large $n$. We derive a contradiction. The initial state of the simulator throughout this argument is arbitrary.

## Linear recovery of complex half-powers

Here is the entropy estimate we need. The use of interpolation for recovery is related to [Junge et al., Theorem 2.1 and Section 3](https://arxiv.org/pdf/1509.07127#page=7). We give the argument for the specific linear maps and common parameter used here.

Use positive semidefinite matrices with unnormalized trace and

```math
D(R\Vert S)=\mathrm{Tr}\,R(\log R-\log S)
```

when $`\mathrm{supp}(R)\subseteq\mathrm{supp}(S)`$. Powers including imaginary powers act by zero on kernels. Use the same convention for logs inside traces. The trace can also include integration of a matrix field over a probability space or summation over finitely many classical outcomes. Use the Hilbert–Schmidt norm with this trace.

Consider either of the following reductions from a larger system to a smaller system, writing the reduced quantities as $`R_0,S_0`$.

1. Partial trace over an environment, with inclusion $`\iota(H)=H\otimes I`$ in the other direction.
2. Integration of a matrix field over a classical variable, with inclusion as a constant field. We only need bounded fields with $S$ taking finitely many values.

The inclusion is multiplicative, respects adjoints and is trace-dual to the reduction. The smaller system is finite dimensional. For $`z=1/2+iu`$ define the linear map

```math
V_z H=S^z\iota(S_0^{-z}H).
```

This is a contraction, isometric on matrices with range in the support of $`S_0`$, by taking the squared norm and reducing $S$. With the probability measure $`d\nu(u)=(\pi/2)\,\mathrm{sech}^2(\pi u)\,du`$, we claim

```math
\int \|R^z-V_z R_0^z\|_2^2\,d\nu(u)
\le D(R\Vert S)-D(R_0\Vert S_0). \qquad (1)
```

To prove it, on the strip $`0\le\Re z\le1/2`$ form

```math
\Phi(z)=\mathrm{Tr}\, R^{1-z} S^z\iota(S_0^{-z} R_0^z).
```

The function is bounded and continuous there, analytic inside. In the field case this follows by dominated integration. The factors involving the prior have bounded inverse powers on their supports, and the real part of the exponent on $R$ is at least one half. For this lemma $`R_0`$ is a fixed finite matrix. The support conditions imply $`R=R\,\iota(\mathrm{supp}\,R_0)`$ by positivity and zero trace on the complementary projection. Thus $`\Phi(0)=\mathrm{Tr}\,R`$ and

```math
-\Phi'(0)=D(R\Vert S)-D(R_0\Vert S_0)
```

by the product rule and trace duality. The derivative is justified also for bounded fields since $`s^{1/2}|\log s|`$ is bounded near zero.

On the left edge $`|\Phi|\le\mathrm{Tr}\,R`$ by contraction of the imaginary powers. On the right edge $\Phi$ is the Hilbert–Schmidt inner product of $`R^z`$ and $`V_z R_0^z`$, each of squared norm $`\mathrm{Tr}\,R`$. Hence $`H(z)=\mathrm{Tr}\,R-\Re\Phi(z)`$ is bounded nonnegative harmonic on the strip, by the bounded-strip maximum principle. For $`0\lt x\lt 1/2`$ the right-edge contribution in the Poisson formula gives

```math
H(x)\ge\int_{\mathbb R}
\frac{\sin(2\pi x)}{\cosh(2\pi u)+\cos(2\pi x)}
H(1/2+iu)\,du .
```

Indeed map the strip to the upper half-plane by $`e^{2\pi i z}`$ and substitute the negative real boundary coordinate $`-e^{-2\pi u}`$. The two endpoints have zero harmonic measure for bounded functions. Divide by $x$ and use Fatou at zero. The limiting density is $`\pi\,\mathrm{sech}^2(\pi u)`$, while $`H(1/2+iu)`$ is half the squared distance in (1). This proves (1), including monotonicity, without a minimum eigenvalue parameter.

For a finite completely positive trace preserving channel use a Stinespring isometry $U$ followed by partial trace, applying (1) to $`URU^*,USU^*`$. The Hilbert–Schmidt map $`\mathcal U H=UHU^*`$ is itself isometric. Applying $`V_z^*`$ to the difference in (1) shows that the **output** power can also be approximated from the input power by the contraction $`V_z^*\mathcal U`$ with the very same error bound. For a channel reporting a finite classical index, project this output to its diagonal blocks, still contractively. The maps depend on the channel and prior, never on $R$.

## A step with small loss

After $`g_0,\ldots,g_j`$ have been observed in the refined simulation, keep the analytical coordinate $`x=g_j\cdots g_0 e_1`$. Let $`R_j(x)`$ be the **unnormalized** simulator memory density relative to uniform sphere probability $dx$. In particular $`\mathrm{Tr}\,R_j(x)`$ is the simulated density of $x$, which need not be constant. Let

```math
S_j=\int R_j(x)\,dx,\qquad
I_j=\int D(R_j(x)\Vert S_j)\,dx .
```

These are bounded fields for each finite horizon. Initially $`g_0`$ has a density bounded by the reciprocal of the smallest bin probability for the full rotation, so the same is true after passing to $x$. The bound is finite and the subsequent updates below preserve boundedness. Support inclusion holds almost everywhere by positivity. The integral $`I_j`$ is nonnegative by (1) for integration over $x$, with constant prior $`S_j`$. Moreover

```math
I_0\le \log d + O(n^3 b).
```

Indeed $`-\mathrm{Tr}\,S_0\log S_0\le\log d`$ and the log density bound controls the other term. On the middle half of any polar bin the sine is at least $`2^{-b}`$ up to an absolute constant, so the negative log of the minimum full rotation mass is $`O(n^3b)`$ by multiplying the angle bounds.

Fix $`j\lt T`$ and write $`R=R_j,S=S_j,R'=R_{j+1},S'=S_{j+1}`$. The instruments for the next rotation define a finite channel with completely positive outcome maps $`\mathcal C_i`$ for full rotation bins $i$. Let $`w_i`$ be their Haar masses. Up to Haar-null parameter boundaries the spherical coordinate construction labels almost every rotation uniquely. With $dg$ Haar probability set

```math
A_g(x)=\mathcal C_i(R(x))/w_i,\qquad B_g=\mathcal C_i(S)/w_i
\quad(g\text{ in bin }i).
```

The shifted state and its mean are

```math
R'(y)=\int A_g(g^{-1}y)\,dg,\qquad S'=\int B_g\,dg .
```

These identities hold because jitter given a bin is independent of the simulator memory and past. They do not assume that the bin probabilities under the simulator equal their Haar values.

Insert $`I_*=\iint D(A_g(x)\Vert B_g)\,dx\,dg`$ between $`I_j`$ and $`I_{j+1}`$. The difference $`I_j-I_*`$ is the integrated channel loss in (1), since scaling both arguments by $`1/w_i`$ multiplies $D$ by the same factor. The difference $`I_*-I_{j+1}`$ is the integrated loss in (1) for erasing $g$ **after** changing $x$ to $`y=gx`$. This uses invariance of $dx$ for each $g$ and a prior $`B_g`$ independent of $y$. Both losses are nonnegative. Some $j$ therefore has

```math
I_j-I_{j+1}\le (\log d+O(n^3b))/T .
```

For this step apply the two estimates in (1) with a common $u$ chosen by averaging the sum of their errors. The forward channel approximation gives maps $`L_g`$ by taking block $i$ of the finite contraction and multiplying by $`w_i^{-z}`$. Squaring norms against $dg$ cancels this scaling. The second reduction gives

```math
C_g H=B_g^z(S')^{-z} H,\qquad
\int C_g^* C_g\,dg=\Pi ,
```

where $\Pi$ projects matrices onto those with range in the support of $S'$. Thus for $`F(x)=R(x)^z`$, $`F'(y)=R'(y)^z`$ and $`Z_g(x)=A_g(x)^z`$ we have

```math
\iint\left(\|Z_g(x)-L_g F(x)\|_2^2+
\|Z_g(x)-C_g F'(gx)\|_2^2\right)\,dx\,dg
\le \Delta=O\big((\log d+n^3b)/T\big). \qquad (2)
```

Here one may use twice the mean to choose an actual $u$. Both $F$ and $F'$ have integrated squared norm one. No comparison of eigenvectors at neighboring steps is required.

## Large harmonics cannot survive the rotation

Let $`L=\lfloor 2^{p/1000}\rfloor`$, and write $P$ for orthogonal projection in sphere $`L^2`$ onto harmonics of degrees above $L$, acting entrywise. Their least representation dimension is

```math
H_L=\binom{n+L}{n-1}-\binom{n+L-2}{n-1}
\ge \binom{n+L-1}{n-2}\ge 2^{np/2000}
```

for large $n$. Here we use the dimensions at degree $`L+1`$. The spaces of spherical harmonics of each degree are irreducible under $`SO(n)`$ and mutually inequivalent by their strictly increasing dimensions for $`n\ge3`$. See [Dai and Xu, Corollary 1.4](https://arxiv.org/pdf/1304.2585#page=3) and [Theorem 7.2](https://arxiv.org/pdf/1304.2585#page=18). To spell out the complex version, a commuting orthogonal projection on a single degree sends the reproducing vector at a pole to a vector fixed by the pole stabilizer. That space is one-dimensional also over the complex numbers. Indeed an invariant homogeneous polynomial depends only on the pole coordinate and the squared perpendicular length, and the Laplace equation determines the coefficients successively from the leading pole power. The nonzero reproducing vector belongs to this line. Transitivity gives the same scalar at every pole, and the reproducing vectors span. The orthogonal sum is dense by polynomial approximation and harmonic decomposition.

For any complex subspace $V$ of dimension at most $`d^2`$ among these high harmonics and scalar function $h$ there,

```math
\int\|\Pi_V h(g\,\cdot)\|_{L^2}^2\,dg\le (d^2/H_L)\|h\|_{L^2}^2 .
```

Indeed average the rotated orthogonal projector. The positive average has trace at most $`d^2`$, commutes with rotations, and is scalar on each degree. This also follows on finite harmonic sums by Schur orthogonality and then by density.

Take $V$ spanned by the entries of $PF$. Set $`\gamma=2^{-p}`$. Call $g$ bad if $`\|C_g\|_{\rm op}^2\gt d^2/\gamma`$ for the Hilbert–Schmidt matrix spaces. The Haar mass of bad rotations is at most $\gamma$ by the trace of the integrated projection $\Pi$. More importantly,

```math
\int_{\rm bad}\!\int\|Z_g(x)\|_2^2\,dx\,dg\le\gamma+\epsilon .
```

The inner integral is exactly the simulated marginal density of the rotation. Its TV from Haar is at most $\epsilon$. Thus even a simulator using rare high-weight outcomes is covered.

Let $`Y_g(x)=C_g(PF')(gx)`$. On bad rotations (2) and contraction of $P$ bound the integrated squared norm of $`Y_g`$ by $`2\Delta+2(\gamma+\epsilon)`$. On good rotations the component orthogonal to $V$ in the $x$ variable costs at most $`2\Delta`$ in integrated squared norm, by comparing $`Y_g`$ with $`L_g(PF)`$ in (2). The component in $V$ costs at most $`d^4/(\gamma H_L)`$ since $`C_g`$ commutes with projection in the function variable and the rotation estimate applies entry by entry. Finally $`PF'`$ is still in the range of $\Pi$ pointwise, so

```math
\|PF'\|_{L^2}^2=\int\|Y_g\|_{L^2}^2\,dg
\le4\Delta+2(\gamma+\epsilon)+\frac{d^4}{\gamma H_L}
=O(2^{-p}). \qquad (3)
```

All rotation averages here are with Haar measure. Only the mass comparison on the discarded set uses the competitor's probabilities.

## Every later instrument sequence gives a sum of squares test

Use $y$ for the current sphere point after this step and $h$ for the list of all remaining refined rotations, with product Haar reference $dh$. Let $`k_h`$ be their ordered product, the identity if the list is empty. The remaining simulator defines a POVM density $`E_{h,a}`$ for this list and terminal bit $`a\in\{0,1\}`$ on the current memory. Indeed compose all remaining outcome maps, apply the adjoint to the identity, and divide by the product of the corresponding bin masses. Then $`\sum_a\int E_{h,a}\,dh=I`$.

The joint density of $`(y,h,1)`$ is

```math
\mathrm{Tr}\,E_{h,1}R'(y)=\|E_{h,1}^{1/2}F'(y)\|_2^2
```

because $`F'(F')^*=R'`$. The ideal density is $`f(k_hy)`$ since the ideal current point is uniform and future rotations are independent Haar. The absolute integral discrepancy is at most $`2\epsilon`$ by postprocessing the observed word and its jitter.

Put $`Q=(I-P)F'`$. Replacing $F'$ by $Q$ costs at most $`2\|PF'\|_{L^2}`$ in integrated absolute error. In fact the map from a matrix field $Y$ to the family $`E_{h,a}^{1/2}Y(y)`$ preserves the integrated squared norm by POVM completeness. Use Cauchy–Schwarz on the difference and sum of the two pointwise norms and $`\|Q\|_{L^2}\le1`$. Thus for some fixed $h$ the nonnegative function

```math
y\longmapsto\|E_{h,1}^{1/2}Q(y)\|_2^2
```

approximates $`f(k_hy)`$ to absolute integral error $`O(2^{-p/2})`$ on the sphere. Rotate coordinates by $`k_h`$. Each entry of $Q$ is a spherical restriction of a polynomial of degree at most $L$. Separating real and imaginary parts produces a sum of squares of real polynomials of degree at most $L$ approximating $f$ itself. The choice of $h$ uses the integrated approximation. No lower bound on the probability of a particular future word is needed.

## A dimension-uniform obstruction on six coordinates

We show that for all sufficiently large $n,L$ any such sum of squares has absolute integral error greater than $`n^{-2}L^{-100}`$. This contradicts the last estimate at our choice of $L$. The argument uses the same local obstruction as [the finite Choi test](i20-rank-growth.md), now applied to polynomial amplitudes in a fixed number of coordinates.

First, $F$ cannot be a sum of squares of real polynomials of degree at most two. Evaluating at $`(u,0)`$ and $`(0,v)`$ forces every summand before squaring to be bilinear. Write the vector of such polynomials with vector coefficients for $`u_i v_j`$. A coefficient has squared norm equal to the coefficient of $`u_i^2 v_j^2`$ in $F$. Thus only diagonal and one directed cycle of off-diagonal coefficients can occur. The diagonal vectors have norm one and each two have inner product minus one by comparing $`u_i u_j v_i v_j`$, since the two opposite off-diagonal coefficients cannot both occur. The sum of the three diagonal vectors would have squared norm minus three.

Moreover this obstruction holds under uniform approximation on $`[-1,1]^6`$ by such quadratic squares, with any number of summands. If the squared norms are uniformly bounded, the vector coefficients are bounded by interpolation on a fixed grid. Their Gram matrices have fixed size and a subsequence converges to a PSD Gram matrix, which would give an exact representation.

Suppose the sphere error were at most $`n^{-2} L^{-100}`$. Set $`a=1/(4\sqrt n)`$ and write the first six coordinates as $`a t`$. The marginal density of $t$ on $`[-1,1]^6`$ is bounded below by an absolute positive constant for large $n$. Indeed by slicing the sphere it is

```math
a^6\frac{\Gamma(n/2)}{\pi^3\Gamma((n-6)/2)}
(1-a^2\|t\|^2)^{(n-8)/2}.
```

The gamma ratio is a product of three consecutive terms of order $n$. Given $t$, the remaining coordinates are $`\sqrt{1-a^2\|t\|^2}\,\omega`$ with uniform unit direction $\omega$. Average the proposed squares over $\omega$ and rescale by $`4/a^4`$. The resulting polynomial is

```math
G(t)=\|A(t)\|^2+(1-a^2\|t\|^2)\|B(t)\|^2 .
```

Indeed even powers of the radial factor are polynomial and odd powers leave one radial factor. Their cross terms integrate to zero by symmetry. The coefficient vectors may be viewed in a Hilbert space of functions of $\omega$, or in the finite span of those coefficients. The degrees of $A,B$ are at most $L$ and $`L-1`$ respectively. By homogeneity and the density bound, the cube integral of $`|G-F|`$ is $`O(L^{-100})`$ with absolute constants.

On the fixed cube, a polynomial of degree at most $`2L`$ has supremum at most $`C L^{12}`$ times its absolute integral. Apply the univariate Markov inequality in each coordinate. Within a one-sided box of side $`c/L^2`$ at a maximizer of absolute value the polynomial retains at least half its maximum magnitude. Thus $`\|G-F\|_\infty=O(L^{-88})`$. The two vector polynomials are uniformly bounded since the radial weight is bounded away from zero. Iterated Markov inequalities tested against unit vectors bound their derivatives of order at most three by $`O(L^6)`$. The same holds for

```math
Z(t)=\big(A(t),\sqrt{1-a^2\|t\|^2}\,B(t)\big),
```

since derivatives of the scalar factor are bounded independently of $n$.

Let $U$ be the second-order Taylor polynomial of $Z$ at zero. Take $`s=L^{-8}`$ and $`z\in[-1,1]^6`$. Uniformly there,

```math
\left\|\frac{Z(sz)-U(sz)}{s^2}\right\|=O(L^6s)=o(1),
\qquad
\frac{\|Z(sz)\|^2}{s^4}=F(z)+O(L^{-88}s^{-4}) .
```

The scaled vector norms stay bounded, so the squared norm of $`U(sz)/s^2`$ converges uniformly to $F$ on the cube. This contradicts the closed quadratic obstruction above. All constants in this argument use only the six coordinates. A bound exponential in the ambient dimension for every degree would not suffice here.

## Amplification

Consequently every instrument sequence of the stated dimension on one finite copy has TV greater than $`2^{-p}`$. Its affinity with the target is at most $`1-2^{-2p}/2`$ by Cauchy–Schwarz on the difference and sum of square roots. For each complete earlier history with positive probability under both laws, the simulator begins the next copy in some normalized memory state. The argument allowed every such state. The target starts an independent copy. Iterating the conditional affinity bound, with null histories contributing zero, gives

```math
1-\mathrm{TV}(P_N,Q_N)\le
(1-2^{-2p}/2)^J\le\exp(-2^{2p-1}).
```

This proves the claim for finite binary probability tables. In particular $`np=p^{6/5}`$ and the chosen rank bound is linear in $p$. The rotations were encoded by the output law itself. The argument never treats them as external queries.

## Rank allowance consequence

The estimates hold uniformly for **any integers $`p\ge n^5`$ with $n$ sufficiently large**. The full cut rank is at most $`C n^5`$ for an absolute $C$ regardless of $p$. The logarithm of the density bound is polynomial in $n,p$, the harmonic multiplicity estimate uses only $`\log n=o(p)`$ and sufficiently large $n$, and the cube estimate has absolute constants. In (3) the projection term is bounded by $`2^{p-3np/10000}`$, at most $`2^{-p}`$ for large $n$. The competing exponents in the last step are $`-p/2`$ for the upper error and $`-p/10-2\log_2 n`$ or larger for the base-two logarithm of the lower error.

Let $M$ be an arbitrary available binary horizon and $r_M$ an ordinary rank allowance. Take

```math
p=\lfloor(\log_2 M)/8\rfloor,\qquad
n=\left\lfloor\min(p,r_M/C)^{1/5}\right\rfloor .
```

Along any subsequence with $`r_M\to\infty`$ we have $`n\to\infty`$. The constructed length is at most $`2^{7p}\,\mathrm{poly}(p)\le M`$ eventually. Pad by zeros. A candidate for the padded law restricts to a candidate of no greater TV on the original copy sequence, and padding adds no rank. Thus at any fixed TV strictly below one the required log dimension in the worst case is at least

```math
\Omega\big(\log M\cdot\min(r_M,\log M)^{1/5}\big)
```

along such a subsequence. Consequently **bounded ordinary rank is necessary and sufficient for a uniform polynomial memory guarantee** for arbitrary horizon-dependent laws specified only by a full-cut rank ceiling. Sufficiency follows from [the representative bound](i20-rank-realization-cost.md), which permits a classical generator. Its logarithmic width is $`O(r_M\log(Mr_M))`$ at fixed TV. The quantitative exponents are not matched.

This is a worst-case assertion. A given law of growing cut rank can certainly have a small generator. [The earlier stationary result](i20-rank-stationary.md) separates bounded memory at fixed rank. Its conclusion does not by itself exclude a polynomial. [The allowance-spacing theorem](i20-rank-spacing.md) fixed the rank and varied the TV fit errors. Here every fit can be taken exact and the constructed family need not be consistent between horizons. No polynomial-time learning, stationary strengthening or priority is claimed.

## Verification status

The proof above is handwritten. The main claims requiring independent checks are (1) with singular states, (2) with the simulator-generated rotation marginal, (3) for a varying family of recovery maps, and the cube approximation lower bound. No independent validation is assumed.

### Local checks

[Lean](i20-rank-log.lean) proves the algebraic isometry identity given trace duality and the support-power relations, the small-loss step from endpoint bounds, the determinant identity with cyclic excess $`a^2b+b^2c+c^2a-3abc`$, and the incompatible diagonal Gram entries (`RankLog.recovery`, `step`, `determinant`, `obstruction`). The first reports `propext` and the others `propext`, `Classical.choice`, `Quot.sound`. The trace analytic argument, harmonic bounds, Taylor estimates and full construction are not formalized.

[Python](i20-rank-log.py) checks the strip identity and numerical integration on complex matrices including singular priors and reductions. The mean integrated errors for prior ranks three and six were about 0.2910 and 0.4483, below the respective entropy drops 0.3451 and 0.5833. A three-outcome instrument with a nonuniform simulated rotation marginal on a finite cyclic coordinate gave information levels 0.409691, 0.304332 and 0.113161, with integrated recovery errors 0.071467 and 0.144135. The checks also split a 12-bit angle density times a quartic mode at its middle and test the exponent comparisons by integer arithmetic. These are diagnostics on small instances and parameters. They do not simulate the asymptotic horizon or prove the analytic estimates.

```sh
python3.13 -B metrics/information-dec20/i20-rank-log.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-log.lean)
```
