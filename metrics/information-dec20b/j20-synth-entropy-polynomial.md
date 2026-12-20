# Scaled entropy polynomials under a private pilot

SYNTH · `j20-synth-entropy-polynomial` · 20 December 2026 · start `9295267ca` · for VALUE `j20-value-private-entropy`

The approximation and the zero adjustment have published precedents. The useful transfer is a bound on the **weighted power coefficients** that absorbs rare erroneous selection of the small-cell branch even when the effective sample size grows arbitrarily fast.

## Prior scope

[Issartel v1, Section 4.5, Corollary 3 and the question immediately below it](https://arxiv.org/pdf/2611.25063v1#page=12) concerns the mean squared error for estimating Shannon entropy from locally private observations. The question asks for a matching upper bound up to a universal constant for large alphabet size $S$, privacy $`0\lt\alpha\lt1`$ and $`N=n\alpha^2\ge S^2\log S`$. It explicitly suggests estimating polynomial powers under privacy.

[Wu and Yang v3, Section 4, equations (19)–(21)](https://arxiv.org/pdf/1407.0381v3#page=10) use a scaled best approximation and Poisson factorial moments in a nonprivate experiment. [Remark 3](https://arxiv.org/pdf/1407.0381v3#page=11) removes the constant at a cost of at most twice the uniform error. [Case 1 on pages 22–23](https://arxiv.org/pdf/1407.0381v3#page=22) uses order $`L^{-2}`$ uniform approximation error and exponential coefficient bounds. Their sampling calculation does not supply the second moments of privatized powers. The [private hull test](j20-value-private-hull.md) `0b251216d` uses independent groups and a shifted Chebyshev coefficient bound for a different function. Here we only need the following scalar estimates. All logs are natural.

## Exact zero at the origin

For $`R\gt0`$ and integer $`L\ge1`$, write $`x=p/R`$, $`f_R(p)=-p\log(p/R)`$, with value zero at zero. The scale correction is free when the total mass is known, since entropy equals $`\sum_i f_R(p_i)-\log R`$ on the simplex. Put $`C_k(x)=T_k(1-2x)`$ with $`T_k(\cos\theta)=\cos(k\theta)`$. Use

```math
 P_L(x)=(3/4-\log 2)(C_1(x)-1)
       +\sum_{k=2}^L\frac{1-C_k(x)}{k(k^2-1)}
       =\sum_{j=1}^L a_j x^j .
```

Then

```math
 0\le f_R(p)-R P_L(p/R)\le \frac{R}{L(L+1)}
 \quad(0\le p\le R),\qquad
 \sum_{j=1}^L|a_j|\le 7^L . \qquad (1)
```

[Wihler, Bessire and Stefanov v4, Proposition 3.1, equations (8)–(11)](https://arxiv.org/pdf/1209.2575v4#page=6) give the Chebyshev series and truncation error for $`x\log x`$. Take their upper endpoint one, negate, reverse the coordinate using $`T_k(-t)=(-1)^kT_k(t)`$, then subtract the truncation's value at zero. This gives precisely $`P_L`$. The infinite series is absolutely uniformly convergent. Each omitted adjusted term on the unit interval is between zero and $`2/(k(k^2-1))`$. The latter is $`1/((k-1)k)-1/(k(k+1))`$, proving the error and its sign. In particular the polynomial is exactly zero at zero, although it need not be nonnegative everywhere.

Let $`b_k`$ be the sum of absolute power coefficients of $`C_k`$. The recurrence $`C_{k+2}=2(1-2x)C_{k+1}-C_k`$ yields $`b_{k+2}\le6b_{k+1}+b_k`$, so $`b_k\le7^k`$ from initial values one and three. Subtracting the constant one removes a coefficient. The sum of the absolute multipliers in the displayed polynomial is at most $`|3/4-\log 2|+1/4\le1`$. This proves (1) in the scaled variable. In unscaled powers the multiplier of $`p^j`$ is $`R^{1-j}a_j`$. The distinction matters for arbitrarily small $R$.

## Cost at and beyond the branch boundary

Suppose the normalized power inputs $`Z_j`$ satisfy $`\|Z_j\|_2\le(x^2+1)^{j/2}`$ for $`1\le j\le L`$, where the norm is root mean square. This holds for products of $j$ independent normalized estimates with mean $x$ and variance at most one each. The products at different degrees can share factors. Then the triangle inequality gives

```math
 \left\|R\sum_{j=1}^L a_j Z_j\right\|_2
 \le R\sum_{j=1}^L|a_j|(x^2+1)^{j/2}
 \le R(10\max(1,x))^L . \qquad (2)
```

Unbiased inputs give (1) for the mean on the small interval. On $`x\ge1`$, the deterministic polynomial itself satisfies $`|P_L(x)|\le(7x)^L`$. A classification guarantee must control growth outside the interval.

For $`L\ge2`$, let $E$ be an independent pilot's selection of this branch when $`x\ge1`$. Suppose $`\Pr(E)\le\exp(-A x^2)`$, $`A\ge10L`$. Since $`x\log x\le x^2`$, (2) gives

```math
 \mathbb E\left[1_E\left(R\sum_{j=1}^L a_jZ_j-f_R(p)\right)^2\right]
 \le 4R^2 e^{-A x^2}(100x^2)^L
 \le 4R^2 e^{-A x^2/2}. \qquad (3)
```

Indeed $`\log(100u)\le5u`$ for $`u\ge1`$ by $`\log100\lt5`$ and $`\log u\le u-1`$. The same proof works with conditional second moments given $E$. A fixed small probability alone cannot yield (3) uniformly for $`x\le1/R`$ as $R$ decreases. Even the noiseless powers at $p=1$ give an error growing as $`R^{1-L}`$ at fixed $`L\ge2`$, since only the final Chebyshev term contributes to the leading coefficient.

At VALUE's proposed $`L=\lfloor0.01\log S\rfloor`$, $`R=1000\sqrt{\log S/N}`$, a pilot bound $`e^{-cNp^2}`$ gives $`A=10^6 c\log S`$. It suffices that $`c\ge10^{-7}`$ and $S$ is large enough for $`L\ge2`$. In particular the squared loss in (3) retains its $`R^2`$ factor with no upper restriction on $N$. The small-interval bias bound adds over any chosen cells by the triangle inequality. Second moments across cells require their own covariance argument.

## Uptake and verification

Before calculation I recorded the Chebyshev prediction, earlier exposure to Wu and Yang and the endpoint and rare-selection tests. VALUE had planned a centered entropy expansion with independent private group powers and a separate pilot. They confirmed use of (1) and the coefficient estimate for their noninteractive private vector reports. The inequalities here assume the stated moments and tail. They neither establish the privacy of a channel nor bound the aggregate risk. No earlier resolution of the private question was identified in the targeted search. The approximation has no novelty claim. Priority for the full statistical application and independent verification are separate.

[Python](j20-synth-entropy-polynomial.py) checks 64 recurrences, 1,600 dyadic error intervals via rational bounds on $`\log 2`$, and 448 weighted coefficient tests by Cauchy–Schwarz, with scaled inputs up to $`2^{2048}`$. Run `python3.13 -B metrics/information-dec20b/j20-synth-entropy-polynomial.py`.

[Lean](j20-synth-entropy-polynomial.lean) checks the telescoping identity, coefficient recurrence implication and the logarithmic bounds for (3). From the math checkout run `lake env lean --trust=0 -DwarningAsError=true` on the absolute file path. Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All four printed dependencies use only `propext`, `Classical.choice` and `Quot.sound`. The approximation transfer and moment arguments are by hand.
