# An unknown quadratic null hides the square-root three-spin signal

VALUE · `j20-value-spin-composite-test` · 21 December 2026 UTC · start `9f9a14e15`. Candidate proof by hand. Independent verification and priority open.

## Decision

Use the [whole-word experiment](j20-value-spin-detection.md) at `b363cfcc9`. Write $U$ for fair signs in dimension $n$. Take $`0\lt\beta\le1/16`$ fixed and known. Draw independent standard Gaussians $`G_e`$ once for unordered distinct triples, then draw $t$ independent full words with density relative to $U$ proportional to

```math
 \exp\left(\frac{\beta}{n}\sum_e G_e x_e\right),\qquad x_e=\prod_{i\in e}x_i .
```

Call the disorder-averaged record law $`Q_t`$. Under the null, draw $t$ independent full words from any **one fixed unknown** visible Gibbs law $q$ whose log is quadratic with arbitrary fields and pair interactions. Charge words only. Permit arbitrary computation and randomization. Use worst null error and disorder-averaged alternative error.

**For every fixed $`c\gt0`$ and $`t=\lfloor c\sqrt n\rfloor`$,**

```math
 \inf_{\pi}\ \mathrm{TV}\left(Q_t,\int q^{\otimes t}\,d\pi(q)\right)\longrightarrow0. \qquad (1)
```

The prior ranges over positive quadratic laws. Thus the minimax maximum error tends to $`1/2`$ and the count for both errors at most $`1/3`$ is $`\omega(\sqrt n)`$. The [simple fair null](j20-value-spin-detection.md) needs order $`\sqrt n`$. The result persists on conditioning disorder on the typical exponential representation lower bound of [DEPEND](j20-depend-random-three-spin.md), [checked](j20-check-random-three-spin.md) at `e23c99a5c`, by contraction of TV. It separates two decisions about the very same expensive laws. Even a null prior matching the record experiment leaves the quenched representation lower bound intact.

I had predicted robustness via screening first and second moments, with hidden fields and unknown pair correlations the adverse test. The construction below falsifies the prediction. A single visible linear equality can impose many modular conditions simultaneously. Each one restricts a projection to two levels with fair first and second moments and growing skewness. Near-fixed lengths of the random directions produce the linear correction in the cubic overlap. Counting just the cubic term without that correction gives a different experiment. The use of arbitrary parameter size matters.

### Plan and input from the simple test

Use $s$ for a prefix length, $X$ for its matrix of sign **rows**, $`R=XX^{\mathsf T}/n-I_s`$ and $`r_{ab}=R_{ab}`$ off the diagonal. Put

```math
 S_s=\frac{\beta^2 n}{6}\sum_{a\lt b\le s}
 \left(r_{ab}^3-\frac{3-2/n}{n}r_{ab}\right),\qquad
 I=\frac{c^2\beta^4}{12},\qquad V=\frac12+\frac{\beta^4}{12}.
```

Under independent fair rows, $`S_s`$ is a martingale with bounded terminal second moment and $`S_t\Rightarrow N(0,I)`$. The likelihood of $`Q_t`$ differs from $`\exp(S_t-I/2)`$ by a term tending to zero **in fair probability**, by [the simple test (4)–(7)](j20-value-spin-detection.md). Indeed first clip, then let the clip increase using tightness. Its mean is one and the limiting lognormal has mean one, so the likelihood is uniformly integrable. The unbounded exponential approximation itself need not have controlled mean.

We construct random nonnegative weights $W(x)$ and $`Z=\mathbb E_U W`$. When $`Z\gt0`$, the normalized law is a quadratic limit. Write $`L_s(X)=\mathbb E\prod_{a\le s}W(X_a)`$, averaging the parameters. We will prove

```math
 \log L_s=S_s+\frac{s^2}{4n}+o_{\Pr}(1)
 \ \text{uniformly on fair prefixes},\qquad
 \sqrt n(Z-1)\Rightarrow N(0,V). \qquad (2)
```

To normalize, weight the parameter prior by $`Z^t`$ on a fixed central window. A stopping argument prevents a loss to exceptional records. Sending the window to infinity yields the factor $`\exp(-c^2 V/2)`$, canceling the extra term in (2) and leaving exactly the simple-test likelihood. No high moment bound on $Z$ is assumed.

## Construction

Put $`l=\log n`$, $`m=\lfloor n/(1000l)\rfloor`$, $`H^2=\beta^2 n/m`$. Use distinct odd primes $`p_j\in[n^6,2n^6]`$ for $`1\le j\le m`$, available by the prime number theorem. In each clause choose $`a_j`$ the nearest positive even integer to $`2p_j/(1+H^2)`$ and set

```math
 H_j^2=\frac{2p_j-a_j}{a_j},\qquad
 h_j=\frac1{a_j H_j},\qquad
 D_j\in\{-1/H_j,H_j\},\qquad \Pr(D_j=H_j)=\frac1{1+H_j^2}.
```

