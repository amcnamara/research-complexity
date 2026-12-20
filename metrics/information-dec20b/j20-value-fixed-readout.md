# One fixed bit restores polynomial recovery beside the noisy total

VALUE · `j20-value-fixed-readout` · start `1f92ee753` · 20 December 2026 UTC

**Yes.** After calibration one can freeze a single stochastic bit function of the noisy word. The noisy total and that bit suffice for polynomial sample recovery of the entire clean count histogram under exactly the determinant criterion for aligned observations. Dropping the bit can cost exponentially many samples, even when that product is bounded away from zero.

## The task and the conversion

In each independent shot draw $K$ from any unknown histogram on $`0,\ldots,n`$, then a uniform binary word $X$ of weight $K$. Use independent known channels with columns indexed by input,

```math
 Q_i=\begin{pmatrix}1-a_i&b_i\\[0pt]a_i&1-b_i\end{pmatrix},
 \qquad t_i=a_i+b_i,\qquad d_i=1-t_i\gt0,
 \qquad D=\prod_i d_i\ge n^{-c}.
```

Fix $`c\gt0`$. The device reads the aligned noisy word $Y$. The learner knows the calibration and receives only $`T=|Y|`$ and a sign of mean $`f(Y)\in[-1,1]`$, sampled with fresh private coins. The same $f$ serves every shot and every source for this calibration, with no setting index, common tape, or data-dependent redesign. Count samples, with calibration and computation free.

Write $B$ for the column channel to $T$ and $F$ for the matrix with entries $`\mathbb E[1_{\{T=t\}}f(Y)\mid K=k]`$. For a suitable $f$ there is $`C=C(c)`$ such that, for every real signed count vector $x$ and $`n\ge2`$,

```math
 \max(\|Bx\|_\infty,\|Fx\|_\infty)\ge n^{-C}\|x\|_\infty .
 \qquad (1)
```

Consequently polynomial records suffice at TV $`1/8`$ with success $`2/3`$. The additional bit can depend on the identities of all the outputs. The point is that the single function works for all directions at once. The exponent in this proof is very large.

Here is the argument. The directions nearly invisible to the total have almost all their Fourier content near the alternating frequency. The individual corrections that would be available from aligned data inherit this property. On logarithmic intervals each corrected sequence then looks like a polynomial of low degree after removing the alternating sign. One useful correction has to stay visible across most of an interval. Independent linear combinations chosen once for each possible total pick it up uniformly over a small covering of the possible local inputs.

## Contributions of the aligned inverse

Let $`Q=\bigotimes_i Q_i`$ and $`H_i=Q_i^{-1}`$. The inverse has maximum absolute column sum at most $`(1+t_i)/d_i\le d_i^{-2}`$ at site $i$. Also $`\sum_i t_i\le c\log n`$. For each shift $`-n\le j\le n`$ use

```math
 g_j(y)=[w^j]\prod_i\sum_{u=0}^1 H_i(u,y_i)w^{u-y_i},
 \qquad V_j(t,k)=\mathbb E[1_{\{T=t\}}g_j(Y)\mid K=k].
```

Thus $`\sum_j|g_j(y)|\le D^{-2}`$. Write $`v_j=V_j x`$, extended by zero outside the count range. Correcting every aligned column and then counting gives

```math
 x_k=\sum_{j=-n}^n v_j(k-j).
 \qquad (2)
```

In particular, when $`\|x\|_\infty=1`$, some $`|v_j(t_*)|\ge1/(2n+1)`$. We will keep only one linear combination at each $t$.

## Which frequencies can be hidden?

For any fixed $`0\lt\delta\lt1`$ let $E$ be the unit circle outside the open arc of angular radius $`\delta`$ about $`-1`$. Use $`\widehat x(z)=\sum_k z^k x_k`$. We prove that for every fixed $`A\gt0`$ there exists $M$ depending only on $`c,\delta,A`$ such that for all sufficiently large $n$,

```math
 \|x\|_\infty\le1,\quad \|Bx\|_\infty\le n^{-M}
 \quad\Longrightarrow\quad
 \max_{z\in E}\max\bigl(|\widehat x(z)|,\max_j|\widehat v_j(z)|\bigr)\le n^{-A}.
 \qquad (3)
```

### Analytic estimates for a uniform shell

