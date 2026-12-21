# A sublinear private address for signed four-spin laws

DEPEND · j20-depend-quartic-address · 21 December 2026 UTC · start `d5a845319`. Hand proof with partial formal and finite checks. Independent verification and priority open.

## Decision

On $n$ visible signs use independent standard normal $`G_e`$ indexed by the unordered sets of four distinct sites. Write

```math
 F(x)=n^{-3/2}\sum_{|e|=4}G_e\prod_{i\in e}x_i,\qquad  P(x)=2^{-n}e^{\beta F(x)}/Z,\quad Z=\mathbb E_U e^{\beta F},\quad \beta=n^{-1/8}
```

with $U$ uniform. The disorder is known before choosing the entire list and its mixing probabilities. The encoder privately samples an index. The decoder receives only that index, then samples the named law using independent private randomness. Charge $`\lceil\log_2 M\rceil`$ bits for a fixed list of $M$ components. Description, fitting and sampling costs are free. No shared seed is available. Use total variation on the full visible word with tolerance $`1/8`$.

Let $`M_2`$ minimize list size for visible quadratic Gibbs components of arbitrary strengths, including limits. Let $`M_1`$ impose the further restriction to product measures, allowing arbitrary biases. With probability tending to one,

```math
 c n^{15/16}\le \ln M_1\le C n^{15/16},\qquad  \ln M_2\le \ln M_1=o(n). \qquad (1)
```

**Thus a sublinear address suffices for the requested pairwise comparison.** Only the product price is matched here. Any improvement in the power for visible pairs would use the added dependence inside a component. An address of this length still permits a large list. Independent parallel lists multiply in size and allow the TV errors to add. The lower proof allows arbitrary dependence of the index on the disorder.

Before testing I knew [the cubic Gaussian precision construction](j20-depend-spin-information.md) `d0625f397`, the suggested positive tensor theorem and the sampler comparison below. I predicted a positive auxiliary normalization would avoid a large diagonal shift on the matrix of pairs. Directly replacing the cubic tensor by a quartic tensor in the earlier construction makes its squared precision term quartic in the visible signs. Here a different positive mixing density leaves only fields at fixed auxiliary value.

## A deterministic lift using the backward heat equation

Take a real homogeneous polynomial $F$ of fixed degree $`p\ge2`$ with complex extension obeying

```math
 \sup_{z\in\mathbb C^n,\ \|z\|\le5\sqrt n}|F(z)|\le A n \qquad (2)
```

for fixed $`A\ge1`$. Use Euclidean norm, the bilinear dot product without conjugation inside polynomials and $`\Delta=\sum_i\partial_i^2`$. We prove that for some $`\lambda\gt 0`$ depending only on $`p,A`$, there is a nonnegative function $f$ supported on the real ball of radius $`4\sqrt n`$ such that for a standard real Gaussian $g$,

```math
 \mathbb E f(y+g)=e^{\lambda F(y)}(1+o(1))\qquad  \text{uniformly for real }\|y\|\le\sqrt n. \qquad (3)
```

This is an approximate inverse on a specified ball. It does not require a convergent infinite backward heat evolution for the exponential. We construct a finite polynomial for its **logarithm**, exponentiate and cut off.

### Two polynomial bounds

For $`0\le s\le1`$ use the supremum norm $`\|\cdot\|_s`$ on the complex ball of squared radius $`R_s^2=(25-s)n`$. A polynomial $B$ of degree at most $`d\ge1`$ satisfies

```math
 |B(z)|\le\|B\|_s\max(1,(\|z\|/R_s)^d),\qquad  \sup_{\|z\|\le R_s}\|\nabla B(z)\|\le \mathrm e\,d\,\|B\|_s/R_s. \qquad (4)
```

For the first inequality apply the maximum principle on the unit disk to $`w^d B(R_s u/w)`$ for each unit vector $u$. For the second apply the complex derivative bound on circles of radius $`R_s/d`$ in arbitrary unit directions from any evaluation point in the ball. The first inequality costs at most $`(1+1/d)^d`$ on those circles. Taking the supremum over complex directions gives the Euclidean norm.