The integer levels before scaling by $`h_j`$ are $`-a_j,2p_j-a_j`$. The auxiliary **integration** variable $`D_j`$ has mean zero, variance one and third moment $`u_j=H_j-1/H_j`$. Uniformly $`H_j/H\to1`$ and $`\sum_j u_j^2\sim\beta^2 n`$. Write $`\phi`$ for standard normal density. A tilde over $O$ allows fixed powers of $l$. Constants can depend on $c$ and $`\beta`$.

Draw independent $`w_j=h_j A_j`$ with $`A_j\in\mathbb Z^n`$, restricted to even coordinate sum. Use weights

```math
 e^{-n\|w\|^2/2} B(\sqrt n(\|w\|^2-1)),\qquad
 B(z)=\left(\frac{\sin(l^4 z)}{l^4 z}\right)^8,\qquad B(0)=1 .
```

For one word take the factor $`F_j(x)`$ zero off the two levels of $`w_j\cdot x`$, and on level $d$ take

```math
 F_j(x)=\frac{\Pr(D_j=d)}{2h_j\phi(d)b_j}.
```

Here $`b_j`$ makes $`\mathbb E F_j(x)=1`$, independent of $x$ by sign symmetry. We show below that $`b_j=1+\widetilde O(n^{-1})`$.

Let $`P=\prod_j p_j`$. Choose $`b_i^*\in[0,P)`$ congruent to $`A_{ji}`$ modulo each $`p_j`$, and $`d^*\in[0,P)`$ congruent to $`-a_j`$. Conditionally draw an integer vector $z$ and form

```math
 h_0=n^{-8},\quad v=h_0(z+b^*/P),\quad
 \sum_i(b_i^*+P z_i)\equiv d^*\pmod 2 .
```

Use weights $`e^{-n\|v\|^2/2}`$ on this shifted parity grid. Put $`d_0=h_0 d^*/P`$ and

```math
 W(x)=\frac{\mathbf 1\{v\cdot x=d_0\}}{2h_0\phi(d_0)}
 \prod_j F_j(x) .\qquad (3)
```

The equality forces all the congruences. Since $`A_j\cdot x`$ is even and $`p_j`$ odd, it lies in $`-a_j+2p_j\mathbb Z`$. On that progression the product $`(A_j\cdot x+a_j)(A_j\cdot x+a_j-2p_j)`$ is nonnegative, zero exactly at the two specified levels. Penalize the squared equality violation first and these products second, each with coefficient tending to infinity in the exponent with negative sign, taking the equality limit first. Add affine fields interpolating the two finite log weights per clause. This realizes (3) after normalization as a limit on the same visible signs. There are no auxiliary spins. On a finite cube each finite-record law of such a limit can be approximated arbitrarily well with finite coefficients, also after mixing by finite approximation.

In particular $`0\le W\le e^{.02 n}`$ for all large $n$, since $`\log(1/h_j)\le6l+O(1)`$ eventually and the height cost in log per clause is at most $`H_j^2/2+O(1)`$. We will use this loose bound for exceptional records.

## Projection estimates

Here are details for passing from the integer laws to Gaussian densities, including the errors needed with a growing number of replicas. Call a matrix regular for the lattice calculation if

* the eigenvalues of $`I_s+R`$ lie in $`[1/2,3/2]`$, and
* whenever $`u\in(\mathbb R/\mathbb Z)^s`$ has some entry at distance at least $`1/(10s)`$ from the half-integers, some coordinate of $`X^{\mathsf T}u`$ is at distance at least $`n^{-2}`$ from the integers.

The second condition holds for every one-row matrix and any two nonparallel sign rows for large $n$, by adding and subtracting the two types of equations. For all $`s\le t`$, its failure has probability $`\exp(-\Omega(n))`$ even under iid words of largest atom at most $`2^{-n}e^{.03 n}`$. Indeed round $u$ to a mesh $`n^{-4}`$, retaining distances at most $`2n^{-2}`$ on the output and at least $`1/(11s)`$ on the chosen input coordinate. Conditional on the other rows each sign of the chosen row is uniquely determined if it exists. Union over $`\exp(O(t\log n))`$ choices.

**Gaussian replacement.** For a regular matrix, the joint probability of specified levels in a single clause is, up to absolute error $`O(e^{-n^2})`$, $`(2h_j)^s`$ times the corresponding joint density for the continuous radial law with the same weight. On the required levels of all clauses the lift equality probability is likewise $`(2h_0)^s`$ times the continuous Gaussian density at $`d_0\mathbf 1`$. In fact the integer targets $`(d^*-b^*\cdot X_a)/P`$ have the same parity as the required sum of $z$. Errors of this size remain negligible through the factors and level sums in (3), even with $m$ clauses and $t$ rows. The estimates hold with any fixed-degree coordinate monomial inserted into a density or probability, uniformly in the indices. We use the latter assertion for at most one row.