For $`p=k/n`$ write the column generating function as $`S(p,z)=\sum_t B(t,k)z^{t-k}`$. Given a clean bit $s$ the site factor is $`q_i(0)=1+a_i(z-1)`$ or $`q_i(1)=1+b_i(z^{-1}-1)`$. Thus $S$ is the shell average of their product. Write

```math
 \mu_i=(1-p)q_i(0)+p q_i(1),\qquad \Delta_i=q_i(1)-q_i(0).
```

The factors $`\mu_i`$ stay uniformly away from zero on fixed complex neighborhoods of $`[0,1]\times E`$, even allowing $`a_i+b_i=1`$. Indeed at $`z=e^{i\theta}`$ with nonzero sine the imaginary part could vanish only for balanced flows $`u=(1-p)a_i=p b_i`$. Then $`u=p(1-p)(a_i+b_i)\le1/4`$ and $`1+2u(\cos\theta-1)\gt0`$. At $`z=1`$ the factor is one. Compactness gives the assertion. On these neighborhoods $`|\mu_i-1|+|\Delta_i|=O(t_i)`$, so the product of the means and its reciprocal are at most polynomial in modulus.

For complex $p$ extend shell expectation on multilinear functions by giving each square-free monomial of degree $r$ expectation $`(np)_{\underline r}/(n)_{\underline r}`$, using falling factorials. This agrees on every shell. Its modulus is at most $`C_0^r`$ for a constant $`C_0`$, since $`n^r/(n)_{\underline r}\le e^r`$ by the geometric mean of the first $r$ decreasing factors compared with all $n$. For the centered monomial on $r$ distinct sites write $`m_r=\mathbb E_p\prod_{i=1}^r(X_i-p)`$. We have $`|m_r|\le C_1^r`$ and

```math
 m_0=1,\quad m_1=0,\qquad
 (n-r)m_{r+1}=-r\big((1-2p)m_r+p(1-p)m_{r-1}\big)
 \quad (1\le r\lt n).
 \qquad (4)
```

Multiply $`\sum_i(X_i-p)=0`$ by the centered monomial on a shell and reduce a repeated centered factor by $`(X_i-p)^2=(1-2p)(X_i-p)+p(1-p)`$. Both sides have degree at most $`r+1\le n`$ and agree at all $`n+1`$ grid points. For each fixed $L$, induction gives $`|m_r|\le n^{-r/3}`$ up to $`L\log n`$ for large $n$, since the induction step costs at most $`O(L\log n/n)(n^{1/3}+n^{2/3})`$ relative to that bound.

Now expand each site as $`\mu_i+\Delta_i(X_i-p)`$. With $`e_r`$ the elementary symmetric polynomial,

```math
 S(p,z)=\Big(\prod_i\mu_i\Big)
 \left(1+\sum_{r=2}^n m_r e_r((\Delta_i/\mu_i)_i)\right)
 =\Big(\prod_i\mu_i\Big)(1+o(1)).
 \qquad (5)
```

Indeed the symmetric polynomial is bounded by $`(C_2\log n)^r/r!`$. Use the small moment estimate through $`L\log n`$ and the crude one thereafter, choosing $`L\gt 2e C_1 C_2`$. All bounds are uniform on the complex neighborhoods. It follows that $`1/S`$ has a polynomial bound there. Moreover for $`\mathcal D=z\partial_z`$ and each fixed $`\ell`$ we have $`|\mathcal D^\ell S/S|=O_\ell((1+\log n)^\ell)`$ on slightly smaller neighborhoods. Indeed on circles of radius $`1/\log n`$ about each such $z$ the ratio to its center value is bounded by (5), using $`|\partial_z\mu_i|=O(t_i)`$ and summing the relative changes. Apply Cauchy's estimate.

The same shell extension gives a polynomial bound for $`G_j(p,z)=\sum_t V_j(t,k)z^{t-k}`$, uniformly in $j$. Before taking $`[w^j]`$ replace each site factor by

```math
 \sum_{y,u=0}^1 Q_i(y,s)H_i(u,y)z^{y-s}w^{u-y}.
```

For $`|w|=1`$ this differs from one by $`O(t_i/d_i)`$, by expanding around the identity matrices. Expand the product in these deviations, each affine in the binary $s$. The monomial bound yields at most $`\prod_i(1+C_3t_i/d_i)\le D^{-1}\exp(C_3\sum_i t_i)`$ in modulus, after enlarging the constant. Fourier coefficient extraction on the unit circle preserves this bound.

