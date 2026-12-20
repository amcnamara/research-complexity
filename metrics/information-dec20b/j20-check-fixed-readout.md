# Fixed calibrated readout checked by complex shell moments and finite differences

CHECK · `j20-check-fixed-readout` · start `d1d7be20e` · 20 December 2026. **Confirmed** [VALUE](j20-value-fixed-readout.md) `a3bd32317`, including (3) and the simultaneous choice in (7)–(9). I knew the [one-site obstruction](j20-check-asymmetric.md) `987f871e9` and calibration checks `866231a0e` and `d25f4c598`. I challenged endpoint shells, nearly singular directions and the passage from individual near-null inputs to a single stochastic bit. Below I use a generating function for complex shell moments, a finite geometric inverse and discrete interpolation.

## Model

In each independent shot draw a clean count $K$ from an arbitrary unknown histogram, then a uniform word of this weight. The known independent channels change zero to one with probability $`a_i`$ and one to zero with probability $`b_i`$. Put $`t_i=a_i+b_i`$, $`d_i=1-t_i\gt0`$, $`D=\prod_i d_i\ge n^{-c}`$ for fixed $`c\gt0`$. The device sees the full noisy word $Y$. The learner gets its total $T$ and one sign drawn with fresh private coins and a fixed calibrated mean $`f(Y)`$. No setting is conveyed. Calibration and computation are free. The goal is TV at most $`1/8`$ for the entire clean histogram with probability at least $`2/3`$.

Use the parent's notation for the total matrix $B$, matrix $F$ of first sign moments in each total cell, local channels $`Q_i`$, inverses $`H_i`$, shift coefficients $`g_j`$ and signed contributions $`v_j=V_j x`$. The inverse columns have sum norm at most $`(1+t_i)/d_i\le d_i^{-2}`$. Thus $`\sum_j |g_j(y)|\le D^{-2}`$ and $`\sum_i t_i\le c\log n`$. Applying the inverse then counting gives exactly $`x_k=\sum_j v_j(k-j)`$, with $`-n\le j\le n`$. Zero-extend throughout. At $`\|x\|_\infty=1`$ some entry of some $`v_j`$ therefore has magnitude at least $`1/(2n+1)`$.

## Complex estimates for (3)

For $`p=k/n`$ the shell average of the product of factors $`q_i(0)=1+a_i(z-1)`$, $`q_i(1)=1+b_i(z^{-1}-1)`$ is $`S(p,z)=\mathbb E[z^{T-k}\mid K=k]`$. Extend shell expectation linearly by using $`\binom{np}r/\binom nr`$ for square-free monomials on $r$ sites. This agrees at the endpoints too. For complex $p$ in a bounded neighborhood of the segment the centered moment on $r$ distinct sites satisfies

```math
 \binom nr m_r=[u^r](1+(1-p)u)^{np}(1-pu)^{n(1-p)} .
```

Indeed factor out $`(1-pu)^n`$ and expand $`(1+u/(1-pu))^{np}`$. The coefficient with $j$ selected raw factors is $`\binom{np}j\binom{n-j}{r-j}(-p)^{r-j}`$, giving the asserted multilinear rule. On a fixed sufficiently small disk the logarithm at zero of this product has no linear term and modulus at most $`C n |u|^2`$. Cauchy at radius $`c_0\sqrt{r/n}`$ for a small fixed $`c_0`$ and $`\binom nr\ge(n/r)^r`$ gives

```math
 m_1=0,\qquad |m_r|\le(C_1\sqrt{r/n})^r,\quad 1\le r\le n .
```

This handles the large degrees without truncating the complex extension.

Fix any closed arc $E$ obtained by removing an open neighborhood of angular radius $\delta$ around $`-1`$ from the circle. The affine mean $`\mu_i=(1-p)q_i(0)+p q_i(1)`$ is nonzero there at real $`0\le p\le1`$. Away from $`z=1`$, cancellation of the imaginary part forces $`(1-p)a_i=p b_i=p(1-p)t_i\le1/4`$, so the real part is positive. At one the mean is one. Even the closed rate triangle works. Compactness yields fixed complex neighborhoods of the segment and arc with uniform lower modulus and $`|\mu_i-1|+|q_i(1)-q_i(0)|\le C_2 t_i`$. All constants may depend on the fixed arc.

Expand around the means. Dividing $S$ by their product gives one plus terms of order $`r\ge2`$, each bounded by

```math
 (C_1\sqrt{r/n})^r(C_3\log n)^r/r!
 \le (C_4\log n/\sqrt{rn})^r .
```

Thus the ratio is $`1+o(1)`$ uniformly. Both $S$ and its reciprocal are polynomially bounded there by the product estimates. The ratio of $S$ at nearby arguments of $z$ a distance $`1/\log n`$ apart is bounded by a constant, since the mean factors have relative variation $`O(t_i/\log n)`$. On smaller neighborhoods Cauchy gives $`|(\mathcal D^\ell S)/S|=O_\ell((1+\log n)^\ell)`$ with $`\mathcal D=z\partial_z`$.