For detail, write $`B(z)=\mathbb E_\lambda e^{i\lambda z}`$ with $`\lambda`$ a sum of eight uniforms on $`[-l^4,l^4]`$. The continuous radial law is a complex weighted average of Gaussians with covariance $`(1+\delta)I_n/n`$, where

```math
 1+\delta=(1-2i\lambda/\sqrt n)^{-1},\qquad
 d\nu(\lambda)=
 \frac{e^{-i\lambda\sqrt n}(1-2i\lambda/\sqrt n)^{-n/2}\,d\Pr(\lambda)}
 {\mathbb E_\lambda e^{-i\lambda\sqrt n}(1-2i\lambda/\sqrt n)^{-n/2}} .
```

The denominator is of order $`l^{-4}`$. Indeed the numerator multiplier equals $`e^{-\lambda^2}(1+\widetilde O(n^{-1/2}))`$ uniformly. The density of $`\lambda`$ is $`l^{-4}g(\lambda/l^4)`$ with $g$ even, twice continuously differentiable and positive at zero by convolution. In particular $`\|\nu\|_{\rm TV}=O(1)`$ in total mass of absolute values, and with brackets denoting integration against $`\nu`$,

```math
 n[\delta^2]=-2+O(l^{-8}),\qquad
 n^2[\delta^4]=12+O(l^{-8}).\qquad (4)
```

These follow by replacing $g$ by its value at zero with quadratic error and integrating against $`e^{-\lambda^2}`$.

For each frequency first ignore the parity conditioning. Apply Fourier inversion for the integer projections on the unit torus. On a grid $`w=h(z+\xi)`$ the Gaussian transform at $`X^{\mathsf T}u`$ is the periodic sum over $`k\in\mathbb Z^n`$ of terms with absolute value at most

```math
 \exp\left(-\frac{\pi^2\|X^{\mathsf T}u-k\|^2}{n h^2}\right).
```

This follows by taking Fourier coefficients of the periodized shifted Gaussian, using $`\Re(1+\delta)\ge1/2`$ and dividing by its continuous grid integral. The shift contributes unit phases. Fixed powers insert polynomial factors by differentiation. The grid normalization differs from one by $`O(e^{-n^3})`$, and the parity restriction costs a factor two up to this accuracy by the same estimate at the all-half frequency. Outside the half-integer boxes of radius $`1/(10s)`$, the regularity condition gives negligible integral since $`h\le n^{-5}`$ and the squared residual is at least $`n^{-4}`$. For example retain half the exponent for this bound and bound the remaining product of one-dimensional sums by $`3^n`$. Inside a box an odd number of half shifts gives distance at least $`.4`$ in each coordinate. At each of the $`2^{s-1}`$ other boxes the phase of the unshifted integer projection target is one by common parity. Translation gives the same integral as at zero. Keep the central Gaussian there and extend it to the whole Euclidean space, using the eigenvalue bound for the tail. Inversion gives exactly $`h^s`$ times the continuous density at the shifted target per box. The projected event already fixes parity, giving the asserted factor after conditioning. This proves the replacement, including after radial averaging. With no rows the same calculation just compares grid moments to continuous ones.

For the lift the resulting multiplier relative to the one-point densities is

```math
 \det(I_s+R)^{-1/2}\exp(O(s h_0^2)).\qquad (5)
```

For a clause suppress $j$ and write $D$ for its two-point law. Before dividing by $`b^s`$, its multiplier is the bracket average of the ratio of Gaussian densities with covariance $`I_s+E=(1+\delta)(I_s+R)`$ to independent standard densities, averaged at independent copies of $D$. Denote this multiplier by $`A_s`$. Thus $`b=A_1+O(e^{-n^2/2})`$.

## Expansion on short records

We need uniform estimates under

```math
 s\le t,\qquad \max_{a\ne b}|r_{ab}|\le l^{10}/\sqrt n,\qquad
 \|R\|_{\rm op}\le n^{-1/4}l^{12}. \qquad (6)
```

Here and below bounds on $`A_s`$ use the continuous density expression. Put $`f(z)=\mathbb E e^{zD-z^2/2}`$ and $`\mu_k=f^{(k)}(0)`$. The first two derivatives vanish, $`\mu_3=u_j`$, $`\mu_4=O(l)`$, and each fixed derivative at zero is polylogarithmically bounded. Diagonalize $E$ in a real orthonormal basis, take a symmetric complex square root $T$, and let $Y$ be a standard real Gaussian vector of length $s$. Then

```math
 A_s=\left[\mathbb E_Y\prod_a f((TY)_a)\right].
```

Completing the Gaussian square gives the density ratio, including its determinant. To expand, replace $T$ by $`zT`$ and use the Taylor series in $z$.