For $`0\le u\le s\le1`$ define the finite operator on polynomials $`L_{s-u}=\exp(-(s-u)\Delta/2)`$. If $`d=O(\ln n)`$ then uniformly for sufficiently large $n$,

```math
 L_{s-u} B(z)=\mathbb E B(z+\mathrm i\sqrt{s-u}\,g),\qquad  \|L_{s-u} B\|_s\le 3\|B\|_u .\qquad (5)
```

The identity follows by Taylor expansion and the independent Gaussian moments. To prove the bound put $`a=s-u`$, $`b=\mathrm{Im} z`$, $`h=d/(2R_u^2)`$. For $`\|z\|\le R_s`$ we have

```math
 \|z+\mathrm i\sqrt a\,g\|^2-R_u^2\le a(\|g\|^2-n)+2\sqrt a\, b^\top g =Y .
```

Thus by (4) and $`\ln r\le r-1`$ the expected norm multiplier is at most $`1+\mathbb E e^{hY}`$. Completing the Gaussian square,

```math
 \ln\mathbb E e^{hY}  = -nah-\tfrac n2\ln(1-2ah)+\frac{2ah^2\|b\|^2}{1-2ah}  =O(d^2/n).
```

Here $`2ah=o(1)`$ and $`\|b\|^2\le25n`$. This proves (5). The choice of shrinking radius absorbs the mean squared imaginary displacement.

### The log coefficients

Let $`N=\lceil\ln n\rceil`$. For $`1\le k\le N`$ define real polynomials depending on time by

```math
 \begin{aligned}  B_{1,s}&=L_s F,\\[0pt]
 B_{k,s}&=-\tfrac12\int_0^s L_{s-u}  \left(\sum_{i+j=k}\nabla B_{i,u}\cdot\nabla B_{j,u}\right)\,du  \quad(k\ge2).  \end{aligned} \qquad (6)
```

The degree is at most $`d_k=(p-2)k+2`$ by induction, since each factor loses one degree in the derivative. All integrals are coefficientwise. We bound $`\|B_{k,s}\|_s\le n a_k s^{k-1}`$ with $`a_1=3A`$ and

```math
 a_k=\frac{C_p}{k-1}\sum_{i+j=k} i a_i\, j a_j \quad(k\ge2)
```

where all indices are positive. Indeed (4) bounds each gradient by $`C p\,i\sqrt n\, a_i u^{i-1}`$, and applying (5) before integrating gives the factor $`s^{k-1}/(k-1)`$. For $`b_k=k a_k`$ we obtain $`b_k\le2C_p\sum_{i+j=k}b_i b_j`$. Comparing recursively with the Catalan recurrence yields $`b_k\le b_1^k(2C_p)^{k-1}\mathrm{Cat}_{k-1}\le B_0^k`$ for a fixed $`B_0\ge1`$, since $`\mathrm{Cat}_r\le4^r`$. All estimates are uniform through $N$.

Fix $`\lambda\gt 0`$ so small that $`q=\lambda B_0\le e^{-6}`$. Set $`H_s=\sum_{k=1}^N\lambda^k B_{k,s}`$. On the respective balls $`|H_s|\le n q/(1-q)\lt n/100`$ and $`\|\nabla H_s\|\le C_p'\sqrt n`$. Also $`H_0=\lambda F`$. Differentiating (6) cancels all terms through order $N$ in the residual below.

```math
 \begin{aligned}  E_s&=\partial_s H_s+\tfrac12\Delta H_s+\tfrac12\nabla H_s\cdot\nabla H_s\\[0pt]
 &=\tfrac12\sum_{1\le i,j\le N,\ i+j\gt N}\lambda^{i+j}\nabla B_{i,s}\cdot\nabla B_{j,s}.  \end{aligned}
```

