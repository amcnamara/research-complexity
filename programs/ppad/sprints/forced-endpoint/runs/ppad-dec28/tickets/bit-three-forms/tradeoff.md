# What survives for arbitrary real weights

## Degree and magnitude can be separated

Let $f,g$ be real multilinear polynomials on an $N$-bit cube, each of degree at most $d$, with nonzero signs decoded by **any fixed Boolean table** to exact parity. Normalize each separately by its minimum absolute value. Put $`L=\max(1,\ln\|f\|_\infty,\ln\|g\|_\infty)`$ after this normalization. Then

```math
 d^3 L=\Omega(N^3/\ln^2 N).                                      \qquad (1)
```

Here degree and magnitude refer to the actual polynomials on this cube. The decoder may be oriented as in [the exact proof](grid.md#consequence-for-two-printed-boards). A projection or XOR up to complements requires $`2d\ge N`$ by orthogonality to parity. It remains to consider AND.

First $`dL=\Omega(N)`$ by the [normalized shifts](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/tradeoff.md#normalizing-before-multiplying). To see the degree version, give each score $u$ two polynomials $`\prod_{j=0}^{\lfloor L/\ln2\rfloor}(1\pm u/2^j)`$. At every input the polynomial with sign matching $u$ is positive and the absolute value of the other is at most one third as large. Use the factor with $`1\le |u|/2^j\lt2`$ for this ratio. Form the signed sum of the four products with signs given by the decoder. The three wrong terms have absolute sum at most $`(2/3+1/9)`$ times the correct term. Hence this polynomial of degree at most $`2d(1+\lfloor L/\ln 2\rfloor)`$ sign-represents parity. Its degree is at least $N$.

Suppose (1) fails along a sequence on which $`d^3L\ln^2 N/N^3\to0`$. Then $`L/\ln N\to\infty`$ by the preceding degree version. In [the grid proof](grid.md#parameters-and-slopes) keep $`c,A_0,\alpha`$ and use instead

```math
 K=cN/d,\qquad
 h=\left\lceil A_0\max(1,\sqrt{L/K},\alpha K/\sqrt N)\right\rceil .
```

Keep $s,r$ as functions of these parameters in (2) there. We have $`K^3/(L\ln^2 N)\to\infty`$ and hence $`K/\ln N\to\infty`$. Consequently

```math
 \alpha K/h\asymp
 \min(\alpha K,\alpha K^{3/2}/\sqrt L,\sqrt N)\to\infty .
```

Thus $s,r$ tend to infinity, with $`r\le N/2`$ by the last entry in the maximum defining $h$. The angular budget (3) still follows from $`h^2\ge10^{20} L/K`$. The degree condition for every half is now $`(3K/2)d\le e^{-1000}N`$. The restriction lemma needs only this degree inequality and the narrow range of powers from the grid rounding. The correlation and curvature contradiction is unchanged. This proves (1).

## Coefficient weights without integrality

Suppose instead that the original two real polynomials on an $n$-bit cube have membership coefficient sums in absolute value at most $H$, **after** scaling to margin one. A bound on the ratios of the sums to the margins is equivalent. No degree bound or common denominator is imposed.

Set $`N=\lfloor n/2\rfloor`$, $`D=\max(\sqrt N,\ln H)`$. Retain $N$ coordinates uniformly, fixing the rest to zero. The expected combined norm of surviving terms of original degree above $`10D`$ is at most $`2H\,2^{-10D}`$. On some common restriction their total norm is at most this, hence below $`e^{-4D}`$ eventually. Drop those terms. Both signs persist, their new margins are at least $`1-e^{-4D}`$, and the log magnitude after normalization is at most $`D+1`$. For exact parity, (1) gives $`D^4=\Omega(N^3/\ln^2 N)`$, and so $`\ln H=\Omega(n^{3/4}/\sqrt{\ln n})`$.

For the [original grouped test](forms.md), assume $`\ln H=o(n^{3/5})`$. Then the scaled truncated scores satisfy its hypotheses, since $`D+1\le N^{3/5}`$ eventually. Each of the three absolute weights, even the product, changes by a factor $`1+O(e^{-4D})`$ pointwise. Indeed the prior margins are at least one. Here rescale the truncated scores by dividing by the **common lower bound** $`1-e^{-4D}`$ regardless of any increase in their individual minima. Multiplying a whole score by any positive constant has no effect on the sign of its form. The cell indicators are identical. The [strict averaged gap](forms.md#selecting-one-family) is at least $`1/64-o(1)`$ of the averaged total mass. Thus the same partition average remains negative with the original real scores, and some actual partition works. This transfer charges coefficient sums relative to margin. It does not allow arbitrary real coefficients for free in a board print.