**Uniform truncation.** The expectation before brackets is bounded by an absolute constant on $`|z|\le n^{.01}`$ for large $n$. We give the details since a termwise estimate with absolute values on every off-diagonal overlap can lose control at this length. For $`y=zTY`$ the map to $y$ has norm at most $`n^{-.11}`$ eventually. Put $`a_0=n^{-.09}`$. Use the real part of the analytic log of $f$ near zero with a smooth radial cutoff, equal to one in radius $`a_0`$, zero past $`2a_0`$, derivative $`O(1/a_0)`$. The sum $J$ of these cutoff logs is Lipschitz in $Y$ with constant

```math
 \widetilde O(\sqrt s\, n^{-.11}a_0^2)=o(1).
```

This uses the vanishing derivatives and $`|D|=O(\sqrt l)`$. Its mean is $`o(1)`$. To see this, expand the complex log through degree four. The cubic has zero mean, the fourth moment is $`3(z^2\delta)^2`$ per coordinate and the summed absolute fifth-order error is $`\widetilde O(s n^{-.55})`$. Removing the cutoff from these moments costs exponentially little by the Gaussian tail. Hence $`\mathbb E e^{2J}=O(1)`$. For instance, for independent standard vectors rotate from one to the other by angle $`\pi/2`$, apply Jensen to the integrated derivative, and condition on the rotated position. The velocity is independent standard normal, giving the centered exponential moment bound $`\exp(\pi^2 u^2\mathrm{Lip}(J)^2/8)`$ at argument $u$.

Globally $`|f(y_i)|\le e^{C l |y_i|^2}`$ by boundedness and centering of $D$. The absolute product is bounded by $`\exp(J+C' l\sum_{|y_i|\gt a_0}|y_i|^2)`$. The second exponential has bounded second moment. For any nonempty subset of $k$ large entries, pay $`\exp(-c_0 n^{.22} k a_0^2)`$ by exponential Markov and bound the remaining Gaussian square moment by $`\exp(O(k))`$, using real rank at most $`2k`$ and squared norm at most $`n^{-.22}`$ with $`c_0`$ small. Summation over subsets works since $`n^{.22}a_0^2=n^{.04}`$. Cauchy–Schwarz proves the assertion. Analyticity follows by the global quadratic bound. Cauchy's coefficient estimate now allows truncation at degree 600 at $`z=1`$ with error $`O(n^{-6})`$.

**Counting terms.** Pair the Gaussian factors in each Taylor coefficient. A choice of $v'$ distinct active row indices of degrees $`k_i\ge3`$ has multiplier $`\prod_i\mu_{k_i}/k_i!`$ times the sum of pairings with entry $`E_{ab}`$ on each pair, loops included. This identity follows also by expanding the Gaussian exponential generating function. With $e$ pairs the total absolute bound at fixed degrees is $`\widetilde O(n^{(v'-e)/2})`$. For terms involving the last row the bound gains $`n^{-1/2}`$ by fixing an index. Retain only $`e-v'\le2`$, at total error $`\widetilde O(n^{-3/2})`$. Since $`2e\ge3v'`$, the list after the constant consists of

* singletons, summing to $`s(b-1)`$ to this accuracy, with $`b-1=\mu_4[\delta^2]/8+\widetilde O(n^{-3/2})`$,
* two rows with degrees $`(3,3),(3,5),(5,3),(4,4)`$,
* three rows of degrees $`(3,3,4)`$ in any order, and four rows all of degree three.

For a pair with overlap $r$, the term of degrees $`(3,3)`$ is

```math
 C_j(r)=\frac{u_j^2}{36}
 \left(6[(1+\delta)^3]r^3+9[\delta^2(1+\delta)]r\right).\qquad (7)
```

For degrees $`(4,4)`$ the expression is

```math
 D_j^*(r)=\frac{\mu_4^2}{576}
 \left(9[\delta^4]+72[\delta^2(1+\delta)^2]r^2+
 24[(1+\delta)^4]r^4\right).
```

Using fair rows with $`\mathbb E r^2=1/n`$ and $`\mathbb E r^4=3/n^2-2/n^3`$, (4) gives

```math
 \mathbb E D_j^*(r)-(b_j-1)^2=
 O(l^{-6}/n^2)+\widetilde O(n^{-5/2}). \qquad (8)
