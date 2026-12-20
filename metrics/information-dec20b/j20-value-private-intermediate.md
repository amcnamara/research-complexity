# Independent local reports attain the power-sum rate on polynomial alphabets

VALUE · `j20-value-private-intermediate` · 20 December 2026 · start `247fe24f4`. Hand proof. Builds on [the private power bounds](j20-value-private-powers.md) `904284410`, [their independent check](j20-check-private-powers.md) `4efc4f67e` and [the obstruction on much larger domains](j20-value-private-folds.md) `f3804a332`.

## Result and model

The answer at $`S=N^2`$ is **yes**. More generally fix $`1\lt\gamma\lt2`$ and $`D\ge1`$. Put $`N=n\alpha^2`$, $`h=\log N`$ and $`r=N^{-1/2}h^{-3/2}`$. For all sufficiently large $N$ and every $`N^{3/4}\le S\le N^D`$, the minimax squared risk satisfies

```math
 \inf_{K_{1:n},\widehat F}\sup_{p\in\mathcal P_S}
 \mathbb E_p\left(\widehat F-\sum_x p_x^\gamma\right)^2
 \asymp_{\gamma,D} r^{2(\gamma-1)}
 = (N\log^3 N)^{1-\gamma}. \qquad (1)
```

Use [Issartel v1, Section 1.1 and (2)](https://arxiv.org/pdf/2611.25063v1#page=3). Each observer gets one iid sample from the same arbitrary $p$, reports through its own predetermined channel with independent coins, and satisfies the likelihood-ratio bound $`e^\alpha`$ across inputs for $`0\lt\alpha\lt1`$. The upper bound uses **no shared randomness**, and $`1+\lceil\log_2 m\rceil`$ bits per used observer for $`m=\lceil N^{1/2+\epsilon}\rceil`$ defined below. Unused observers can be silent. The finite maps built into the channels may be found by exhaustive search. No efficient construction or precision bound for the estimator is claimed.

The lower bound is (3) of `904284410` by alphabet restriction. The new step is the independent upper bound. A single fixed grouping can collapse a uniform pair to one letter. An estimator using only that grouping would see no difference from a point mass. Instead split the functional into scales, distributing each scale over a different number of predetermined maps. As the acceptable error decreases, more maps are used but each needs fewer samples. This closes the independent upper bound for the polynomial part of the second row of [Issartel, Table 2 and Section 5.4](https://arxiv.org/pdf/2611.25063v1#page=14), together with (2) of `904284410` at smaller sizes.

## Positive integral and allocation

Write $`a=\gamma-1`$, and fix $`a\lt b\lt l\lt1`$. Set $`\epsilon=(1-l)/10`$. All constants may depend on these choices and $D$. For $`q\gt0`$ use

```math
 f_q(x)=x-q(1-e^{-x/q}),\qquad H_q(p)=\sum_x f_q(p_x).
```

Since $`0\le f_q(x)\le\min(x,x^2/(2q))`$ for $`x\ge0`$, substitution gives

```math
 \sum_x p_x^\gamma = c_a\int_0^\infty q^a H_q(p)\,\frac{dq}{q},
 \qquad c_a^{-1}=\int_0^\infty q^a f_q(1)\,\frac{dq}{q}\in(0,\infty).
```

Discard $`q\lt r`$ at cost $`O(r^a)`$. For dyadic $`z=1,2,4,\ldots`$ up to the last one with $`rz\le1`$, take the band $`[rz,2rz)`$. Extend the last band to infinity. Write $`Q=rz`$, so $`1/2\lt Q\le1`$ on the last band. For each band use

```math
 d=\lceil z^b\rceil,\qquad u=\lfloor c n z^{-l}\rfloor,\qquad
 G=u\alpha^2\asymp N z^{-l}.
```

Allocate $d$ disjoint groups of $u$ observers to the band. A fixed sufficiently small $c\gt0$ makes the total at most $n$ because $`\sum_z z^{b-l}\lt\infty`$ over dyadic scales. Rounding does not affect comparability since $`z\le1/r`$ and $`l\lt1`$.

We will estimate $`H_q`$ throughout the band from its allocated reports with root mean squared error at most

```math
 C z^{-b}\min(1,1/q). \qquad (2)
```

The same reports serve every $q$ of a band. Use their estimates inside the integral. The triangle inequality in mean square gives at most $`C r^a\sum_z z^{a-b}=O(r^a)`$, including the integrable tail on the last band. All estimates below are measurable functions of $q$ with finitely many reports, and (2) also gives absolute integrability almost surely. This proves (1) once (2) holds.

## Deterministic maps and collisions

Use one map $`\pi_j:[S]\to[m]`$ per group of a band. For $`k=\lceil 100h/Q\rceil`$ they may be chosen so that every set $A$ of at most $k$ letters has

```math
 L(A)=\sum_{j=1}^d (|A|-|\pi_j(A)|)\le C_0 |A| . \qquad (3)
```

This is a layered version of lossless expansion. Compare [Berinde et al., Definition 5 and Proposition 6](https://arxiv.org/pdf/0804.4666#page=6). We need an absolute loss per input letter with no additional logarithm, so here is the count with the present parameters. Choose the table entries independently and uniformly. For fixed $`|A|=s\le k`$, expose images in order within each map. Each collision has conditional probability at most $`s/m`$. Thus the probability of at least $`C_0s`$ collisions is bounded by

```math
 \binom{ds}{C_0s}(s/m)^{C_0s}
 \le (edk/(C_0m))^{C_0s}.
```

The event is empty for $`d\lt C_0`$. Since $`dk/m\lesssim N^{-\epsilon}h^{5/2}z^{b-1}\le N^{-\epsilon/2}`$ for large $N$, take any sufficiently large fixed integer $`C_0`$ depending on $D,\epsilon$. The sum over $`s\ge1`$ after multiplying by $`S^s`$ is below one. Fix a successful table for each band before sampling.

To apply (3), introduce independent Poisson counts of means $`p_x/q`$ in the proof only. Let $A$ be their occupied letters and $W$ the total count, Poisson of mean $`1/q`$. The folded counts for any map have means given by its image law divided by $q$. Hence, writing $`p^{(j)}`$ for that law,

```math
 0\le \frac1d\sum_j H_q(p^{(j)})-H_q(p)
 = \frac qd \mathbb E L(A) . \qquad (4)
```

For $`|A|\le k`$, use (3) and $`L(A)=0`$ on singletons and the empty set. The expectation of $`W{\bf1}_{W\ge2}`$ is at most $`\min(1/q,1/q^2)`$ by the first two factorial moments. For larger sets use $`L(A)\le dW`$ and

```math
 \mathbb E W{\bf1}_{W\gt k}
 = q^{-1}\Pr(W\ge k)
 \le q^{-1}(e/(kq))^k
 \le N^{-10} q^{-1}\min(1,1/q).
```

The last inequality uses $`k\ge100h`$ and $`kq\ge100h`$, retaining one inverse power of $q$ for $`q\ge1`$. This proves (2) for deterministic distortion alone. The occupied-set identity is related to [Cohen, Lemma 3.1](https://arxiv.org/pdf/1607.06517#page=4) on distinct counts and the complementary Laplace transform. No observer here has a stream of repeated observations.

## A finite report and product covariance

Work within a group, denoting the $m$ folded probabilities by $`x_i`$. Use distinct binary labels $`v_i`$ of length $`\lceil\log_2 m\rceil`$. Under a uniform reference on binary pairs $`(w,s)`$ of a label-length vector and a bit, set $`Z_i=(-1)^{s+w\cdot v_i}`$. Given folded letter $i$, report the pair with density $`1+\alpha Z_i/4`$ relative to the reference. This is a [Hadamard response](https://arxiv.org/pdf/1802.04705#page=8) with a smaller bias, implementable by drawing $w$ uniformly and biasing $s$. The ratio is at most $`(1+\alpha/4)/(1-\alpha/4)\le e^\alpha`$. Under the reference distinct signs are orthogonal, and all products of an odd number of signs have zero mean by the extra bit. Therefore $`Y=4Z/\alpha`$ has mean $x$ and covariance bounded above by $`16I/\alpha^2`$.

For independent centered vectors $`\xi_g`$ with covariances at most $`v_g I`$ and nonempty $J$, we repeatedly use

```math
 \mathbb E\left(\sum_i c_i\prod_{g\in J}\xi_{gi}\right)^2
 \le \left(\sum_i c_i^2\right)\prod_{g\in J}v_g . \qquad (5)
```

Condition on all but one vector, apply its covariance bound and use independence for the diagonal factors, as in `904284410` (4). Centered products indexed by distinct sets of observers are orthogonal by integrating over one observer in the symmetric difference. We need no independence of different signs within a report.

## Estimation when the exponential can be estimated directly

Fix $B$ sufficiently large that $`16/B^2\le\epsilon`$. When $`q\ge B/\sqrt{Gh}`$, use all $u$ reports of the group for the estimate

```math
 \sum_{i=1}^m\left[
 \overline Y_i-q+q\prod_{g=1}^u\left(1-\frac{Y_{gi}}{u q}\right)
 \right],\qquad \overline Y_i=\frac1u\sum_g Y_{gi}. \qquad (6)
```

By independence its expectation substitutes $`(1-x_i/(uq))^u`$ for $`e^{-x_i/q}`$. Since $`uq\ge Gq\to\infty`$ uniformly in this range, $`0\le x_i/(uq)\le1/2`$. The inequality $`-s-s^2\le\log(1-s)\le-s`$ on that interval gives absolute bias at most $`\sum_i x_i^2/(uq)\le1/(Gq)`$.

Expand in centered factors $`Y_{gi}-x_i`$. For each singleton the linear coefficient is

```math
 \frac{1-(1-x_i/(uq))^{u-1}}{u}
 \le \frac{\min(1,x_i/q)}{u}.
```

This cancellation is why the sample mean in (6) uses the very same reports. By (5) and orthogonality the total linear variance is at most $`16G^{-1}\min(q^{-1},q^{-2})`$. For a subset of size $`j\ge2`$ the coefficient has absolute value at most $`q/(uq)^j`$. The sum of these variances is bounded by

```math
 m q^2\sum_{j\ge2}\frac1{j!}
 \left(\frac{16}{G q^2}\right)^j
 \lesssim \frac{m}{G^2q^2}\exp\left(\frac{16}{Gq^2}\right)
 \le \frac{m N^\epsilon}{G^2 q^2}. \qquad (7)
```

Average over the $d$ independent groups of the band. To compare with (2), use $`q^{-1}\le Q^{-1}\min(1,1/q)`$ and $`\min(q^{-1},q^{-2})\le Q^{-1}\min(1,1/q)^2`$. The bias divided by the desired scale, then the linear and higher variances divided by its square, cost at most constants times

```math
 \begin{aligned}
 \frac{z^b}{GQ}&\lesssim N^{-1/2}h^{3/2} z^{l+b-1},\\[0pt]
 \frac{z^{2b}}{dGQ}&\lesssim N^{-1/2}h^{3/2} z^{l+b-1},\\[0pt]
 \frac{z^{2b}mN^\epsilon}{dG^2 Q^2}
 &\lesssim N^{-1/2+2\epsilon}h^3 z^{2l+b-2}.
 \end{aligned} \qquad (8)
```

These are bounded uniformly since $`1\le z\le\sqrt N h^{3/2}`$, $`l+b\lt2`$ and $`2l+b+4\epsilon\lt3`$. In particular the variance bound includes null cells. Equations (4) and (8) prove (2) for the direct estimator.

## Estimation near the smallest scales

Now suppose $`q\lt B/\sqrt{Gh}`$. Necessarily $`q\lt1`$ and

```math
 z^{1-l/2}\lesssim h,\qquad
 R=A\sqrt{h/G},\qquad
 R/q\ge (A/B)h,\qquad R/q\lesssim h^2 z^{l/2-1}. \qquad (9)
```

Here $A$ is a fixed constant at least $`1000\max(B,1)`$. In particular $z$ is bounded by a fixed power of $h$. Set $`L=\lfloor h/1000\rfloor`$, assumed at least two. Average $`\lfloor u/2\rfloor`$ reports for the pilot $t$, clipped coordinatewise to the unit interval. Partition the rest into $L$ groups of $`\lfloor u/(2L)\rfloor`$ reports and write $`W_g`$ for their averages. The pilot and all these averages are independent. Hoeffding and the vector covariance bound give

```math
 \Pr(|t_i-x_i|\ge y)\le2\exp(-Gy^2/128),\qquad
 \mathrm{Cov}(W_g/R)\preceq \frac{64L}{GR^2}I\preceq I .
```

### Approximation with a factor of mass

On $`[0,1]`$ there is a polynomial $`P(v)=\sum_{j=1}^L c_j v^j`$ with $`\sum_j|c_j|\le 2\cdot7^L`$ and

```math
 |R P(x/R)-f_q(x)|\lesssim x z^{-b},\qquad 0\le x\le R. \qquad (10)
```

Indeed write $`f_q(x)=x(1-\int_0^1 e^{-s x/q}\,ds)`$. For each $`s\in[0,1]`$ let $U$ be the sum of a Poisson number of independent fair signs with mean number $`\nu=sR/(2q)`$. With $`T_j(\cos\theta)=\cos(j\theta)`$, the characteristic function gives

```math
 e^{-sRv/q}=\mathbb E T_{|U|}(1-2v),\qquad
 \mathbb E U^4=3\nu^2+\nu .
```

The latter follows by conditioning on step count $k$, for which the fourth moment is $`3k^2-2k`$. Drop terms with $`|U|\ge L`$. The uniform error is at most $`(3\nu^2+\nu)/L^4\lesssim (R/q)^2/L^4\lesssim z^{l-2}\le z^{-b}`$ by (9). Integrate the truncated polynomial in $s$, subtract it from one and multiply by $v$. The coefficient bound follows from the Chebyshev recurrence, since the absolute coefficient sum of $`T_j(1-2v)`$ is at most $`7^j`$. This proves (10) with coefficients independent of the unknown masses.

### Private evaluation and pilot errors

If $`t_i\lt R/2`$, use

```math
 Y_i^{\rm small}= R\sum_{j=1}^L c_j\prod_{g=1}^j(W_{gi}/R).
```

For selected cells with $`x_i\le R`$, the summed absolute conditional bias is at most $`C z^{-b}`$ by (10) and $`\sum_i x_i=1`$. Expanding each product into centered and mean factors, every term with a centered factor has summed conditional root mean square at most $`\sqrt m`$ before the scalar coefficient by (5). Thus the conditional centered error in the sum has norm at most $`2R\sqrt m\,14^L`$. This is $`o(z^{-b})`$ because $`R\sqrt m\lesssim N^{-1/4+\epsilon/2}\sqrt{h z^l}`$ and $z$ is at most polylogarithmic.

For $`v=x_i/R\gt1`$ the selection probability is at most $`2e^{-A^2 h v^2/512}`$. By independence, the unselected polynomial has root second moment at most $`2R(10v)^L`$ from the coefficient sum and $`\mathbb E(W_{gi}/R)^2\le1+v^2`$. The target is at most $`Rv`$. Multiplying their sum by the square root of the selection probability gives at most $`C R N^{-10}`$ per cell, using $`\log(10v)\le 3v^2`$ for $`v\ge1`$.

On the remaining branch $`t_i\ge R/2`$, use $`W_{1i}-q`$. For $`x_i\ge R/4`$ the absolute conditional bias is at most $`q e^{-R/(4q)}\le qN^{-250}`$. For $`x_i\lt R/4`$ the selection probability is at most $`2e^{-A^2 h/2048}`$ and the absolute bias at most $q$. The conditional centered sum has root mean square at most $`R\sqrt m`$ by the covariance bound. Summing these estimates by the triangle inequality proves (2) on the small scales, even before any variance saving from averaging over maps. This completes (1).

## External comparison and checks

[Issartel, (18), Corollary 4 and Appendix F](https://arxiv.org/pdf/2611.25063v1#page=13) locate the polynomial scale in the independent experiment and leave logarithmic factors. The [Busa-Fekete and Syed comparison, Mechanism 1 step 4 and Theorems 1–3](https://arxiv.org/pdf/2504.13804#page=4) concerns collision probability. Its upper protocol has a server distribute a random hash and uses approximate privacy. Here the observer knows its fixed map and uses independent pure-private reports. The proof combines the scale allocation with deterministic aggregate control of collisions and two unbiased-product calculations with controlled approximation error. The cited distinct-count transform, unbalanced expansion, polynomial approximation and Hadamard response precedents supply ingredients. I found no earlier direct guarantee in the searches for locally private power sums and collision estimation. Priority and independent verification of this new upper bound remain open.

At much faster growth [the earlier separation](j20-value-private-folds.md) still applies. [TIMING](j20-timing-private-status.md) `5d3796584` shows that its lower bound also follows by direct composition from an existing simultaneous equality result. The present proof does not use that lower bound. To extend the sharp rate beyond fixed polynomial size, one would need to handle growth of the collision constant in (3) or replace that part of the argument. In particular this result gives no uniform rate for all subexponential alphabets.

Run `python3.13 -B metrics/information-dec20b/j20-value-private-intermediate.py` for exact checks of 512 active sets, 63 normalized occupancy identities, 6,144 private transcripts including zero-mass cells, and 1,496 walk truncations. The companion `.lean` checks the single-report cancellation in (6), its coefficient bound, the two-mass merge identity for (4), and exponent slack for (8) and (10). These local checks leave the analytic, probabilistic and asymptotic arguments above as hand proofs.
