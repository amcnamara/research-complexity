# A growing loss is affordable, even after deleting separate payments

**Author strengthening of [the contrast bound](contrast.md).** Use the same dense sign matrices, repeated tuples, column words $c(i,S,j,z)$ and contrast $\delta$. Assume $p\ge4$ and $pq\ge100$. Draw $A_i$ independently, each half the time empty and half the time a uniform subset. Independently use uniform signs $\sigma$. The following statistic measures how much a column still costs at a true tie after removing shared contributions. Its definition uses the actual nonnegative factors $f_\ell,g_\ell$ of [the paired table](variation.md).

For each tuple $A$, before seeing the signs, one may take **a different translation for each pair** $i,j$. Write $`z=z_{Aij}`$. Choose offsets $`a_{\ell,Aij}\ge0`$, independent of $S$, such that on at least three quarters of the subsets $S$ the following inequalities hold simultaneously for all coordinates,

```math
 g_\ell(c(i,S,j,z))\ge a_{\ell,Aij}.
```

For example take the coordinatewise minima over all $S$, or over any fixed three quarters of them. Use the clipped column values

```math
 b_{\ell,A}(i,S,j)=\big(g_\ell(c(i,S,j,z_{Aij}))-a_{\ell,Aij}\big)_+,
 \qquad G_{\ell,A}(i,S)=\max_j b_{\ell,A}(i,S,j).
```

Let $N_\ell$ be the number of distinct weak orderings of the entries of $`G_{\ell,A}`$ as $A$ varies. Fixing all translations and offsets by pair independently of $A$ gives $N_\ell=1$, even if every pair uses a different point. Define the residual at the original tie and its mean

```math
 R_{ij,A}(\sigma)=\sum_{\ell=1}^r f_\ell(A,\sigma)b_{\ell,A}(i,A_i,j),
 \qquad d=\mathbb E_{A,\sigma}\frac1{tq}\sum_{i,j}R_{ij,A}(\sigma).
```

Each residual is nonnegative and at most the actual added deficit at the chosen point. A factor with column value constant in $S$ can be removed entirely by its offset. In particular any separately factored addition can be discarded here, however large its support. The construction preserves exactly one charge per factor. The maxima, shifts and sampling in this definition are analytical tests on a representation.

**Tradeoff.** Write $K=\ln(4096rp(tq+2)/\delta)$. If $d\le p/64$ then for an absolute $c\gt0$,

```math
 \boxed{\displaystyle
 \sum_{\ell=1}^r (1+\ln N_\ell)
 + \frac{t r K^3 d}{p\delta^3}
 \ \ge\ c\,\frac{\delta^2tpq}{K^3}} .                                \qquad (25)
```

The rank term counts physical coordinates once. The other terms quantify the restrictions needed for the rank conclusion. There is no optimizer hypothesis, pointwise error bound or negative lift charge. Even at zero mean (20) remains useful because it needs only supports and allows smaller sign cells.

For fixed positive contrast, balanced sizes, and choices fixed by pair across all rows, this implies

```math
 r=\Omega\left(\frac{n^3}{\log^3 n+d\log^6 n}\right).                \qquad (26)
```

For polynomially many orderings per coordinate replace the first $\log^3 n$ in (26) by $\log^4 n$. We may assume $r\le n^3$ here since larger widths suffice. Both rates give a gain over $D\log D$ for $d=o(n/\log^7 n)$. Unit mean loss still gives the cubic benchmark up to logarithms.

Consequently at $r=O(D\log D)$ **every** fixed choice by pair and allowed offset removal leaves mean residual $\Omega(n/\log^7 n)$, also immediate if $d\gt p/64$. With zero offsets and one point maximizing the mean price this requires at least that much gap between mean support and support at the mean price. One segment with evaluation $`\pm L(X_{11}-\lambda)`$ can already give raw gap $L\delta$ by scaling, at two inequalities. The segment paid for by its own factors contributes zero to the stripped statistic. This is the reason to test the actual columns.

## The common shift on most queries

At a tuple and pair define $`D_{ij,A}(\sigma)`$ to be the actual added deficit of $`z_{Aij}`$ minus $`\sum_\ell f_\ell(A,\sigma)a_{\ell,Aij}`$. This number can be signed but is at most $`R_{ij,A}(\sigma)`$ because the original target is zero at $S=A_i$ and clipping can only increase the sum. If $A_i=\varnothing$, then simultaneously for every sign matrix and **at least three quarters** of the subsets $S$,

```math
 \sum_\ell f_\ell(A,\sigma)b_{\ell,A}(i,S,j)
      =\sum_{a\in S}(1+\delta\sigma_{aj})+D_{ij,A}(\sigma).           \qquad (27)
```

This follows directly from (21)'s target calculation, since the same translation and offsets are used for every $S$ and clipping is inactive on the indicated subsets. No size bound on negative shifts is necessary.

Keep tuples whose mean residual over pairs and signs is at most $p/2$. Omission probability is at most $2d/p$. At each kept tuple use the uniform cell

```math
 E=\left\{\sigma:\frac1{tq}\sum_{i,j}R_{ij,A}(\sigma)\le p\right\}.
```

Its measure is at least $1/2$, so $`|E|\ge2^{0.99pq}`$. Every residual on it is at most $tqp$. Temporarily use only pairs with $`\mathbb E_E R_{ij,A}\le p`$ and $A_i=\varnothing$. Normalize row coordinates by their maxima on $E$ as in (21). Dividing (27) by $p$ gives coefficient bound $tq+2$ by evaluation at a maximum. The sum of the coefficients weighted by the means of the normalized row functions is at most three by taking expectations. In (24) the left vector gains a fixed shift $`\mathbb E_E[D_{ij,A}\xi^j]/p`$ independent of $S$. Subtract this known shift in the decoding argument.