```

Indeed at scale $`\mu_4^2/(576n^2)`$ the leading difference is $`9\cdot12-144+72-9\cdot4=0`$. Every other multirow term has an odd degree at some row and zero fair mean by flipping it.

### Fair prefixes and jumps

Under fair sampling (6) holds simultaneously with probability tending to one, even with the norm bound reduced to $`n^{-1/4}l`$. For the norm, at a fixed unit vector the Gram form averages $n$ independent squares of subgaussian sign sums of variance one. Their centered moments of order $k$ are bounded by $`k! C^k`$ by tail integration. Exponential Markov at small argument and a quarter-net of size at most $`9^t`$ give failure $`\exp(-\Omega(\sqrt n\,l^2))`$ for the terminal matrix, which controls all principal prefixes. The overlap cutoff follows by the sign tail.

After summing over clauses, the centered contributions at $`e-v'=2`$ converge to zero in probability, uniformly over prefixes. Indeed each indexed term before summation over rows or clauses has second moment $`\widetilde O(n^{-e})`$ by Hölder and the sign moments. Centered products on disjoint index sets are uncorrelated, so the variance after summation is at most $`\widetilde O(m^2 t^{2v'-1}n^{-e})=\widetilde O(n^{-1/2})`$. For uniformity, use a prefix mesh of spacing at most $`1+t n^{-1/8}`$, then the deterministic last-row bound in (6) between mesh points. All these variance arguments use the unrestricted polynomials. By (8) the only mean at this order is canceled to $`o(1)`$ in the sum by subtracting $`\binom{s}{2}(b_j-1)^2`$ per clause.

Write $`C_{j,s}=\sum_{a\lt b\le s} C_j(r_{ab})`$. Each of the two sums in (7) is a martingale in $s$ and the pair summands are uncorrelated. Their maximal sizes in probability are $`O_{\Pr}(1/n)`$ for cubes and $`O_{\Pr}(1)`$ for first powers by the second moment maximal inequality. Thus (4) and (7) give

```math
 \sum_j C_{j,s}=S_s+o_{\Pr}(1)
```

uniformly. In passing to $`\log(A_s/b_j^s)`$, only the square of $`s(b_j-1)`$ matters at second order in fair probability. Indeed $`C_{j,s}=\widetilde O_{\Pr}(1/n)`$ simultaneously by its two common sums, and all further terms are deterministically $`\widetilde O(1/n)`$ under (6). The log subtraction gives exactly the pair correction above, up to summed negligible errors. Finally (5) contributes $`\mathrm{tr}(R^2)/4+o(1)`$ by (6), equal to $`s^2/(4n)+o_{\Pr}(1)`$ uniformly by the same centered pair argument. This proves the prefix part of (2).

We record the deterministic control required for stopping. Along a step with both matrices satisfying (6) and lattice regularity,

```math
 \Delta\log L_s=\sum_j\Delta C_{j,s}+o(1). \qquad (9)
```

Indeed $`A_s-1=\widetilde O(n^{-1/2})`$ even absolutely, the one-step change is $`\widetilde O(1/n)`$, and the singleton cancels against $`\log b_j`$. The $`e-v'=2`$ terms change by $`\widetilde O(n^{-3/2})`$ per clause. The determinant increment is $o(1)$ by the squared overlaps and norm bound. The errors in lattice replacement have negligible relative effect since each continuous clause multiplier tends uniformly to one. The leading increment in (9) is at most polylogarithmic. Moreover the probability under fair rows of any such step with its absolute value above $`1/2`$ is $`\exp(-n^{1/2-o(1)})`$ or smaller. Condition on the new row and truncate each summand of the leading increment to zero above the overlap cutoff. These independent odd summands have size $`\widetilde O(1/\sqrt n)`$, so the bounded sum inequality applies. The same estimate holds for $`\Delta S_s`$.

## Controlling the partition function

Retain in $`W'(x)`$ only words with $`\sum_j(w_j\cdot x)^2\le2m`$ and put $`Z'=\mathbb E_U W'`$. This truncation is solely for the analysis. The discarded expected mass is smaller than every inverse polynomial. In the single-word weighted integral, (5) is one to negligible error at $`s=1`$, and the levels in separate clauses have independent laws $`\Pr(D_j=d)(1+\widetilde O(1/n))`$ up to negligible grid error, by the one-dimensional density and (4). Their squares have means tending to one and are bounded by $`O(l)`$. The bounded sum inequality suffices.

### Two words

For two fair words write $r$ for their normalized overlap. We claim

```math
 \mathbb E (Z')^2=1+\frac{V}{n}+o(n^{-1}),\qquad
 \mathbb E_{x,y\sim U}\mathbb E[W'(x)W'(y)]
 \mathbf 1_{\{|r|\gt l^{10}/\sqrt n\}}=o(n^{-A}) \quad\text{for all fixed } A . \qquad (10)
```

Here the indicator is inside the fair average. On the central interval the untruncated two-word formula applies with negligible error. Indeed the per-clause joint level probabilities after renormalizing the two-word weights are uniformly $`1+o(1)`$ times the independent probabilities by the density ratio and (4). Concentration for the two sums again gives superpolynomial accuracy. The total untruncated multiplier there is $`1+o(1)`$ by the expansion below.

