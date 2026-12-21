# Joint calibration from total counts by time dilations

COINS · `j20-coins-joint-calibration` · 21 December 2026 UTC · start `a3a5abe4c`

## Decision

**Two bounded alphabets suffice together.** For fixed positive integer caps on the numbers of distinct damping rates and distinct efficiencies, polynomially many independent aggregate counts give uniformly vanishing Wasserstein-1 error for the ideal log spectrum with probability tending to one. No labels, locations, separation, independence between parameters, or restriction on which pairs occur is required. The number of shots has a fixed polynomial exponent depending on the caps. The proof gives existence, with no practical cost bound.

Use [the site equations](j20-coins-finite-damping.md) `818ff63f4`. A list of $n$ ideal transmissions $`0\le p_i\le n^{-1/2}`$ sums to one. The target is $`\sum_{p_i\gt0}p_i\delta_{-\ln p_i}`$ on the real line. Suppress the site index. The fixed damping $`\gamma\in[1,2]`$ and detection efficiency $`\eta\in[1/2,3/4]`$ enter as

```math
 z''+\gamma z'+4(\arcsin\sqrt p)^2 z=0,\qquad z(0)=1,\quad z'(0)=0,\quad  q_t=\eta(1-z(t))/2.
```

A shot after a common integer duration $`1\le t\le n`$ returns only the total of independent indicators with those probabilities. The design below is nonadaptive and uses fresh preparations. We charge all shots, with free computation.

The issue is that the offset and the decaying part of a single detected probability share the unknown efficiency. Taking powers at aligned times no longer directly extracts powers of the slow amplitude. We use all terms in a binomial expansion, including the shorter dilations. The algebra in Section 2 ensures stable inversion after taking a fixed number of derivatives, even in limits with coincident efficiencies.

## 1. Data and functions to compare

Let $E$ be twice the efficiency cap and $H$ twice the damping cap. For two lists let $`\Delta`$ mean first sum minus second sum. We may require, for **any fixed** integers $R,P$ chosen later,

```math
 \left|\Delta\sum_i(2q_{i,t})^k\right|\le O_{R,P}(n^{-P}),\qquad  1\le k\le R,\quad 1\le t\le n \text{ integer}. \qquad (1)
```

Indeed the [normalized factorial moment recursion](j20-coins-efficiency-alphabet.md) `da6f8eedd` expresses $`n^{-k}\sum_i q_{i,t}^k`$ as a fixed polynomial of the means of $`n^{-j}\binom{C_t}j`$ through $`j=k`$, where $`C_t`$ is the observed count. Estimate all these means to $`n^{-P-R}`$ using $`\lceil n^{2(P+R)+4}\rceil`$ repetitions per time. The variables lie in the unit interval. Chebyshev and a union bound give failure probability $`O_R(n^{-3})`$. Polynomial Lipschitz bounds on the unit cube and rescaling give (1) between the true list and a fit minimizing the maximum discrepancy to the estimated powers. The class is compact, a finite union over assignments to the allowed slots. Ties can be fixed for each possible data record.

For sufficiently large $n$ let $r$ be the smaller decay rate and $`v=1/\gamma`$. Then

```math
 r(\gamma-r)=4(\arcsin\sqrt p)^2,\qquad  w=\frac{rv}{1-2rv},\qquad z(t)=(1+w)e^{-rt}-w e^{-(\gamma-r)t}. \qquad (2)
```

As in [the damping proof (2)](j20-coins-finite-damping.md), $`p=r/(4v)+O(r^2)`$, $`\sum r=O(1)`$ and $`\max r=O(n^{-1/2})`$ uniformly. Include sites of zero transmission.

List the distinct pooled efficiencies, padding by repetitions to $`e=(e_1,\ldots,e_E)`$. Do the same for the pooled reciprocal damping values $`v_1,\ldots,v_H`$. Define polynomials $`c_{ka}(e)`$ by the remainder identity