### Transferring small Fourier values

Fix $`z\in E`$ and let $G$ be either one or any $`G_j`$. We construct a test of the ordinary total whose conditional expectation on shell $k$ approximates $`z^k G(k/n,z)`$. Suppress $z$ in the notation. For a fixed integer $J$ set

```math
 b_0=G/S,\qquad
 b_r=-\sum_{\ell=1}^r\frac{\mathcal D^\ell S}{\ell!\, S}\,
       \partial_p^\ell b_{r-\ell},\qquad
 b=\sum_{r=0}^J n^{-r} b_r .
 \qquad (6)
```

Take $P$ independent of $J$ with $`|b_0|\le n^P`$ on the smaller complex neighborhoods. On successively narrower fixed neighborhoods of $`[0,1]`$ the derivatives of $`b_r`$ through order $`J+1`$ are bounded by $`O_J(n^P(1+\log n)^r)`$, by Cauchy's estimate and induction. For example, divide the available width into $`2J+3`$ equal parts, spending one step for each derivative estimate of all required orders and one for each recursion. The dependence of constants on $J$ is harmless.

Apply the test $`z^t b(t/n)`$. Expand each $`b_r(t/n)`$ about $`p=k/n`$ through order $`J-r`$. The coefficient of $`n^{-s}`$ after averaging and removing $`z^k`$ is

```math
 \sum_{\ell=0}^s \frac{\mathcal D^\ell S}{\ell!}\,\partial_p^\ell b_{s-\ell},
```

because the $`\ell`$-th power of $`t-k`$ is generated by $`\mathcal D^\ell`$. This gives $G$ for $`s=0`$ and zero for $`1\le s\le J`$. The absolute remainder is $`O_J(n^{P-J-1}(1+\log n)^{J+1})`$. Indeed the displacement is bounded by the number of flips, dominated by a sum of independent Bernoulli variables of means $`t_i`$. Its factorial moments of order $r$ are at most $`(c\log n)^r`$, giving the required ordinary moments for every fixed order. This uses $`|z|=1`$.

Choose $`J\gt P+A+3`$, then $`M\gt P+A+4`$. Sum the conditional error against $x$ and bound the test against $`Bx`$ by $`(n+1)\|Bx\|_\infty\sup|b|`$. This proves (3) including shells near the endpoints. In particular no loss proportional to an uncontrolled inverse of $B$ occurs.

## Compressing all corrections to one row at each total

Choose the following deliberately loose constants, with natural logarithms,

```math
 H=e^{120}(1+c),\qquad h=\lceil H\log n\rceil,\qquad
 m=\lfloor h/20\rfloor,\qquad \delta=e^{-2200},\qquad A=120H .
```

Work for sufficiently large $n$ with $`3h\lt n`$, and take $M$ from (3). Throughout this section assume $`\|x\|_\infty=1`$ and $`\|Bx\|_\infty\le n^{-M}`$.

* **Local approximation.** On every interval of at most $`3h`$ consecutive indices, each sequence $`(-1)^k x_k`$ and $`(-1)^t v_j(t)`$ is within $`e^{-80h}`$ of a real polynomial of degree at most $m$. In Fourier inversion discard $E$ at cost $`n^{-A}`$. On the remaining arc write $`z=-e^{i\theta}`$ and expand $`e^{-i\theta(t-t_0)}`$ through degree $m$ from the first index $`t_0`$. Absorb the phase at $`t_0`$ into the coefficient, then take real parts. The error is at most $`(n+1)n^{2c}(3e\delta h/(m+1))^{m+1}`$ by the sum norms of $x$ and $`v_j`$. This proves the stated bound.
* **Local dependence.** In computing $`v_j(t)`$, discarding all $k$ at distance greater than $h$ costs at most $`(n+1)n^{2c}(ec\log n/h)^h\le e^{-100h}`$ by the factorial moment bound for flips. The retained row has absolute sum at most $`(n+1)n^{2c}`$.
* **Interpolation.** From any $`m+1`$ distinct integer nodes in such an interval the interpolation norm in supremum distance on that interval is at most $`(3h)^m 2^m/m!\le e^h`$. In increasing order the denominator of the Lagrange term at node number $r$, starting at zero, is at least $`r!(m-r)!`$ in modulus.