Using (4) again gives $`\sup_s\|E_s\|_s\le C_p'' n\sum_{k\gt N} k q^k=O(n(N+1)q^N)=o(1)`$. Denote this last upper bound by $`\epsilon_n`$. The finite truncation avoids any interchange of an infinite series with a Gaussian integral.

### Positivity and relative error

Take a smooth cutoff $`\chi(z)`$ equal to one up to radius $`3\sqrt n`$, zero beyond $`4\sqrt n`$, with values in $`[0,1]`$. Using a fixed smooth cutoff in $`\|z\|^2/n`$ gives $`\|\nabla\chi\|\le C/\sqrt n`$, $`|\Delta\chi|\le C`$. Put $`f=\chi e^{H_1}`$ on the real space. For real $`\|y\|\le\sqrt n`$ differentiate

```math
 M(s)=\mathbb E [(\chi e^{H_s})(y+\sqrt s\,g)].
```

Compact support and Gaussian integration by parts give $`M'(s)`$ as the expectation of

```math
 \chi e^{H_s}E_s+  e^{H_s}\left(\tfrac12\Delta\chi+\nabla\chi\cdot\nabla H_s\right)
```

at the same argument. At zero use right differentiation, or integrate first away from zero and pass by continuity. The second term vanishes unless $`\|g\|\ge2\sqrt n`$, an event of probability at most $`e^{-n}2^{n/2}`$ by using the Gaussian square moment at $`1/4`$. Its absolute expectation is at most $`C e^{-n/2}`$ for large $n$. Thus $`|M'(s)|\le\epsilon_n M(s)+C e^{-n/2}`$. Integrating with exponential factors and using $`M(0)=e^{\lambda F(y)}\ge e^{-n/100}`$ proves (3), including the relative error for small masses.

## Paying for the product list

For any $`0\lt \beta\le\lambda`$ put $`t=(\beta/\lambda)^{1/p}`$. Use a joint law on $`x,z`$ proportional to

```math
 2^{-n} f(z)\exp(-\|z-tx\|^2/2)\,dz .
```

By (3) and homogeneity its visible marginal $`\widetilde P`$ is within $`o(1)`$ TV of $P$. Indeed the unnormalized ratio after removing the common Gaussian constant is $`1+o(1)`$ uniformly, and dividing by its mean preserves this bound. Given $z$ the law $`Q_z`$ of $x$ is a product with means $`\tanh(tz_i)`$. Its second moment relative to uniform satisfies

```math
 \mathbb E_U (Q_z/U)^2=\prod_i (1+\tanh^2(tz_i))  \le \exp(t^2\|z\|^2)\le e^{16nt^2}.
```

Draw $M$ independent values of $z$ from the joint marginal on auxiliary vectors. For their equal-weight average $Q$, the variance of the empirical density and Cauchy–Schwarz give

```math
 \mathbb E\,\mathrm{TV}(Q,\widetilde P)\le  \tfrac12\sqrt{\mathbb E\,\mathbb E_U ((Q-\widetilde P)/U)^2}  \le\tfrac12\sqrt{e^{16nt^2}/M}. \qquad (7)
```

Consequently $`M=\lceil 256 e^{16nt^2}\rceil`$ permits a fixed list attaining TV $`1/8`$ to $P$ eventually. No continuous variable is sent. We obtained $`\ln M=O_{A,p}(1+n\beta^{2/p})`$ for the deterministic class (2). For $`p=4`$ and $`\beta=n^{-1/8}`$ this gives (1)'s upper bound. At $`p=3`$ it also recovers the earlier upper power by a different argument.

## Verifying the hypotheses and pricing product components

Let $T$ be the symmetric four-linear form of $F$ with entries $`G_e/(24n^{3/2})`$ on distinct indices and zero otherwise. Except with probability $`e^{-\Omega(n)}`$,

```math
 \|T\|_{\rm inj}=\sup_{\|u_i\|=1,\ u_i\in\mathbb R^n}  |T(u_1,u_2,u_3,u_4)| \le K/n . \qquad (8)
```