```math
 X^{k-1}\equiv\sum_{a=1}^E c_{ka}(e)X^{a-1}\pmod{\prod_{i=1}^E(X-e_i)},\qquad k\ge1.
```

In particular $`\eta^k=\sum_a c_{ka}(e)\eta^a`$ for every allowed site. The first $E$ rows form the identity and the sequences in $k$ satisfy the order $E$ recurrence with characteristic polynomial $`\prod_i(X-e_i)`$.

The functions we seek to control are

```math
 U_{aj}(t)=\Delta\sum_i\eta_i^a w_i^j e^{-r_i t},  \qquad 1\le a\le E,\quad 0\le j\lt H .
```

Zeroth powers are one. Write $`[q]f(t)=f(qt)`$ for positive rational $q$, so $`[q][s]=[qs]`$. The following rows act on this vector of functions.

```math
 M_{k,aj}=\sum_{b=1}^k(-1)^b\binom kb c_{ka}(e)\binom bj [b/k]. \qquad (3)
```

They are the terms of amplitude degree below $H$ in $`\Delta\sum_i\eta_i^k(1-(1+w_i)e^{-r_i t/k})^k`$, apart from the constant term in time. We first handle the matrix itself.

## 2. A finite dilation identity

For each limiting efficiency tuple in the compact cube, on a neighborhood of that tuple there are finitely many rows and a matrix $B$ of finite sums of rational dilations with polynomial coefficients in $e$, satisfying

```math
 BM=\left(c(e)[1]+\sum_{q\lt1}c_q(e)[q]\right)I,\qquad |c(e)|\ge c_*>0 . \qquad (4)
```

Here and below a positive rational dilation can exceed one in $B$. Only the displayed scalar on the right has no dilation above one. A finite cover makes the row bound $R$, coefficient bounds, number of terms and maximum dilation uniform. We prove (4) rather than assume identifiability of separate amplitudes.

### Localization

Let $`\mathcal A`$ be the commutative algebra of finite formal sums of $`[q]`$, $`0\lt q\le1`$ rational, with coefficients in $`\mathbb R[e_1,\ldots,e_E]`$ and the multiplication above. For the limiting tuple $`e^*`$ take the maximal ideal given by evaluating the coefficient of $`[1]`$ at $`e^*`$ and setting smaller dilations to zero. This is a homomorphism to the reals. Localize at that ideal, then invert all dilation monomials.

We claim that the maximal minors of the rows (3) generate the unit ideal there. This suffices. Write one as a finite combination and clear denominators. In the original algebra this expresses $`[s]D`$ as a combination of minors, with $`D`$ having nonzero coefficient of $`[1]`$ at $`e^*`$. There are no zero divisors, by taking the largest dilation of a product. Multiply by $`[1/s]`$ and use the adjugate of each square submatrix, adding zero columns for unused rows, to obtain (4) with scalar $D$. Continuity gives the neighborhood.

