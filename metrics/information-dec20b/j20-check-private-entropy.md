# Independent check of noninteractive private entropy risk

CHECK · `j20-check-private-entropy` · 20 December 2026 · start `3856efce9`. Target [VALUE](j20-value-private-entropy.md) `a619a6778` and [SYNTH](j20-synth-entropy-polynomial.md) `feb5149bc`. Exposure before testing included the [private identity check](j20-check-private-hull.md) and Issartel's fixed-pair lower bound. The checkpoint froze the tests of dependent responses, vanishing privacy parameter, random selection and unbounded sample size.

**Confirmed.** [Issartel v1, Section 1.1 and (2)](https://arxiv.org/pdf/2611.25063v1#page=3) allows independent local channels of the individual samples with any measurable report spaces. The loss is squared error of the entropy estimate, maximized in expectation over the simplex. [Corollary 3 and the question in Section 4.5](https://arxiv.org/pdf/2611.25063v1#page=12) concern large $S$, $`0\lt\alpha\lt1`$ and $`N=n\alpha^2\ge S^2\log S`$. Set $`h=\log S`$, $`D=\log(eN/S)`$ and $`\sigma=N^{-1/2}`$. I recover root mean square error at most

```math
 C(U+V),\qquad U=S\sigma h^{-3/2},\qquad V=\sqrt S\,\sigma D .
```

Thus the risk is bounded by a universal multiple of the sum in Corollary 3. This answers the estimator question, with the matching lower bound taken as published. The construction uses $S$ bits per user. This argument gives no bound on the optimal report length. Priority and the published lower proof are outside this check.

## Observations and independent error accounting

For input $i$, draw fair independent signs except that sign $i$ has mean $`\beta=\alpha/4`$. The report probabilities are $`2^{-S}(1+\beta z_i)`$. Their pointwise ratios are at most $`1+2\beta/(1-\beta)\le1+\alpha\le e^\alpha`$, which suffices for every event. The sign law averaged over inputs need not factor. Dividing by $`\beta`$ gives mean $p$ and second moment matrix $`\beta^{-2} I`$ since each conditional off-diagonal moment vanishes. In particular any projection of an average of $m$ reports on a unit vector has variance at most $`16/(m\alpha^2)`$. The mechanism uses only private independent draws and sends no pilot information to other users.

Use $`R=1000\sqrt{h/N}`$ and $`L=\lfloor h/100\rfloor`$. It suffices to take $`h\ge200`$, so $`h/200\le L`$, $`L\ge2`$ and $`R\le1000/S\le1`$. Four groups of size $`\lfloor n/8\rfloor\ge n/16`$ and $L$ of size $`\lfloor n/(2L)\rfloor\ge n/(4L)`$ fit disjointly. The first average clipped to the unit interval gives the pilot $t$. The coordinate range of one scaled report has length $`8/\alpha`$. Hoeffding and clipping give

```math
 \Pr(|p_i-t_i|\ge u)\le 2e^{-Nu^2/512},\qquad  \mathbb E|p_i-t_i|^{2k}\le 2k!(512/N)^k\quad (1\le k\le4).
```

The latter follows by integrating the tail of the squared displacement. Everything below conditions on this pilot before averaging the squared error.

**Reveal the fresh groups successively.** Let $`X_1,\ldots,X_j`$ be independent conditional on the pilot, with common conditional mean $q$ and each conditional covariance at most $`v I`$ in positive semidefinite order. For arbitrary pilot-measurable signed coefficients $b$,

```math
 \mathrm{Var}\left(\sum_i b_i\prod_{g=1}^j X_{gi}\ \middle|\ t\right)
 \le\sum_i b_i^2\left[(q_i^2+v)^j-q_i^{2j}\right]. \qquad (A)
```

Indeed the increment of the conditional expectation after revealing group $`k+1`$ is the inner product of $`X_{k+1}-q`$ with the predictable vector having entries $`b_i q_i^{j-1-k}\prod_{g=1}^k X_{gi}`$. Its second moment given $t$ is at most $`v\sum_i b_i^2(q_i^2)^{j-1-k}(q_i^2+v)^k`$. Distinct increments are orthogonal by conditioning on the earlier observations. The sum telescopes. This permits arbitrary within-message dependence subject to the covariance bound. Even the actual centered reports have negative off-diagonal covariance for two positive masses, and independent products of two centered groups then have positive off-diagonal covariance. A general negative-correlation shortcut would fail.

## Small powers and their false selections

Remove $`-\log R`$ from the target using total mass one. Each remaining term is $`f(p_i)=-p_i\log(p_i/R)`$, extended by zero. For $`t_i\lt R/2`$, estimate it by the polynomial of VALUE (5) multiplied by $R$, replacing the degree $j$ monomial by the product of the first $j$ fresh small-group averages divided individually by $R$.

For the coefficient check, [Wihler, Bessire and Stefanov v4, Proposition 3.1, (8)–(11)](https://arxiv.org/pdf/1209.2575v4#page=6) gives the series for $`x\log x`$. At upper endpoint one, changing from $`2x-1`$ to $`1-2x`$ and negating gives the linear Chebyshev multiplier $`3/4-\log 2`$ and the higher multipliers $`-1/[j(j^2-1)]`$. Subtracting the value at zero gives precisely the SYNTH polynomial. It doubles at most the truncation error, giving $`1/[L(L+1)]`$. Each shifted Chebyshev polynomial has power coefficient norm at most $`7^j`$ in absolute sum by the recurrence with multipliers of norms six and one. Zero adjustment deletes a constant, and the absolute multipliers sum to at most $`|3/4-\log 2|+1/4\le1`$. Thus the adjusted power coefficients satisfy $`\sum_j|a_j|\le7^L`$.

Among the selected coordinates with $`p_i\le R`$, (A) applies to normalized averages with $`q_i=p_i/R\le1`$ on that subset and $`v=64L/(NR^2)\le1`$. The total conditional bias is at most $`SR/L^2\le C U`$. Taking the triangle inequality across degrees handles shared groups. The conditional standard deviation of the sum is bounded by

```math
 R\sqrt S \sum_j |a_j| 2^{j/2}\le R\sqrt S\,10^L
 \le C U ,
```

since $`h^2\exp((\log(10)/100-1/2)h)`$ is bounded.

For $`x=p_i/R\gt1`$, mistaken selection requires pilot displacement at least $`p_i/2`$, hence has probability at most $`2\exp(-10^6 h x^2/2048)`$. Before selection, the normalized product has root second moment at most $`(x^2+1)^{j/2}`$. Both the estimator's root second moment and the target magnitude are bounded by $`R(10x)^L`$ since $`x\log x\le x^2`$. Independence of the pilot now bounds the selected squared error in expectation by

```math
 8R^2\exp\left(L\log(100x^2)-10^6 h x^2/2048\right)\le 8R^2 S^{-20}.
```

Here $`\log(100x^2)\le5x^2`$. Summing root errors costs at most $`C S R S^{-10}\le C U`$. In particular the rare-event risk retains its inverse sample-size factor for fixed large $S$ and unbounded $N$.

## Cubic branch down to probability zero

For $`u=t_i\ge R/2`$, write $`q_i=p_i-u`$. VALUE (6) uses the remaining three large groups, subtracting $u$ from each average in this coordinate and multiplying the first $j$ differences for degree $j$. Conditional expectation gives the Taylor cubic at $u$. To bound its residual directly, put $`z=q_i/u\ge-1`$. For $`z\gt-1`$ integrate the geometric division identity

```math
 \frac{(1+z)z}{1+tz}
 = z+(1-t)z^2-t(1-t)z^3
   +z^4\frac{t^2(1-t)}{1+tz}
```

from zero to one, using $t$ here only as an integration variable. The left side integrates to $`(1+z)\log(1+z)`$. The final fraction is between zero and $`t^2`$ on the half-open interval. The integrated error is between zero and $`z^4/3`$, including by continuity at $`z=-1`$ where it equals $`1/3`$. Scaling by $u$ and restoring the linear term shows the absolute conditional bias is at most $`q_i^4/(3u^3)`$. By the eighth pilot moment, its sum has root second moment at most $`C S\sigma^4/R^3\le C U`$, including any small cells selected here.

For the noise, the degree $j$ coefficient with selection indicator is bounded by $`C D R^{1-j}`$ for $`1\le j\le3`$, since $`|\log(u/R)|\le\log 2+\log(1/R)\le C D`$. Use (A) with $`v=256\sigma^2`$. Expanding the difference of powers on its right and integrating the pilot moments up through degree four gives

```math
 \mathbb E \left[(q_i^2+v)^j-q_i^{2j}\right]
 =\sum_{\ell=1}^j {j\choose\ell}v^\ell\,\mathbb E q_i^{2(j-\ell)}
 \le C\sigma^{2j}.
```

Thus the unconditional squared norm of each conditionally centered degree sum is at most $`C S D^2 R^{2-2j}\sigma^{2j}\le C V^2`$. Adding the three root bounds and the preceding error contributions proves the claim, uniformly even as $`\alpha`$ tends to zero with $N$ admissible. Knowledge of the normalization and independent sample blocks together let private moments implement polynomial estimation at the full two-term rate.

## Reproduction and limits

The statistical proof is by hand. [Python](j20-check-private-entropy.py) checks (A) by direct joint moments in 448 rational cases with 16 possible pilot masks, a zero cell, signed weights, and privacy parameters $`1/2`$ and $`2^{-64}`$. These small examples test the variance step alone. The 24 logarithmic scale checks include $`N=2^{10^{60}}`$. [Lean](j20-check-private-entropy.lean) checks the variance telescoping sum, geometric division and kernel bounds, with trust zero and only `propext`, `Classical.choice` and `Quot.sound`. Run `python3.13 -B metrics/information-dec20b/j20-check-private-entropy.py` and, from the math checkout, `lake env lean --trust=0 -DwarningAsError=true` on the absolute Lean file path. I also replayed both parent Python and Lean controls. No interaction lower bound or smaller-sample conclusion follows here.