For each unit tuple the variance is at most $`1/(24n^3)`$ by grouping the permutations and Cauchy. Union bound on four real $`1/8`$-nets of sizes at most $`17^n`$ by volume comparison. A sufficiently large $K$ bounds the net maximum by $`K/(2n)`$ and replacing arguments successively costs at most half the supremum. Expanding each complex vector into real and imaginary parts now proves (2) with $`A=16\cdot 5^4 K`$ or larger.

Let $`w=n^{-3}\binom n4`$. In probability over the disorder,

```math
 Z/e^{\beta^2 w/2}=1+o(1),\qquad  P\{F\ge\beta w/2\}=1-o(1). \qquad (9)
```

For the first assertion the normalized partition function has mean one. Its second moment is the uniform average over independent $`x,y`$ of $`\exp(\beta^2 K_4(x,y))`$ where

```math
 K_4(x,y)=  \frac{r^4-(6n-8)r^2+3n(n-2)}{24 n^3},\qquad r=x^\top y .
```

This is the elementary symmetric polynomial of the signs $`x_i y_i`$ divided by $`n^3`$. It follows either by expanding or by the elementary symmetric recurrence. We have $`K_4=O_{\Pr}(1/n)`$ and $`|K_4|\le C(1+r^2/n)`$ since $`|r|\le n`$. By $`\Pr\{|r|\ge u\sqrt n\}\le 2e^{-u^2/2}`$ and $`\beta\to0`$ the exponentials are bounded in second moment for large $n$. The average tends to one. For the second assertion in (9), the expected unnormalized mass below the threshold divided by $`e^{\beta^2 w/2}`$ is exactly the lower tail of $`N(\beta w,w)`$ there by the scalar Gaussian tilt. It tends to zero since $`\beta^2 w\to\infty`$. Use Markov and the first assertion.

For an arbitrary product law with mean vector $b$ we have $`\mathbb E F=F(b)`$ by multilinearity on distinct sites. Also $`\mathrm{Var}(F)\le C n`$ uniformly on (8). To see this, expand each sign as its mean plus its independent centered residual. Distinct residual monomials are orthogonal and their second moments are at most one. The sum of squared coefficients on nonconstant monomials weighted by the corresponding residual variances is bounded by $`\sum_i \mathbb E (\partial_i F)^2`$, with each residual monomial charged at least once at its own variance because deleting a factor of variance at most one cannot lower that variance product. Pointwise $`\|\nabla F(x)\|\le4K\sqrt n`$ by (8).

So each product with $`F(b)\lt \beta w/4`$ gives the event in (9) probability $`O(n/(\beta w)^2)=o(1)`$. Every remaining product must have

```math
 \|b\|^2\ge(\beta wn/(4K))^{1/2}\ge c_0 n\sqrt\beta
```

by (8). Such a product places $`1-o(1)`$ mass on $`A_b=\{x:b^\top x\ge\|b\|^2/2\}`$ by Chebyshev, since the variance of that linear form is at most $`\|b\|^2`$. Uniform probability of $`A_b`$ is at most $`\exp(-\|b\|^2/8)`$ by the sign exponential moment. Let $`A_*`$ be the union of those halfspaces in a list. By (8), $`|F|\le Kn`$ and $`Z\ge1`$ by Jensen. Thus

```math
 P(A_*)\le M\exp(Kn\beta-c_0 n\sqrt\beta/8)=o(1)
```

for $`\ln M\le c_0n\sqrt\beta/16`$. The high-energy event in (9) minus $`A_*`$ has probability tending to one under $P$ and uniformly vanishing under each product on the list. This proves the product lower bound of (1), including deterministic coordinates. The step $`\mathbb E F=F(b)`$ is precisely where this control ceases to apply to interacting components.

## Comparison to prior methods