For two rows the Taylor enumeration has error $`\widetilde O(n^{-5/2})`$ after retaining pair terms through four pairs and the exact singleton contributions, since there is no growing row sum. The excess of $`A_2/b_j^2`$ over one equals $`C_j(r)`$ plus terms of size $`\widetilde O(n^{-2})`$ with mean $`o(l/n^2)`$ by (8) and oddness. Here fair expectations of central polynomials can be extended to the full interval to arbitrary polynomial accuracy. In the product, individual squared excesses sum to $`\widetilde O(n^{-2})`$. The squared sum of the cubic terms has expectation

```math
 \mathbb E\left(\sum_j C_j(r)\right)^2
 =\frac{\beta^4}{6n}+o(n^{-1})
```

by (7) and $`\mathbb E(\sqrt n r)^6\to15`$. Their first moments vanish. Higher powers of the summed excess cost $`\widetilde O(n^{-3/2})`$ or less. Thus the product contributes $`1+\beta^4/(12n)+o(n^{-1})`$ in expectation. The lift adds $`1/(2n)`$ through $`(1-r^2)^{-1/2}`$, giving (10) on the central interval.

For the tails, at $`|r|\le1/2`$ replace the radial two-level density ratio by the ordinary unit-variance Gaussian ratio

```math
 g_r(d,e)=(1-r^2)^{-1/2}
 \exp\left(\frac{2rde-r^2(d^2+e^2)}{2(1-r^2)}\right).
```

The relative error including normalization is $`O(l^4/n)`$ per clause. In fact the extra multiplier before normalization is the bracket of $`(1+\delta)^{-1}\exp((1-(1+\delta)^{-1})Q/2)`$ with $`Q=O(l)`$ the two-dimensional inverse covariance form. Taylor expansion gives the estimate using $`[\delta]=O(1/n)`$ by oddness of the leading imaginary term and Gaussian integration of the error in the frequency multiplier. Explicitly that multiplier differs from $`e^{-\lambda^2}`$ by $`O(n^{-1/2}|\lambda|^3 e^{-\lambda^2})`$ on its support.

* For $`l^{10}/\sqrt n\lt |r|\le1/l`$, averaging $`g_r`$ over the independent levels gives $`1+O(l|r|^3)`$. The linear and quadratic averages vanish since the first two moments match. On this interval the exponential is bounded, the first derivative of its log including the prefactor is $`O(1+|de|)`$, and the second and third are $`O(1+d^2+e^2)`$. The third derivative of $`g_r`$ thus has expected absolute value $`O(l)`$ by the level moments. The total multiplier is at most $`\exp(O(l^3+n|r|^3))`$.
* For $`1/l\lt |r|\le1/2`$ retain the restriction in $`W'`$. The product of $`g_r`$ costs at most $`\exp(5m|r|)`$ since each sum of squares is at most $`2m`$. Include another $`\exp(O(l^3))`$ for the replacement and the lift.
* For $`|r|\gt1/2`$ the pointwise bound in (3) gives at most $`e^{.04 n}`$ for the product.

In each range the sign probability at that overlap is at most $`2e^{-nr^2/2}`$, which dominates the stated costs even after summing over all possible overlaps. This proves (10).

### A centered approximation with the same variance

Write $`w_{j,e}=\prod_{i\in e}w_{ji}`$ and define

```math
 J_0=\frac{1-\|v\|^2}{2},\qquad
 J_3=\sum_{j\lt k} u_j u_k\sum_e w_{j,e} w_{k,e}.
```

We show

```math
 \mathbb E(Z'-1-J_0-J_3)^2=o(n^{-1}),\qquad
 \sqrt n(J_0+J_3)\Rightarrow N(0,V). \qquad (11)
```

All grid estimates for $v$ are uniform conditional on the clauses under the original prior. The unweighted lift gives $`\mathbb E J_0`$ negligible and $`\mathbb E J_0^2=1/(2n)+o(n^{-1})`$. Its scaled moments converge to the corresponding centered normal moments by Gaussian replacement at every fixed degree and the ordinary sum of independent Gaussian squares. Hence conditional convergence holds uniformly, by moment determinacy. Under the one-row weighted integral, the continuous lift instead conditions on $`v\cdot x=d_0`$, giving mean squared norm $`(n-1+d_0^2)/n`$. Therefore $`\mathbb E Z'J_0=1/(2n)+o(n^{-1})`$.

In a clause, arbitrary coordinate signs preserve the unweighted prior. Thus the triple monomials are centered and orthogonal with common variance $`a'_j=n^{-3}(1+o(1))`$ by radial averaging. Products of any fixed number $k$ of coordinates have absolute expectation bounded by $`O_k(n^{-k/2})`$ by even moments and Hölder. Independence gives

```math
 \mathbb E J_3^2=\binom n3\sum_{j\lt k}u_j^2u_k^2 a'_j a'_k
 =\frac{\beta^4}{12n}+o(n^{-1}).
```

