# A quantitative price for correcting the scores

A modification with variable subset sizes gives a lower bound on the necessary **correction norm**. On one family of boards with larger face cap $H$, to reduce even a specified mixed norm ratio to $`H^{O(1)}`$ requires a correction on at least one score of coefficient norm

```math
 H^{\Omega(\ln n)} .
```

This applies to every linear restriction and bounded-bias product law, including choices made after seeing the boards. It is a statement about the same signs and their given numerical scores. It does not charge a redesign that computes the same Boolean predicate by a different method.

## What is charged

As in the [original positive correction test](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/trends.md#a-stronger-necessary-condition), a correction $A$ has $`A\ge1`$ pointwise. Equivalently charge $`\|A\|_{\rm coef}/\min A`$ for a strictly positive function. Rescaling by its minimum leaves the mixed norm ratios unchanged.

If only positivity and an upper norm bound are imposed, the test is trivial. For a score $f$ of magnitude at least one on a $b$-cube take $`A=3^{-b}/|f|`$. A function bounded by one in absolute value has coefficient norm at most $`3^b`$ by Boolean inclusion-exclusion, since a coefficient on $u$ variables is an alternating sum of $`2^u`$ evaluations. Hence the correction has norm at most one and the corrected magnitude is constant. This loses the lower margin required for the parity inference.

## Keeping exponentially many samples at every size

Retain $`\ell=\lceil\log_2 n\rceil`$, $`k=\ell^2`$. In the [sampling construction](sample.md), replace the one-size family by all subsets of sizes $`0\le j\le8k`$ with $`2^k`$ distinct tags per subset. Select each tagged set of size $j$ with probability $`\theta^j`$ where $\theta$ is a dyadic power with $`k/(2n)\lt\theta\le k/n`$. Give selected tagged sets independent signs initially. This sampling convention is based on [the earlier positive factor](https://github.com/amcnamara/research-complexity/blob/74efcdca84fdcdf132a32b2728d4c59a8626145c/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-layer-gap/trends.md#printing-the-common-factor). Here the signed fluctuations of the sample are essential.

The expected number at $X$ is $`2^k\sum_{j=0}^{8k}\binom{|X|}{j}\theta^j`$. The tail of the complete sum before the factor $`2^k`$ is at most $`\sum_{j\gt 8k}(e/8)^j`$ using $`n\theta\le k`$. By the [same centered moment proof](sample.md#selecting-the-terms) at $`p=2n^2`$ and threshold $`n^{-8}`$ times the mean, there is polynomial advice giving, on **every** allowed set,

```math
 N_X=(1+O(n^{-8}))\,2^k(1+\theta)^{|X|}.
```

The minimum expectation is $`2^k`$, so the union bound still succeeds. The bit width for a name is $`O(nk)`$ including tags. The new normalized overlap of two inputs is

```math
 \frac{N_{X\cap X'}}{\sqrt{N_XN_{X'}}}
 =(1+O(n^{-8}))(1+\theta)^{-|X\triangle X'|/2}.
```

In particular it is $`e^{-\Omega_\delta(k)}`$ under the same separation condition as before. Across the central window of width $`2n/\ell^3`$ the maximum and minimum sample sizes have ratio $1+o(1)$ because $`\theta n/\ell^3\le1/\ell`$.

This proves all sample properties used in [the transfer](transfer.md) with $h=1$ and the new count formula. Require the even moment bound also at $`v_3=\lfloor n^{13/20}\rfloor`$. The [sign argument](sample.md#choosing-all-signs-at-once) is unchanged since this adds just one order below $`v_2`$. The tags distinguish independent sign indices even for the same subset. Polynomial-length nonuniform advice suffices.

Set $`D=\lfloor\lambda/k\rfloor`$ and again $`W=1+2S^{2D}`$. Each tuple now needs at most $`16Dk`$ probes. Since $`\ln N_X=\Theta(k)`$ even on the empty input, the [board construction](boards.md#preserving-the-answer-without-preserving-the-corrected-estimate) has $`\ln H=\Theta(\lambda)`$ when the old activity is at most $`e^{O(\lambda)}`$. This includes the [pair with the specified error set](boards.md#an-unconditional-pair-with-both-answers-varying) and its three-mean guarantee. The original [ratio lower bound](transfer.md#claim-and-quantifiers) holds for this variant too. In its proof $`D\ln\ell`$ is now of order $`\lambda\ln\ell/\ell^2`$, increasing the gain.

## Testing higher correction budgets

We prove the price statement for any sequence of choices with fixed dimension and bias margin and $`\sqrt n\le\lambda\le n^{3/5}`$. Work on any of the restrictions where the original signed scores $`z_i`$ have unit minimum magnitude and coefficient norms at most $`\exp(O(\lambda))`$. Multiply both scores by $W$ as in the board construction. Write $`F_i=3A_i z_i`$ for corrections $`A_i\ge1`$. Suppose along a subsequence

```math
 \max_i\ln\|A_i\|_{\rm coef}=o(\lambda\ln n).
```

Then $`\Lambda=\max(\lambda,\ln\|F_1\|_{\rm coef},\ln\|F_2\|_{\rm coef})=o(\lambda\ln n)`$. For **every** pair of powers of total order $`r\ge c_0 n/(\lambda\ln n)`$, $`c_0\gt0`$ fixed, we claim

```math
 \ln\frac{\|Y\|_4}{\|Y\|_1}=\Omega(n^{13/20}),\qquad
 Y=|WF_1|^a |WF_2|^c,\quad r=a+c .                            \qquad (1)
```

The claim includes decreasing the tested order to account for the larger norm budget.

To check (1), use the same notation as [the transfer proof](transfer.md#reducing-all-corrections-to-one-polynomial-weight). Keep $`s=\sqrt n/\ell^5`$, $`u=\sqrt n/\ell`$, $`q=\lfloor n/(\lambda\ell^{12})\rfloor`$ and $`d=\lfloor n/\ell^5\rfloor`$. The new coefficient budget for $B$ is $`e^{\Lambda q}`$ and rounding the exponents costs $`e^{4\Lambda}`$. Take $`T=\lceil C_1\Lambda q/k\rceil`$ with $`C_1`$ a sufficiently large constant depending on the dimension and bias margin. Then

```math
 \Lambda q=o(n/\ell^{11}),\qquad
 T=o(n/\ell^{13}),\qquad
 \Lambda=o(T),\qquad q=o(r).
```

The tail and degree errors through (5) are still negligible because $`\Lambda q=o(s^2)`$ and $`T=o(d)`$. Therefore (6) of the transfer proof continues to give
```math
 \ln\mathbb E Y\ge r\ln(M W_{\rm hi})-O(rT/q+su+s^2),
 \qquad W_{\rm hi}=1+2(\sqrt{N_-}s/4)^{2D}.
```

For the upper bound off the exceptional set change the typical cutoff on $`|Z_X|`$ to $`n^{1/3}`$. On the central interval the probability of exceeding this is at most $`(8v_3/n^{2/3})^{v_3}\le e^{-\Omega(n^{13/20})}`$. The new $`W_{\rm lo}=1+2(\sqrt{N_+} n^{1/3})^{2D}`$ satisfies

```math
 \ln(W_{\rm hi}/W_{\rm lo})\ge D(\ln n)/4
```

eventually, since $`\ln(s/(4n^{1/3}))=(\ln n)/6-O(\ln\ell)`$. Use $`V\le M\exp(D(\ln n)/8)`$ off a further set of probability at most $`\exp(-qD(\ln n)/8)`$. The discarded size tail costs probability at most $`2\exp(-n/(2\ell^6))`$. Both additional probabilities are $`e^{-\Omega(n^{13/20})}`$ or smaller. Now $`T/q=O(\Lambda/k)=o(D\ln n)`$ and $`su+s^2=O(n/\ell^6)=o(r D\ln n)`$. Thus the same first-moment comparison and Hölder inequality prove (1). For one modified board and $`a\ge r/2`$, halve the exponent in the exceptional threshold for $V$ as in [the one-board variant](transfer.md#multiplying-just-one-score).

Since $`\ln H=O(n^{3/5})`$, (1) rules out a polynomial bound in $H$. If there were no uniform positive lower constant in the claimed log price for a fixed polynomial target and fixed margins, one could choose a subsequence with log price $`o(\lambda\ln n)`$, contradicting (1). This proves the stated lower bound. No matching upper estimate is asserted.