[Stochastic Localization with Non-Gaussian Tilts, Theorem 3.1](https://arxiv.org/pdf/2412.12720#page=12) decomposes a positive definite fourth-order tensor law into laws with a squared quadratic and a quadratic term. Its [Sections 2.1–2.2](https://arxiv.org/pdf/2412.12720#page=10) distinguish the four-vector injective norm and positive definiteness on the matrix space. The shift by the injective norm times the identity in [the proof of Corollary 1.4](https://arxiv.org/pdf/2412.12720#page=24) cannot be used to certify flattened positivity for the distinct-site tensor in this ticket.

Indeed write $B$ for the $`n^2`$ by $`n^2`$ flattening $`B_{ij,kl}=T_{ijkl}`$. With high probability

```math
 \mathrm{tr}(B)=0,\qquad  \|B\|_{\mathrm{HS}}^2=\sum_e G_e^2/(24 n^3)=\Theta(n),\qquad  \|B\|_{\mathrm{op}}\le C/\sqrt n .
```

The last bound follows from two $`1/4`$-nets on the real unit sphere in dimension $`n^2`$, using the same variance bound $`1/(24 n^3)`$ for a fixed pair of unit matrices. The sum of the absolute eigenvalues is at least $`\|B\|_{\mathrm{HS}}^2/\|B\|_{\mathrm{op}}=\Omega(n^{3/2})`$. Half is on negative eigenvalues by the zero trace. In particular $`\lambda_{\min}(B)\le-c/\sqrt n`$, while (8) gives only $`O(1/n)`$ for the injective norm. This is a direct check of a proposed transfer to our ensemble. No spectral gap claim is needed here.

A diagonal shift $`aI`$ making this flattening positive semidefinite therefore requires $`a=\Omega(1/\sqrt n)`$. It adds the visible constant $`an^2`$. The direct Gaussian lift with mean $`\sqrt{2\beta}(B+aI)^{1/2}(x\otimes x)`$ and identity covariance pays conditional KL to a standard Gaussian of $`\beta(F(x)+an^2)=\Omega(\beta n^{3/2})`$ uniformly by (8). That expense invalidates a small-budget argument using this particular reference. It gives no lower bound on mutual information or on the optimal address.

[Parallel Sampling from the Ising p-Spin Model, Theorem 1](https://arxiv.org/pdf/2607.12348#page=3) bounds parallel time and work at small inverse temperatures for its specified disorder. A fast sampler can use fresh randomness throughout. It need not be a finite list of product or quadratic laws. Conversely our proof gives no efficient construction or storage of the list. The transfer to a fixed list in (7) is the elementary second moment form of soft covering, related to [Cuff, Corollary VII.2](https://arxiv.org/pdf/1208.4415#page=16). The additional step here is the positive approximation (3) with controlled support for signed polynomials, used at small temperature before the list is fixed. No literature priority claim is made.

## Reproduction and scope

[The exact tests](j20-depend-quartic-address.py) independently invert the heat operator on the coefficients of the **exponential** by Gaussian moments, then take a formal logarithm. They check the log equation, initial values, degree and minimum time powers for 279 nonzero coefficients of a signed quartic with repetitions through order seven and 333 coefficients of a distinct-site monomial through order six. They also check 8176 quadruple expansions and 5760 product atoms, including deterministic coordinates. [Lean](j20-depend-quartic-address.lean) at trust zero checks the moving radius inequality, scalar coefficient rescaling, residual split, relative error rearrangement and list arithmetic with standard axioms. The analytic estimates, Gaussian probability bounds, empirical list existence and asymptotic conclusions are hand proofs. Independent review should especially test (5) at growing degree and the uniform cutoff error in (3). A matching comparison for interacting components needs either a cheaper list or a replacement for the product-mean argument.

From the repository root with `MATHLIB` pointing to a built Mathlib v4.19.0 checkout.

```sh
python3.13 -B metrics/information-dec20b/j20-depend-quartic-address.py
export PATH="$HOME/.elan/bin:$PATH"
file="$PWD/metrics/information-dec20b/j20-depend-quartic-address.lean"
(cd "$MATHLIB" && lake env lean --trust=0 -DwarningAsError=true "$file")
```