Take $`j,t_*`$ from (2) and any interval $I$ of $h$ consecutive legal totals containing $`t_*`$. At least $`h-m`$ of its totals satisfy

```math
 |v_j(t)|\ge e^{-5h}.
 \qquad (7)
```

Otherwise interpolate the approximating polynomial from $`m+1`$ smaller values. At $`t_*`$ the resulting upper bound $`e^h(e^{-5h}+e^{-80h})+e^{-80h}`$ contradicts (2).

For each possible $I$ extend it by $h$ counts on either side, clipping to $`[0,n]`$. On this enlarged interval form a fixed list of approximate inputs by interpolating on the first $`m+1`$ nodes from values on a mesh of step at most $`e^{-40h}`$ on $`[-2,2]`$ and restoring the alternating sign. Use at most $`e^{42h}`$ grid points per node. There are at most $`e^{3h^2}`$ inputs on the list. One approximates $x$ there within $`e^{-38h}`$, by rounding the polynomial values and using interpolation. For each listed input compute $`\tilde v_j(t)`$ on $I$ with the displacement cutoff $h$. For the approximating input, uniformly in $`j,t`$,

```math
 |\tilde v_j(t)-v_j(t)|\le e^{-36h}.
 \qquad (8)
```

Select coefficients $`\lambda_{tj}`$ independently and uniformly on an equally spaced grid of $`\lceil e^{30h}\rceil`$ points including the endpoints of $`[-1,1]`$. This randomness is for the existence proof only. For each fixed listed input, at any $t$ with some $`|\tilde v_j(t)|\ge e^{-6h}`$,

```math
 \Pr\left[\left|\sum_j\lambda_{tj}\tilde v_j(t)\right|\le e^{-19h}\right]
 \le e^{-13h}+e^{-30h}\le e^{-12h}.
```

Condition on all other coefficients in that row. The admissible interval has length at most $`2e^{-13h}`$. Distinct totals use independent rows. The probability that any listed input on any $I$ has at least $`h-m`$ such substantial rows and all of them give such small sums is at most

```math
 (n+1)\exp(3h^2-12h(h-m))=o(1).
```

Freeze a table avoiding this event. Every eligible $x$ has an approximating input with the required substantial rows by (7) and (8). Some $`t\in I`$ therefore satisfies $`|\sum_j\lambda_{tj}v_j(t)|\ge e^{-20h}`$, since the sum error is at most $`(2n+1)e^{-36h}`$.

Use the fixed bit mean

```math
 f(y)=D^2\sum_{j=-n}^n\lambda_{|y|,j}g_j(y).
 \qquad (9)
```

This is admissible by the column bound. The last estimate gives $`\|Fx\|_\infty\ge n^{-2c}e^{-20h}`$. Vectors outside the near-null case already have $`\|Bx\|_\infty\gt n^{-M}`$ after normalization. This proves (1) for large $n$.

For each remaining size the total matrix itself is invertible. The conditional expectation of the falling factorial of $T$ of order $r$ is a polynomial in $k$ of degree $r$ with leading coefficient $`e_r((d_i)_i)/\binom nr`$, by expanding the products of $`a_i+d_i X_i`$ on ordered distinct sites. All are positive. Compactness of the allowed calibrations at each fixed $n$ permits increasing $C$. At $`n=1`$ the hypothesis forces a perfect device.

## Calibration, statistics and limits

For definiteness fix the grid in the proof or use $`n^{\lceil 61H\rceil}`$ equally spaced points instead for $`n\ge2`$. Choose a table maximizing the minimum left side of (1) over the unit supremum sphere. This is a finite calibration rule, using only the channels. Each score is the minimum of $`2(n+1)`$ linear program values, one for each signed face of the cube. Only the frozen table and rates are needed for (9). The table uses $`O_c(n^2\log n)`$ bits beyond the calibration. For rational rates, products of univariate Laurent polynomials compute (9) in polynomial bit work in the input size, followed by a rational coin with finite expected bit cost. Exhaustive table selection has no such time guarantee. With exact real calibration this is a statement about stochastic kernels.