## Retain coefficients above a common threshold

In original coordinates the mass of a term in (24) now equals

```math
 \beta_{\ell,S,j}=\frac1p\,m_{\ell,A}\,b_{\ell,A}(i,S,j),
 \qquad m_{\ell,A}=\mathbb E_E f_\ell(A,\sigma).
```

In the local normalization take heavy threshold $`e^{-K}`$ and the same formulas for $\tau,k$ as in (24), using the new $K$. Write

```math
 H=2K/\tau^2,\qquad L=4rH/q,\qquad
 \gamma=\frac{\delta}{2^{18}KL}.
```

Each heavy coordinate is informative for at most $H$ columns. At least $q/4$ columns are good in the triangular argument and have at most $L$ informative coordinates in the whole dictionary, by counting pairs. Also $r\ge pq$ even with the addition. In the original table take all-empty $A$ and one translation, subtract the columns for $S=\varnothing$ from those for singleton $S$, and vary all signs to see ordinary rank at least $pq$.

For each temporarily selected pair at such a column, a uniform subset still requires an expected $\Omega(p/K)$ informative terms with $`\beta_{\ell,S,j}\ge\gamma`$. To check this, repeat the approximation of (24) on the subsets satisfying (27) when at most $k$ such terms occur.

* Drop the light coordinates as before at error at most $2\delta/(4096\sqrt p)$. Record the large informative terms by the same rounding with coefficients up to three. The first alphabet still has size at most $`e^{5K}`$.
* The weak heavy terms now have total mass at most three. The same averaging argument with three replacing two costs at most $\delta/(512\sqrt p)$, including when $k=0$.
* The remaining informative terms have total mass at most $L\gamma$. Their norm per vector is at most $`\sqrt{2K}`$. Record a second list of $k$ samples as in (24), with multiplier $L\gamma$ and zero available. For $k\ge1$ the error is at most $`L\gamma\sqrt{2K/k}\le\delta/(8192\sqrt p)`$. For $k=0$ take zero and use $p\lt256K$ for the same bound.

The total error remains below $\delta/(64\sqrt p)$. There are at most $\exp(7Kk)$ approximants, so the same reverse determination of the bits with exceptions still allows at most $`2^{p/2}`$ subsets. After also excluding the quarter where (27) may fail, a fraction at least $`3/4-2^{-p/2}\ge1/2`$ need more than $k$ terms.

The expected number of pairs eligible for this argument is at least

```math
 (t/2-2td/p)q/4-2tqd/p=\Omega(tq).
```

Indeed the first term counts empty selectors on kept tuples with the required columns, and the second bounds exclusions by the conditional mean test since the sign cell has measure at least $1/2$. Sum over these pairs, dividing by $H$ to cover reuse at different columns. Thus for the thresholded arrays

```math
 B_{\ell,A}(i,S)={\bf1}\{m_{\ell,A}G_{\ell,A}(i,S)\ge p\gamma\},
```

taken as zero on omitted tuples, the sum over factors and selectors of their expectations for uniform $S$ and random $A$ is $\Omega(tpq\delta^2/K^3)$.

## An adaptive threshold is affordable

For each factor write $`U=\sum_i\Pr_S[B_{\ell,A}(i,S)=1]`$ for uniform $S$ and $`J=\sum_i B_{\ell,A}(i,A_i)`$ for the actual hits. Both can depend on the entire tuple. For a fixed weak order the possible upper level sets are nested. For $x\gt0$, among level sets of that order with total uniform mass at least $x$ in the sum over selectors, take the smallest, skipping the order if none exists. This set is fixed before drawing $A$. Its hit count $Y$ is a sum of independent indicators with mean at least $x/2$. Therefore

```math
 \Pr[Y\le x/4]\le e^{x/4}\mathbb E e^{-Y}
       \le \exp(x/4-(1-e^{-1})x/2)\le e^{-x/16}.
```

Whenever $U\ge x$ the chosen level set contains this smallest set for its order. Hence $`\Pr[U\ge x]\le\Pr[J\ge x/4]+\min(1,N_\ell e^{-x/16})`$. Integrating yields

```math
 \mathbb E U\le4\mathbb E J+16(1+\ln N_\ell).
```

For the hits at a kept tuple each one uses at least $\gamma$ of the normalized mass for some $j$ at $S=A_i$. At each $i,j$ the entire such mass equals $`\mathbb E_E R_{ij,A}/p`$. Consequently

```math
 \sum_\ell\mathbb E J\le\frac{2tqd}{p\gamma}
       = O\left(\frac{trK^3d}{p\delta^3}\right).
```

The factor two uses $\Pr_\sigma[E]\ge1/2$ at kept tuples. Together these inequalities prove (25).

The [sparse single-edge estimate](../paired-slack/edges.md) uses different observations and a constant small mean on original zeros. The units differ since a column here can measure an entire dense column of payload weights. Arbitrary error depending on the queried subset need not obey (27). Large **mixed** residuals or sufficiently many orderings still evade the rank conclusion.

A caveat applies even to the stripped statistic. Split a separately paid coordinate with constant column value one into two coordinates with identical row functions and complementary column indicators of whether a particular left label belongs to $S$. This costs one more factor. Each new column value vanishes on half the subsets. Any offsets admissible on three quarters must be zero on both coordinates, so the entire payment survives until one recombines the two identical row functions. Hence a large residual on a presented factorization does not certify an intrinsic obstacle. A lower bound may apply (25) to **any** refactorization within the putative budget and exploit a cheap recombination if one is available.
