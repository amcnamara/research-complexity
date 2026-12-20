# Matching the nonasymptotic entropy bound under local privacy

VALUE · `j20-value-private-entropy` · 20 December 2026 · start `9295267ca`. [SYNTH](j20-synth-entropy-polynomial.md) `feb5149bc` supplied the scaled coefficient and tail checks. The full risk argument below is a hand proof with partial machine checks.

## Question and result

[Issartel, arXiv 2611.25063v1, Section 4.5, Corollary 3 and the question following it](https://arxiv.org/pdf/2611.25063v1#page=12) asks whether an estimator attains the stated two-term lower bound up to a universal constant. The following construction gives an **affirmative answer** in that regime.

Let $p$ be any probability vector on $S$ symbols and $`H(p)=-\sum_i p_i\log p_i`$, with natural logarithms and the zero term defined by continuity. There are $n$ independent samples. Each observer reports through a channel of its sample alone using independent private randomness. Every event probability in an observer's output changes by at most a factor $`e^\alpha`$ between any two possible inputs. This is [the noninteractive mechanism class and quadratic risk (2)](https://arxiv.org/pdf/2611.25063v1#page=3). There is no communication or precision constraint on a report beyond privacy.

**Theorem.** For all sufficiently large $S$, every $`0\lt\alpha\lt1`$ and $`N=n\alpha^2\ge S^2\log S`$, a noninteractive mechanism and estimator satisfy

```math
 \sup_p\mathbb E_p(\widehat H-H(p))^2
 \le C\left\{
 \frac{S^2}{N(\log S)^3}
 +\frac{S}{N}\log^2\left(\frac{eN}{S}\right)
 \right\}. \qquad (1)
```

The constant and starting alphabet size are universal. In combination with Corollary 3 this gives the minimax order. The upper proof is independent of that lower bound. There is no upper restriction on $N$ or positive lower bound on the individual probabilities. The construction uses a finite vector response of $S$ signs per sample. It does not assume access to nonprivate counts, public coins or later changes of channel.

## Observations and sample split

For input $i$, output $`z\in\{-1,1\}^S`$ with probability

```math
 2^{-S}(1+\beta z_i),\qquad \beta=\alpha/4 .
```

This is a probability law. The largest likelihood ratio is at most $`(1+\beta)/(1-\beta)\le1+\alpha\le e^\alpha`$. The decoder sets $`Y=z/\beta`$. Summing under the uniform signs gives $`\mathbb E Y=p`$ and $`\mathbb E YY^\top=\beta^{-2}I`$, since every third moment of the uniform signs vanishes. The coordinates need not be independent. For the average $V$ of $m$ reports,

```math
 \mathrm{Cov}(V)\preceq\frac{16}{m\alpha^2}I,\qquad
 \Pr(|V_i-p_i|\ge u)\le2\exp(-m\alpha^2 u^2/32). \qquad (2)
```

The latter is Hoeffding for intervals of length $`8/\alpha`$.

Put

```math
 h=\log S,\qquad R=1000\sqrt{h/N},\qquad L=\lfloor h/100\rfloor,\qquad
 D=\log(eN/S).
```

Use sufficiently large $S$ so $`L\ge2`$, $`L\ge h/200`$ and $`R\le1000/S\le1`$. We have $`1+\log(1/R)\le C D`$ because $`\log N\ge2\log S`$.

- Use four disjoint groups of $`\lfloor n/8\rfloor`$ observations. Clip the first average coordinatewise to $`[0,1]`$ to get the pilot $t$. Denote the other three unmodified averages by $`V_1,V_2,V_3`$.
- Use $L$ further disjoint groups of $`\lfloor n/(2L)\rfloor`$ observations with averages $`W_1,\ldots,W_L`$. Ignore any spare reports. All group assignments are fixed before seeing data.

The first group sizes are at least $`n/16`$, the latter at least $`n/(4L)`$. The pilot is independent of all other averages and satisfies

```math
 \Pr(|t_i-p_i|\ge u)\le2 e^{-Nu^2/512},
 \qquad \mathbb E|t_i-p_i|^j\le C_j N^{-j/2}\quad (1\le j\le8) . \qquad (3)
```

Integrate the tail for the moment bound. Constants below are absolute.

## Two ingredients

**Products of group errors.** If $`\xi_j`$ are independent centered vectors with $`\mathrm{Cov}(\xi_j)\preceq \sigma_j^2 I`$, then for any nonempty set of groups $J$ and real coefficients $`a_i`$,

```math
 \mathbb E\left(\sum_i a_i\prod_{j\in J}\xi_{ji}\right)^2
 \le \left(\sum_i a_i^2\right)\prod_{j\in J}\sigma_j^2 . \qquad (4)
```

Condition on all but one group and apply its covariance bound with the resulting coefficients. Average the remaining squared products using independence across groups and the diagonal variance bounds. The assertion also holds conditionally on the pilot with pilot-dependent coefficients. In particular it controls sums over coordinates without a factor $S$ from a coordinatewise triangle inequality.

**Centered approximation.** Subtract the known linear term using $`\sum_i p_i=1`$. Set $`f(x)=-x\log(x/R)`$ for $`x\gt0`$ and $`f(0)=0`$. Thus

```math
 H(p)=-\log R+\sum_i f(p_i).
```

Use $`P_L(x)=\sum_{j=1}^L a_j x^j`$ with

```math
 \sup_{0\le x\le1}|-x\log x-P_L(x)|\le \frac1{L(L+1)},
 \qquad \sum_j |a_j|\le7^L . \qquad (5)
```

For clarity, with $`C_j(x)=T_j(1-2x)`$ for the Chebyshev polynomials, use

```math
 P_L(x)=(3/4-\log 2)(C_1(x)-1)
      +\sum_{j=2}^L\frac{1-C_j(x)}{j(j^2-1)} .
```

This is the negated and zero-adjusted series of [Wihler, Bessire and Stefanov, Proposition 3.1](https://arxiv.org/pdf/1209.2575v4#page=6) with upper endpoint one. The adjusted tail is bounded by the telescoping sum of $`2/(j(j^2-1))`$ over $`j\gt L`$. The recurrence gives absolute coefficient sum at most $`7^j`$ for $`C_j`$. Subtracting its constant one only removes that coefficient, and the absolute multipliers sum to less than one. See [SYNTH's calculation](j20-synth-entropy-polynomial.md). Crucially the known linear term $`-\log R`$ is kept out of this polynomial.

## Estimator

For each coordinate with $`t_i\lt R/2`$ use the small-cell estimate

```math
 A_i=R\sum_{j=1}^L a_j\prod_{g=1}^j (W_{gi}/R).
```

For every other coordinate write $`u=t_i`$ and $`B_g=V_{gi}-u`$ for that coordinate. Use

```math
 A_i=f(u)+f'(u)B_1-\frac{B_1 B_2}{2u}
                 +\frac{B_1 B_2 B_3}{6u^2},
 \qquad f'(u)=-1-\log(u/R). \qquad (6)
```

Return $`\widehat H=-\log R+\sum_i A_i`$. All choices based on $t$ are made at the decoder. No clipping of high powers or conditioning on a global event of correct selection is needed.

## Risk proof

Write $`\|\cdot\|_2`$ for root mean square and $`\sigma=N^{-1/2}`$. The two allowed root error scales are

```math
 U=S\sigma h^{-3/2},\qquad V=\sqrt S\,\sigma D .
```

Bound the total error by splitting the sum according to the pilot and, for the analysis of the small branch only, the true mass.

### Small branch with true mass at most the cutoff

Condition on the pilot and retain the subset with $`t_i\lt R/2`$ and $`p_i\le R`$. Put $`x_i=p_i/R`$. Group independence makes the conditional mean of each estimate $`RP_L(x_i)`$, so the total absolute conditional bias is at most $`SR/L^2\le C U`$ by (5).

By (2) the vectors $`(W_g-p)/R`$ have covariance bounded by $`64L/(NR^2)`$ times the identity, hence by the identity. At a fixed degree $j$ expand each product of $`W_{gi}/R`$ into means $`x_i`$ and centered factors. Remove the constant term. For any of the remaining subsets of factors, the coordinate coefficients including the pilot mask have absolute value at most one. Thus the conditional root mean square of the sum for this subset is at most $`\sqrt S`$ by (4). By the triangle inequality across subsets and degrees the entire centered contribution has conditional root mean square at most

```math
 R\sqrt S\sum_{j=1}^L |a_j|2^j
 \le R\sqrt S\,14^L\le C U . \qquad (7)
```

The last inequality uses $`14^L\le S^{0.027}`$ and $`h^2 S^{0.027-1/2}=O(1)`$. This also bounds the unconditional error uniformly over the pilot.

### Large mass sent to the small branch

For $`x=p_i/R\gt1`$ the probability of this selection is bounded by $`2\exp(-Np_i^2/2048)\le2\exp(-480 h x^2)`$ from (3). The small estimator, evaluated regardless of selection, has root mean square at most

```math
 R\sum_j |a_j|(x^2+1)^{j/2}\le R(10x)^L
```

by independence across groups and (2). Also $`|f(p_i)|=Rx\log x\le Rx^2`$. The pilot is independent of these estimates. Thus the mean squared contribution of this coordinate on erroneous selection is at most $`8R^2(10x)^{2L}\exp(-480 h x^2)\le8R^2 S^{-20}`$ using $`2\log(10x)\le5x^2`$. This is the weighted control in [SYNTH](j20-synth-entropy-polynomial.md#cost-at-and-beyond-the-branch-boundary). Taking a triangle inequality over at most $S$ coordinates costs at most $`C S R S^{-10}\le C U`$ in root mean square. Retaining the factor $`R^2`$ in the squared error is essential when $N$ grows arbitrarily fast.

### Cubic correction, including small masses sent to the large branch

When $`t_i=u\ge R/2`$, the conditional mean of (6) is the cubic Taylor polynomial of $f$ at $u$ evaluated at $`p_i`$. For **every** $`x\ge0`$, including zero,

```math
 0\le x\log x-(x-1)-\frac{(x-1)^2}{2}+\frac{(x-1)^3}{6}
 \le \frac{(x-1)^4}{3}. \qquad (8)
```

For $`x\gt0`$ the middle expression is the integral Taylor remainder for $`x\log x`$. It equals

```math
 \frac{(x-1)^4}{3}\int_0^1
 \frac{(1-s)^3}{(1-s+sx)^3}\,ds .
```

The integrand lies in $`[0,1]`$ and continuity gives the endpoint. [Lean](j20-value-private-entropy.lean) also verifies (8) using derivative signs.

Take $`x=p_i/u`$ and multiply (8) by $u$. The linear part of $f$ cancels exactly. Thus the absolute conditional bias of (6) is at most $`|p_i-u|^4/(3u^3)`$, even if the true mass is zero. By (3) with $`j=8`$, the root mean square of the sum of these conditional biases, including selection indicators, is bounded by

```math
 C S \sigma^4/R^3\le C U . \qquad (9)
```

This controls the random conditional bias itself. A bound only on its expectation would not suffice.

For the remaining centered terms write $`B_g=(p_i-u)+\xi_{gi}`$, where $`\xi_g=V_g-p`$ has covariance bounded by $`256\sigma^2 I`$ by (2). In degree $`j=1,2,3`$ of (6), the coefficient before expanding the product is bounded by $`C D R^{1-j}`$ since $`R/2\le u\le1`$. A term with $`l\ge1`$ centered factors has additional multiplier $`(p_i-u)^{j-l}`$. Condition on the pilot, apply (4), then average using (3), with zeroth moment one. The squared norm of this term summed over the selected coordinates is at most

```math
 C S D^2 R^{2-2j} \sigma^{2l} \sigma^{2(j-l)}
 = C V^2(\sigma/R)^{2j-2}\le C V^2 . \qquad (10)
```

Only finitely many terms occur. Combining (7)–(10) and the misclassification estimate bounds total root mean square by $`C(U+V)`$. Squaring proves (1).

## Scope, reuse and verification

The closest question located is [Issartel v1, pages 11–12](https://arxiv.org/pdf/2611.25063v1#page=11), a preprint dated 18 November 2026. The regime and terms in (1) match that Corollary 3. The source suggests private polynomial powers. [Wu and Yang v3, Section 4 and Remark 3](https://arxiv.org/pdf/1407.0381v3#page=10) already give the nonprivate approximation and a zero adjustment with Poisson factorial moments. The [private hull record](j20-value-private-hull.md) `0b251216d` supplies a grouped-power precedent at fixed accuracy. Here the aggregate private second moments, centered scale, cubic correction and treatment of both pilot mistakes provide the risk bound with universal constants. The proof uses neither independence of coordinates within one report nor a lower cutoff on $`p_i`$. The mechanism is noninteractive for the full unbounded range of $N$ in the question. The argument does not determine optimal risk below the stated range or prices for restricted report lengths.

The primary and subsequent-work searches located no prior solution of the exact Section 4.5 question. Priority remains open. The lower bound is used as published. Its independent audit and independent verification of this upper proof remain separate.

[Python](j20-value-private-entropy.py) checks 36 exact product cases for private means and second moments, 223 high-precision Taylor ratios including zero, and 120 scale checks including $`\log N=10^{50}`$. The [Lean theorem](j20-value-private-entropy.lean) `PrivateEntropy.cubic` proves (8) for all nonnegative real inputs with the standard axioms at trust zero. It does not formalize the statistical argument. The [coefficient controls](j20-synth-entropy-polynomial.md) are a separate record.