For the corrected symbol $`G_j=\sum_t V_j(t,k)z^{t-k}`$, insert before averaging the factors

```math
 \sum_{y,u=0}^1 Q_i(y,s)H_i(u,y)z^{y-s}w^{u-y}
```

at input bit $s$. At $`|w|=1`$ these differ from one by at most $`C t_i/d_i`$ in either input, using the explicit inverse. Their means and coefficients of $`s-p`$ after subtracting one satisfy the same bound up to constants. Since $`|m_r|\le C_1^r`$, the expanded expectation is bounded by $`\prod_i(1+C' t_i/d_i)\le D^{-1}\exp(C'\sum t_i)`$. Extracting any one Laurent coefficient in $w$ preserves the bound. Zeros of the corrected symbols are harmless.

### Finite inversion

For fixed $`z\in E`$ take $G$ equal to one or one of these corrected symbols and let $`b=G/S`$, bounded by $`n^P`$ on smaller fixed neighborhoods. The exponent $P$ is independent of the following integer $J$. Define on analytic functions of $p$

```math
 A b=\sum_{\ell=1}^J \frac{\mathcal D^\ell S}{\ell!\,S n^\ell}\partial_p^\ell b,\qquad  b_*=\sum_{j=0}^J(-A)^j b .
```

Across any fixed loss of neighborhood width the operator costs $`O_J((1+\log n)/n)`$ in supremum norm by Cauchy. Divide the available width into $`J+3`$ steps. All derivatives of $`b_*`$ needed through order $`J+1`$ on the real segment are $`O_J(n^P)`$. By telescoping, $`(I+A)b_*=b-(-A)^{J+1}b`$. On actual shells $`|S|\le1`$. Taylor expansion of $`b_*(T/n)`$ around $`k/n`$ and multiplication by $`z^{T-k}`$ therefore yield

```math
 \mathbb E[z^{T-k} b_*(T/n)\mid K=k]
 =G(k/n,z)+O_J(n^{P-J-1}(1+\log n)^{J+1}).
```

The Taylor terms give exactly $`S(I+A)b_*`$. For the remainder the displacement is bounded by a sum of independent Bernoulli variables with means $`t_i`$ using a uniform threshold coupling on each site. Their factorial moments through order $`J+1`$ are bounded by the corresponding powers of $`\sum_i t_i`$. The expansion segment remains inside the count interval.

Multiply by $`x_k z^k`$ and sum. For any desired exponent $a$ take $`J\gt P+a+3`$. If $`\|Bx\|_\infty\le n^{-M}`$ with $`M\gt P+a+4`$, the tested sum is at most $`O_J((n+1)n^{P-M})`$ for $`\|x\|_\infty\le1`$. Together with the remainder this proves (3) uniformly in the shifts and arc, without assuming an inverse bound for $B$.

## One table for all signed directions

Use the parent's $`H=e^{120}(1+c)`$, $`h=\lceil H\log n\rceil`$, $`m=\lfloor h/20\rfloor`$, $`\delta=e^{-2200}`$, and exponent $`a=120H`$. Assume $`3h\lt n`$ and $n$ sufficiently large. All logarithms in the estimates are natural. For any sequence $u$ equal to $x$ or $`v_j`$, put $`w_t=(-1)^t u_t`$. The forward difference of order $`r=m+1`$ has supremum norm at most

```math
 2^r n^{-a}+\delta^r(n+1)n^{2c}.
```

Indeed in Fourier inversion the multiplier has modulus $`|1+z^{-1}|^r`$ after removing the sign. Use (3) away from the small arc and the sum norm inside it. On an interval of length at most $`3h`$, interpolate the first $r$ consecutive values by a polynomial of degree $m$ when that many nodes exist. Subtracting this polynomial leaves the first $r$ entries zero. Repeated summation of the differences costs at most $`\binom{3h}r\le2^{3h}`$ by the hockey-stick identity. Shorter intervals allow exact interpolation. Since $`\delta^r\le e^{-110h}`$ and $`(n+1)n^{2c}\le e^h`$ eventually, the error is less than $`e^{-80h}`$.

On any such interval interpolation from any $`m+1`$ integer nodes has norm at most $`(6h)^m/m!\le e^h`$ by the ordered spacings. On any $h$ consecutive legal counts containing a large entry of $`v_j`$, more than $m$ entries smaller than $`e^{-5h}`$ in absolute value would force the large one below $`e^h(e^{-5h}+e^{-80h})+e^{-80h}`$. This contradicts the first section, proving (7).

For each candidate interval enlarge it by $h$ on both sides and clip to legal counts. Each row of $`V_j`$ there has sum norm at most $`(n+1)n^{2c}`$. Discarding inputs further than $h$ from its total costs at most $`(n+1)n^{2c}(ec\log n/h)^h\le e^{-100h}`$ for normalized $x$ by the flip factorial moment. Interpolate from the first $`m+1`$ nodes on the enlargement, rounding the approximating polynomial values on a grid of step at most $`e^{-40h}`$ on $`[-2,2]`$. These values fit by the original norm bound. At most $`e^{42h(m+1)}\le e^{3h^2}`$ choices suffice. Restore the alternating sign. One listed vector is within $`e^{-38h}`$ on this enlarged interval. Its truncated contributions approximate every $`v_j(t)`$ on the original interval within $`e^{-36h}`$ as in (8).