Suppose instead that the ideal is proper. Take a prime over it and contract back to the local ring. The quotient by the contraction is a local domain in which every dilation monomial is nonzero. By [Stacks, Lemma 10.50.2](https://stacks.math.columbia.edu/tag/00IA) its fraction field admits a valuation ring dominating this domain. Write the valuation additively as $`\mathrm{val}`$, with zero assigned infinity. Every nonzero real has valuation zero, and the residues of $`e_i`$ are $`e_i^*`$. For $`0\lt q\lt1`$ the image of $`[q]`$ has strictly positive valuation because it belongs to the maximal ideal. Consequently $`\mathrm{val}([q])`$ is strictly decreasing in positive rational $q$, using ratios. No real-valuedness of the valuation is needed.

All maximal minors vanish in this field. Since there are only $EH$ columns, the rows have a common nonzero null vector $`u_{aj}`$. Scale so its minimum entry valuation is zero. For formal variables $k,b$ evaluated at positive integer rows set

```math
 P(k,b)=\sum_{a,j}c_{ka}(e)u_{aj}\binom bj,\qquad  S_l(k)=P(k,k-l),\quad 0\le l\lt H ,
```

using the binomial polynomial also at negative integers. All these values lie in the valuation ring.

### A unique term of lowest valuation

For each $l$, either $`S_l`$ vanishes identically or $`\mathrm{val}(S_l(k))`$ is constant and finite for all sufficiently large $k$. To see this let $`\chi(X)=\prod_i(X-e_i)`$. The sequence satisfies the monic recurrence with characteristic polynomial $`\chi^H`$ of degree $EH$. Indeed multiplying a sequence killed by $`\chi`$ of the forward shift by a degree $j$ polynomial in $k$ gives a sequence killed by $`\chi^{j+1}`$. Applying $`\chi`$ once leaves a sum of shifted sequences times polynomials of degree at most $`j-1`$, by subtraction of the unshifted polynomial multiplier. This proves the assertion by induction.

If the first $EH$ values are all zero the sequence is zero. Otherwise divide by an entry of minimum valuation among them. All subsequent normalized values lie in the valuation ring by the recurrence. Reduction gives a nonzero sequence satisfying the real recurrence with characteristic polynomial $`\prod_i(X-e_i^*)^H`$. Its entries belong to the finite-dimensional real span of its initial values inside the residue field. Apply a real linear functional nonzero on one initial value. The resulting real sequence is eventually nonzero. Indeed it is a sum of polynomials in $k$ times positive bases to the power $k$, with repeated roots combined. These solutions span by the recurrence and dimension count, since distinct positive bases and their polynomial factors are independent by leading growth. The largest surviving base dominates eventually. This proves the valuation assertion.

For at least one $l$ the eventual valuation is zero. Otherwise all the reductions would be identically zero by the preceding argument, since a unit among the initial values forces eventual valuation zero. For $`k=1,\ldots,E`$, the first rows of $`c_{ka}`$ then give vanishing of $`\sum_j\overline u_{kj}\binom bj`$ at the $H$ distinct arguments $`b=k-l`$. This forces all reduced coefficients to vanish, contradicting normalization.

Now take large $`k\ge H`$. For $`l=0,\ldots,H-1`$ the nonzero terms of the null equation

```math
 0=\sum_{l=0}^{k-1}(-1)^{k-l}\binom kl [(k-l)/k]\,P(k,k-l)
```

have valuations $`\lambda_l+\mathrm{val}([(k-l)/k])`$ with fixed finite $`\lambda_l`$. Two such valuations can tie for at most one $k$, since the ratio $`(k-l)/(k-l')`$ is injective in $k$ for distinct shifts and distinct dilation monomials have distinct valuations. For $`l\ge H`$ every term has strictly higher valuation than the term with $`\lambda_{l'}=0`$ among the first $H$, by the strict dilation ordering and integrality of $P$. Hence for all sufficiently large rows a unique term has smallest valuation, impossible in a zero sum. This proves (4).

The argument needs only eventual nonvanishing. An explicit row bound is possible at this step. A nonzero real exponential polynomial with positive bases and sum of polynomial dimensions at most $EH$ has at most $`EH-1`$ distinct real zeros. Divide by one exponential and differentiate to remove one polynomial dimension, then use Rolle's theorem inductively. Thus among rows $`k\ge H`$, more than $`H(EH-1)+H(H-1)/2`$ consecutive rows suffice in addition to using the fixed first $EH$ values to normalize each sequence. These first values are defined from the putative null vector, whether or not those rows were used in the matrix. We do not require an explicit derivative order or a sharp row bound.

## 3. Controlling the omitted amplitude powers

Fix the finite cover in (4). Choose an integer $`N\ge1`$ so large that on each patch

```math
 \sum_{q\lt1}|c_q(e)|q^N\le |c(e)|/2 . \qquad (5)
```

This is possible by using bounded coefficients and finitely many ratios. Choose a fixed integer $`P\gt N+H+3`$ for (1). All constants below may depend on the patches and these choices.

Set
```math
 Y_k(t)=\Delta\sum_i\eta_i^k(1-(1+w_i)e^{-r_i t/k})^k,\qquad  X(S)=\max_{a,j}\sup_{0\le t\le S}|U_{aj}^{(N)}(t)|.
```

We show, whenever $S$ is a fixed positive fraction of $n$ at most $n$,

```math
 \sup_{[0,S]} |(M U)_k^{(N)}|  \le C n^{-P}+ C n^{-1/4} X(S),\qquad 1\le k\le R. \qquad (6)
```

### Taking derivatives with integer data

For each fixed derivative order $h$, both $`Y_k`$ and $`U_{aj}`$ have derivatives on $`[0,n]`$ bounded by $`C_h n^{1-h/2}`$. Expand the binomial in $`Y_k`$ to see this from $`r_i=O(n^{-1/2})`$ and bounded coefficients.

Here is the interpolation estimate used twice. With step $`d\asymp n^{1/4}`$ and fixed integer $`m\gt l`$, choose $m$ consecutive equally spaced nodes within $`O_m(d)`$ of the evaluation point. For a smooth function $f$,

```math
 |f^{(l)}(t)|\le C_m d^{-l}\max_{\rm nodes}|f|  +C_m d^{m-l}\sup|f^{(m)}|. \qquad (7)
```

Indeed expand at $t$ through degree $`m-1`$ and interpolate that Taylor polynomial on the nodes in units of $d$. The rescaled nodes are bounded and spaced one apart, so the interpolation coefficients are bounded. The supremum only needs the interval containing all nodes and $t$.

Take $`d=k\lceil n^{1/4}/k\rceil`$ and use nodes $`d,2d,\ldots,\lfloor n/d\rfloor d`$. Choose the nearest consecutive group, including one-sided groups near endpoints. At these nodes (1) applies at the integer time $`t/k`$. The fast term in (2) changes the sum by $`O_R(n e^{-c_R n^{1/4}})`$, so $`Y_k`$ is $`O(n^{-P})`$ on the nodes. Use (7) with $`l=N`$ and sufficiently large fixed $m$ so the remainder is $`O(n^{-P})`$. This bounds $`Y_k^{(N)}`$ uniformly even near time zero.

Also apply (7) to $`f=U_{aj}^{(N)}`$ on $`[0,S]`$ with arbitrary real nodes at step $`n^{1/4}`$. For any fixed finite range of $`l\ge1`$, taking $m$ large enough gives

```math
 \sup_{[0,S]} |U_{aj}^{(N+l)}|\le C n^{-1/4}X(S)+O(n^{-P}). \qquad (8)
```


### Reduction without dividing by rate gaps

In $`Y_k`$ the time-constant term disappears after differentiation. Expanding $`(1+w)^b`$ in the other terms and using the efficiency remainders gives precisely (3) for degrees below $H$. For $`H\le l\le R`$, reduce $`X^l`$ modulo

```math
 \prod_{i=1}^H\left(X-\frac{v_i}{1-2rv_i}\right).
```

The remainder coefficients $`h_{lj}(r)`$, $`0\le j\lt H`$, are bounded analytic functions on $`|r|\le1/4`$ uniformly in the pooled values. Monic polynomial division uses only sums and products of bounded coefficients. Evaluating on an actual site and multiplying by $`r^l`$ gives the exact relation

```math
 w^l=\sum_{j=0}^{H-1}r^{l-j}h_{lj}(r) w^j . \qquad (9)
```

It extends to $`r=0`$. Each coefficient of $`w^j`$ vanishes at zero. Replace it by its Taylor polynomial through degree $`2P+4`$. The error after summing over sites and taking $N$ time derivatives is $`O(n^{-P})`$, since $`r\le Cn^{-1/2}`$ and derivatives of the exponentials only multiply by bounded factors. Every retained term carries a positive power $`r^a`$, hence corresponds up to sign to $`U^{(a)}`$ at the dilated argument after expansion of $`\eta^k`$. The arguments $`bt/k`$ are in $`[0,S]`$. Thus the $N$-th derivatives of the retained terms are controlled by (8), with the chain rule factor $`(b/k)^N`$. This proves (6).

### Absorption and finite iteration

Let $`Q\ge1`$ bound the dilations appearing in all matrices $B$ in the cover. Apply (4) and take $N$ derivatives on $`[0,S/Q]`$. The terms of dilation below one on the right of (4) cost at most $`|c(e)|X(S/Q)/2`$ by (5). On the left all arguments stay within $`[0,S]`$, and even the chain factors up to $`Q^N`$ are fixed constants. Moving the smaller terms to the left gives

```math
 X(S/Q)\le C n^{-P}+C n^{-1/4} X(S).
```

Start from $`X(n)=O(n)`$. After $`4(P+2)`$ steps, all using fixed positive fractions of the available interval, we obtain

```math
 X(\delta n)=O(n^{-P}),\qquad \delta=Q^{-4(P+2)}\gt0 . \qquad (10)
```

This argument uses derivatives of the slow functions as analytical intermediates. The actual observations in (1) are undifferentiated sampled totals.

## 4. From derivatives to the ideal log spectrum

On the pooled efficiencies the polynomial $`1-\prod_{a=1}^E(1-X/e_a)`$ is one, has zero constant term and bounded coefficients. Hence (10) controls $N$-th derivatives of $`\Delta\sum_i w_i^j e^{-r_i t}`$ as well. Put

```math
 x_i=nr_i,\qquad F_j(u)=\Delta\sum_i r_i v_i^j e^{-u x_i},  \qquad d=N+j-1,\quad 0\le j\lt H.
```

Multiply the derivative bound at $`t=nu`$ by $`t^d`$. Replacing $`w^j`$ by $`(rv)^j`$ costs $`O(\sum r_i^2)=O(n^{-1/2})`$ by (2) and boundedness of $`y^d e^{-y}`$ for $`y\ge0`$. Indeed $`t^d r^N(rv)^j=r v^j(ux)^d`$. Since $`P\gt d+1`$, this gives

```math
 \sup_{n^{-2/3}\le u\le\delta}|u^d F_j^{(d)}(u)|=O(n^{-1/2}). \qquad (11)
```

For clarity we detail the transfer from [the integrated derivative and endpoint argument (3)–(5)](j20-coins-finite-damping.md). The changes are the fixed endpoint $`\delta`$, derivative order $d$ and powers of $v$ starting at zero.

1. On the open right half-plane $`|F_j(u)|\le\min(C,2/(e_{\rm nat}\Re u))`$ with $`e_{\rm nat}=\exp(1)`$, by summing the mass bound or maximizing $`r e^{-nr\Re u}`$ site by site. By Montel's theorem every subsequence has a locally uniformly converging further subsequence. By (11) its limit has vanishing $d$-th derivative on $`(0,\delta)`$. The limit is zero, since any resulting polynomial decays to zero along the positive real axis. This gives compact convergence to zero including derivatives.
2. Put $`u_0=n^{-2/3}`$. The endpoint difference $`|F_j(u_0)-F_j(0)|`$ is $`O(n^{-1/6})`$ by $`\max x_i=O(\sqrt n)`$. For $`d\ge1`$, Taylor expansion at $`\delta`$ through degree $`d-1`$ has coefficients $`o(1)`$ and remainder $`O(n^{-1/2}\ln(\delta/u))`$ on $`[u_0,\delta]`$, integrating (11) against the Taylor kernel. Subtracting the expansion at $`u_0`$ bounds the polynomial difference by $`u\,o(1)`$. For $`d=0`$ apply (11) directly. It follows that $`F_j(0)=o(1)`$ and for each fixed $`B_0\ge1`$,
```math
 \int_{u_0}^{B_0}|F_j(u)-F_j(0)|\,\frac{du}{u}=o(1). \qquad (12)
```

3. Move atoms to $`-\ln\lambda_i`$ with $`\lambda_i=r_i/(4v_i)`$, retaining the weights $`p_i`$ and omitting zero modes. The movement costs $`O(n^{-1/2})`$ in Wasserstein-1 by (2). Integrate the absolute difference of $`\sum_i p_i\mathbf1_{\{sn\lambda_i\le1\}}`$ against $`ds/s`$, the survival formula on the line. Below $`u_0`$ both sums equal one. Above $`B_0`$ the tail costs $`O(1/B_0)`$ since each contributing weight is $`O(1/(ns))`$. On the remaining interval replace $`p_i`$ by $`\lambda_i`$ at integrated cost $`O_{B_0}(n^{-1/2}\ln n)`$.
4. Replace the step by a smooth cutoff $C_0$ transitioning from one to zero on $`[1,\exp(\epsilon)]`$, costing $`O(\epsilon)`$ after integration. Write $`y=\exp(-sx)`$. The smoothed term is $`rG(v,y)`$, where $`G(v,y)=C_0(-\ln y/(4v))/(4v)`$, zero near $`y=0`$. Its degree $b$ Bernstein polynomial in $y$ preserves the endpoint values zero and $`1/(4v)`$. The pointwise error is bounded by $`C_\epsilon y(1-y)/b`$ by the binomial variance and two derivatives. Its integrated cost is $`O_\epsilon(1/b)`$ since the integral of $`e^{-sx}(1-e^{-sx})`$ against $`ds/s`$ is finite independently of positive $x$.
5. Interpolate the polynomial's coefficients in $v$ on the distinct pooled reciprocal damping values, using powers $`0,\ldots,H-1`$. The coefficients are bounded independently of spacings for fixed $`b,\epsilon,H`$ by the Newton divided difference bound on the smooth functions, as in [the finite damping proof](j20-coins-finite-damping.md). The difference of sums becomes a bounded linear combination of $`F_j(\ell s)`$ for $`1\le\ell\le b`$. Subtract each $`F_j(0)`$ and apply (12) through $`bB_0`$. The combined constant subtracted is exactly $`\Delta\sum_i\lambda_i=O(n^{-1/2})`$ by the endpoint at $`y=1`$ and unit true mass. Thus its integrated cost also vanishes.

Taking $`B_0`$ large, $`\epsilon`$ small and then $b$ large proves the assertion for every sequence satisfying (1), hence uniformly. These last approximation choices do not change the shot exponent.

## Scope and verification

[Celardo et al., IV.A (10)](https://arxiv.org/pdf/1111.5443#page=4) specify damping. [Bzdak and Koch (18)–(19)](https://arxiv.org/pdf/1312.4574v2#page=3) correct factorial moments with local bin information. [Kambly et al. (14)](https://arxiv.org/pdf/1012.0750#page=4) give the power identity for the detected probabilities. The [single damping-alphabet result](j20-coins-finite-damping.md) aligns the powers of the imbalance, which cannot be accessed by dividing by a known efficiency here. The dilation identity and the reduction (9) are the additional steps in the joint setting. The targeted search found no matched joint guarantee. Priority is open.

[Python](j20-coins-joint-calibration.py) checks 24 formal dilation minors, including loss of the largest dilation in systems with coincident efficiency nodes, 1,110 power reductions and expanded rows, and 2,595 shifted interpolation and ratio tests. [Lean](j20-coins-joint-calibration.lean) checks the tie calculation, two-node extrapolation and reduction, scalar absorption and derivative scaling at trust zero with standard axioms. The general valuation argument, analytical inversion and statistical guarantee are hand proofs awaiting independent verification. No claim is made on optimal shot count, efficient implementation, or recovery of the calibration parameters themselves.