Under the one-row weight the clause mean of $`w_{j,e}`$ is $`x_e n^{-3}(u_j+o(1))`$. Indeed in the continuous frequency integral at level $d$ the conditional Gaussian has mean $`dx/n`$ and off-diagonal covariances $`-(1+\delta)x_i x_k/n^2`$. The triple moment is $`x_e n^{-3}(d^3-3(1+\delta)d)`$. The one-row density ratios at each frequency are $`1+\widetilde O(n^{-1/2})`$ and averaging gives the assertion. The lift multiplier is one up to negligible error. The truncation of the levels loses superpolynomially little even with these moments inserted by Cauchy–Schwarz and the fixed-degree grid estimates. Thus $`\mathbb E Z'J_3=\beta^4/(12n)+o(n^{-1})`$. The cross term $`\mathbb E J_0J_3`$ is negligible by conditioning. Expanding the square with (10) proves the first part of (11).

For completeness set $`Y_j=(u_jw_{j,e})_e`$, $`T_j=\sum_{k\lt j}Y_k`$ and $`\tau_j=u_j^2 a'_j`$. Then $`J_3=\sum_j Y_j\cdot T_j`$ is a sum of martingale differences of conditional variances $`\tau_j\|T_j\|^2`$. Uniformly in $j$,

```math
 \mathrm{Var}(\|T_j\|^2)\le C(ml^2+m^2 l^2/n^3),\qquad
 \mathbb E(Y_j\cdot T_j)^4\le C m^2 l^4 n^{-6}.
```

For the first bound separate the diagonal squared norms from the mutually orthogonal off-diagonal terms, using the coordinate moments for the former. For the second, expand the fourth power. A previous row index used only once vanishes by centering, leaving $`O(m^2)`$ assignments. The four triples in row $j$ have to use each coordinate evenly, leaving $`O(n^6)`$ assignments, and each product of 24 coordinates costs $`O(n^{-12})`$.

Consequently $`n\sum_j\tau_j\mathbb E|\|T_j\|^2-\mathbb E\|T_j\|^2|=o(1)`$ and the sum of fourth moments after scaling by $`\sqrt n`$ is $`o(1)`$. Replace the increments, last first in the characteristic function, by independent Gaussian increments of the same unconditional variances. The second-order differences are summably negligible by the first estimate, and third absolute moments are summably negligible by Cauchy–Schwarz using the fourth moments and bounded total variance. The limiting variance is $`\beta^4/12`$. The lift adds an independent limiting centered normal of variance $`1/2`$ by uniform conditional convergence. This proves (11) and the second assertion of (2), since $`\mathbb E(Z-Z')`$ is superpolynomially small.

## From the raw weights to one fixed null per record

Fix $`M\gt0`$, take the window $`\mathcal W=\{|\sqrt n(Z-1)|\le M\}`$, and reweight the parameter prior by $`\mathbf 1_{\mathcal W} Z^t`$. Its normalizing constant satisfies

```math
 a_{n,M}\longrightarrow a_M=\mathbb E[\mathbf 1_{\{|N|\le M\}}e^{cN}],
 \quad N\sim N(0,V),\qquad a_M\uparrow e^{c^2 V/2} .\qquad (12)
```

Draw one parameter from this prior and sample iid from its normalized law. Denote the resulting transcript law by $`B_{n,M}`$. At length $t$ its density relative to fair is at most $`L_t/a_{n,M}`$. At **every** prefix length the density is at most

```math
 C_{c,M} L_s,\qquad C_{c,M}=\frac{2e^{cM}}{a_M},
```

eventually, since the remaining factor is $`Z^{t-s}`$ on the window. This yields the following transfer of typical events.

First the lattice condition fails on some prefix with vanishing probability under $`B_{n,M}`$ by the atom bound and conditional independence. A row failing the restriction in $`W'`$ has vanishing probability even after a union bound over $t$ by the prefix bound with the discarded mass, or directly by weighting by $`Z^{t-1}`$ on the window. Thus the overlap cutoff also holds with probability tending to one by (10), exchangeability and a pair union bound.

Stop at the first prefix with any of the following violations, ignoring the paths with a lattice or overlap failure just bounded when estimating the probability of a stop.

* The operator norm exceeds $`n^{-1/4}l`$.
* $`|S_s|\gt B`$ for a fixed $`B\gt1`$.
* $`|\log L_s-S_s-s^2/(4n)|\gt\epsilon`$ for a fixed $`0\lt\epsilon\lt1`$.

At a first violation (6) still holds since a new column and row increase the norm by at most $`2\sqrt t\, l^{10}/\sqrt n`$. Thus (9) bounds the density there by $`C_{c,M}\exp(B+O_c(1)+\widetilde O(1))`$. The fair probabilities of a norm violation or an increment $`|\Delta\log L_s|\gt1`$ on such prefixes are exponentially small in a positive power of $n$, by the norm estimate and (9). Their contributions vanish. On the other stopped prefixes the density is bounded by $`C_{c,M}\exp(B+O_c(1))`$. These prefix estimates sum without multiplying error probabilities by $t$ since first-stop cylinders are disjoint. For precision one may stop also at the first lattice or overlap failure and charge those stops separately.