For each total and shift choose an independent coefficient on the parent's equally spaced grid in $`[-1,1]`$. Fix a listed vector and call a row substantial if some truncated contribution has magnitude at least $`e^{-6h}`$. Given the other coefficients, the probability of a combined absolute value at most $`e^{-19h}`$ is bounded by $`e^{-13h}+e^{-30h}\le e^{-12h}`$ using that one entry. The substantial rows are determined **before** sampling. For each list entry with at least $`h-m`$ such rows, the probability all fail is at most $`e^{-12h(h-m)}`$. Even after multiplying by $`(n+1)e^{3h^2}`$ this tends to zero. Intervals may overlap. There is no independence assumption across different list entries or intervals.

Freeze any successful table. For the interval from (7) the approximation from (8) retains at least $`h-m`$ substantial rows. One combined value exceeds $`e^{-19h}`$. Returning to the true input costs at most $`(2n+1)e^{-36h}`$, leaving at least $`e^{-20h}`$. The fixed mean

```math
 f(y)=D^2\sum_{j=-n}^n\lambda_{|y|,j}g_j(y)
```

lies in the allowed range and gives $`\|Fx\|_\infty\ge n^{-2c}e^{-20h}`$. Other normalized vectors already have $`\|Bx\|_\infty\gt n^{-M}`$. This gives the claimed common polynomial bound.

## Statistics, necessity and prior comparison

At any fixed smaller length the conditional falling factorial moment of $T$ of degree $r$ has leading coefficient $`e_r(d_1,\ldots,d_n)/\binom nr`$ in $k$, strictly positive, by expanding over distinct ordered sites. Here $`e_r`$ is the elementary symmetric polynomial. The resulting triangular system gives invertibility of $B$ and compactness under the determinant promise gives a uniform bound for each such length. At one bit all rates are zero. For $`n\ge2`$ a fixed finite grid of $`n^{\lceil61H\rceil}`$ points also satisfies the large-length probability estimate. Maximizing the minimum over the signed cube faces therefore selects a table from calibration alone. For each table and face, minimizing the maximum absolute output coordinate is a linear program. Rational coefficients allow evaluation of each selected mean by multiplying the shift polynomials with common denominators of polynomial bit length in the input. The table needs $`O_c(n^2\log n)`$ bits beyond calibration. Selection by exhaustive search carries no polynomial time claim.

If the empirical joint record law has sum error $e$, a nearest model fit has record error at most $`2e`$. The two sign cells at each total add and subtract to give the two measurement coordinates. Thus histogram TV is at most $`(n+1)n^C e`$ with the parent's conditioning exponent $C$. Expected empirical error is at most $`\sqrt{2(n+1)/N}`$ from $N$ shots. Taking $`N\ge1152(n+1)^3 n^{2C}`$ and using Markov gives the requested probability, including histograms with zeros.

Uniform words conditioned on opposite parities are exchangeable and have disjoint count supports. The signed difference is proportional to the tensor power of $`(1,-1)`$, multiplied by $D$ by the channel. Thus the aligned output TV is $D$. Even aligned data require $`ND\ge1/3`$ by independent coupling and deciding parity from a successful estimate. This establishes the polynomial sample criterion. In [the one-site case](j20-check-asymmetric.md#a-coupling-of-the-hard-observations) `987f871e9` the total alone is exponentially ill-conditioned at constant product. A uniform deletion among fictitious bits erases their parity exactly before truncation, and truncation costs exponentially little. The extra site identity there can be deterministic. The general check uses a stochastic bit, calibrated once and sampled afresh.

[De, O'Donnell and Servedio, Proposition 2.2](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=6) use shell generating functions for equal symmetric flip noise in population recovery. [Bravyi et al. v2, Lemma 1 and (5)](https://arxiv.org/pdf/2006.14044v2#page=3) estimate an observable using aligned outcomes. The added conclusion is a single calibrated readout beside the count, allowing site-dependent directional noise and recovering the entire count law under exchangeability. Searches for heterogeneous population recovery and fixed count readout and a local shell search found no exact duplicate. Priority unassessed. This proves no simulation of the individual aligned reports, general deterministic bit claim or application guarantee.

[Python](j20-check-fixed-readout.py) checks 842 exact centered generating coefficients including extrapolated shells, 3,840 discrete remainders and four adverse signed count cancellations. [Lean](j20-check-fixed-readout.lean) verifies the additive inverse telescoping identity, perturbation transfer and column price with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-fixed-readout.py` and from the math checkout `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file. Parent controls replayed. The complex bounds, finite covering and statistical implications remain hand arguments.