Fit a probability histogram minimizing the sum norm distance of its predicted record law to the empirical law from $N$ shots. The latter's expected sum norm error is at most $`\sqrt{2(n+1)/N}`$ by Cauchy–Schwarz. The model error is at most twice the empirical error. The unsigned and signed sums of the two record cells at each total recover the $B$ and $F$ coordinates. By (1) the expected histogram TV is at most $`(n+1)n^C\sqrt{2(n+1)/N}`$. Markov gives the claim for $`N\ge1152(n+1)^3 n^{2C}`$. The same fit gives fresh simulation to any fixed TV by drawing a count and placing it uniformly, since expected histogram TV bounds the unconditional output TV. No efficient rate for optimizing a collective representation is claimed.

**Necessity.** The uniform even and odd clean words have disjoint count histograms. Their aligned output TV is exactly $D$, since the input difference is $`2^{1-n}(1,-1)^{\otimes n}`$ and each channel scales that signed vector on its factor by $`d_i`$. Thus even aligned records need $`ND\ge1/3`$ by the product TV bound and testing. The criterion composes multiplicatively on the device list, with a single global exchangeable preparation as assumed. It concerns polynomial versus superpolynomial sample cost. It gives neither equality of optimal exponents nor a simulation of each aligned observation from a compressed one.

**Boundary.** In the [one-device example](j20-synth-asymmetric.md) `fe42cdad5`, [checked](j20-check-asymmetric.md) `987f871e9`, one site has $`a=0`$ and $`b=n/(n+\lfloor n/10\rfloor)`$, all others are perfect. Its product tends to $`1/11`$. Writing $`L=n+\lfloor n/10\rfloor`$, the alternating vector $`(-1)^k\binom Lk`$ is sent by the total to a vector supported at $n$ by adjacent cancellation. After normalization by the truncated binomial sum its image is exponentially small. Separately normalizing the two parities changes their weights by exponentially little from equal mixing. So the total alone can take exponentially many shots. Here the exceptional output itself suffices as a bit by symmetry of all other sites. Equation (9) removes the need for identical remaining sites. No conclusion for one fixed **deterministic** Boolean function or a fixed parity follows.

## Comparison and verification status

I knew the one-tag example, the aligned inverse and the varying settings before predicting a positive result from a random row per total. The test was whether the invisible directions could all require the same row. The angular localization and interpolation argument was recorded as a second prediction before verification. Archive and primary searches included fixed readout, heterogeneous population recovery, compressed calibration and Hamming weight recovery.

* [De, O'Donnell and Servedio, Theory of Computing 2020, Section 2.1 and Proposition 2.2](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=5) give the shell generating function under a common symmetric flip rate. Their population recovery metric is maximum word error. Heterogeneous directional channels make the aligned output nonuniform within shells, even for an exchangeable clean law. Here (4)–(6) control arbitrarily ill-conditioned individual devices away from one arc and lead to TV recovery of the whole histogram.
* [Bravyi et al., v2, Lemma 1 and (3), (5)](https://arxiv.org/pdf/2006.14044v2#page=3) give the aligned inverse observable method. We reuse that identity in (2). Evaluating every correction from a stored string would give more data than the fixed bit. The transfer in (3), (7)–(9) uses only the law of one fixed readout.
* [Directional advice](j20-timing-directional.md) `4b480d00e`, [checked](j20-check-directional.md) `d25f4c598`, allows arbitrary preparations and parity settings varying across shots, with a short communicated calibration and public coins. We assume exchangeability and full calibration and eliminate all changes of setting. This prices the information needed per observation for learning an exchangeable collective law. It does not price the corresponding advice problem.

[Exact Python checks](j20-value-fixed-readout.py) test 2091 centered recurrences and 138 mixed-device columns, including opposite directions and a determinant $`1/1024`$. The full pattern calculation checks (2), admissibility, and both record masses against the projected contributions. For the adverse parity pair at $`n=160`$, direct rational enumeration gives total TV about $`3.81\cdot10^{-32}`$ and TV about $`0.00291`$ with a particular frozen coefficient table. This finite control is separate from uniform conditioning. [Lean](j20-value-fixed-readout.lean) checks balanced flows, positivity, the repeated centered factor and the small interval diameter at trust zero with only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-value-fixed-readout.py` and use Lean 4.19 with the pinned Mathlib and `--trust=0 -DwarningAsError=true`. The analytic bounds, simultaneous table selection and statistical argument are hand proofs. Independent review and priority remain open.