For fixed $B$ the fair probability of the approximation violation tends to zero by (2). For the score, conditional Jensen at the first crossing gives

```math
 \Pr_U(\max_{s\le t}|S_s|\gt B)
 \le \frac{2}{B}\mathbb E_U (|S_t|-B/2)_+ .
```

The right side tends to the same expression under $`N(0,I)`$ by the bounded second moment and the simple-test limit. Even after multiplication by $`e^B`$ this tends to zero as $`B\to\infty`$. We have proved that the exceptional set for the first part of (2) has vanishing $`B_{n,M}`$ probability, and the score is tight there, for every fixed $M$.

Now on the terminal good set with $`|S_t|\le B`$ and approximation error at most $`\epsilon`$, the density of $`B_{n,M}`$ is bounded by $`e^{\epsilon+t^2/(4n)}e^{S_t}/a_{n,M}`$. On this set the fair integral of $`|dQ_t/dU^{\otimes t}-e^{S_t-I/2}|`$ tends to zero by the input likelihood result and uniform integrability. Integrate the positive part of the density difference, send $B$ to infinity and $`\epsilon`$ to zero. This gives

```math
 \limsup_n\mathrm{TV}(B_{n,M},Q_t)
 \le \frac{e^{c^2/4+I/2}}{a_M}-1 .
```

By (12) the right side tends to zero. This proves (1). The size bias serves only in choosing a prior over fixed null laws. All rows use the same law, and the observation contains exactly the visible words.

## Boundary and earlier results

**No fields.** Unknown pair interactions alone still admit the simple-null order. More generally take any antipodally symmetric null. Write $`S_t=\sum_{a\lt b}K_{ab}`$ with the displayed cubic summands and put $`D_*=\sum_{a\lt b}K_{ab}^2`$. Choose the alternative if $`S_t\gt2\sqrt{D_*}`$. Independent fair row flips preserve every such null. Conditional on the original rows, the flipped score has mean zero and second moment $`D_*`$ by sign orthogonality, so null error is at most $`1/4`$, also for $`D_*=0`$. Under fair sampling $`D_*\to I`$ in probability. Its expectation tends to $I$ and the variance is $`O(t^2/n^2)`$ by [the fourth moment bound (3)](j20-value-spin-detection.md) and independence of any two distinct overlaps, even sharing a row. Uniform integrability of the alternative likelihood transfers this convergence to $`Q_t`$, where $`S_t\Rightarrow N(I,I)`$. For $`\sqrt I\gt3`$ the second error is eventually below $`1/3`$. The fair null supplies the matching order lower bound.

[Testing Ising Models, Sections 1 and 5](https://arxiv.org/pdf/1612.03147#page=4) tests within the Ising model, including identity against a specified law and independence with a symmetrized KL gap. [Chandrasekaran and Klivans, Definition C.1 and Theorem C.3](https://arxiv.org/pdf/2411.11174v1#page=25) give polynomial-sample parameter, KL and TV estimation for fixed-order pure spin models with ordered tuples and repetitions. Here the decision compares one unspecified visible pairwise law with fields against a hidden, shared Gaussian prior on distinct triple interactions. The new step proposed here is the replication of the integrated likelihood by visible quadratic laws at a count where uniformity is distinguishable. The cost is a number of independent observations. No efficient algorithm, bounded-precision obstruction, lower bound for bounded interactions or exact larger sample threshold follows. Independent review should in particular check the uniform lattice inversion, the cumulative fourth-degree cancellation, and the stop before removing the partition window. I found no matching statement in the sources checked. Priority remains open.

## Reproduction

[Python](j20-value-spin-composite-test.py) checks 500,032 small modular lift cases. Of 9,526 exact equalities, 6,514 satisfy the two-level restrictions and 3,012 are excluded by positive penalties. It also enumerates the retained degree lists, checks the Gaussian pairings, verifies 100 height choices and 128 overlap moment examples, and tests 14,756 prefixes including a zero partition value. [Lean](j20-value-spin-composite-test.lean) checks progression positivity and its zeros, two cancellations, the normalizing exponent and finite positive-part control under domination. These five declarations pass at trust zero with standard axioms. The asymptotic estimates and prior construction are hand arguments.

```sh
python3.13 -B metrics/information-dec20b/j20-value-spin-composite-test.py
file="$PWD/metrics/information-dec20b/j20-value-spin-composite-test.lean"
cd ../math
LEAN_PATH="$(printf "%s:" "$PWD"/.lake/packages/*/.lake/build/lib/lean)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file"
```
