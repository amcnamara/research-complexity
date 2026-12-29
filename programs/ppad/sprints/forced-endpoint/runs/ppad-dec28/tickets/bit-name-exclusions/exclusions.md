# Large exclusions miss almost every seed

Fix the [printer parameters](printer.md) and one term at one core. In each of the $6k$ name slots $s$ let $`F_s`$ be the union of its forbidden sets of absolute legal background names. Define its total exclusion weight by

```math
\lambda=\frac1m\sum_s |F_s|.
```

If $`\lambda\ge z^{12}`$, the fraction of the list avoiding **every** exclusion of this term is $`o(m^{-a})`$, uniformly in the sets. The proof allows the sets to be chosen after the entire list is fixed. All probabilities below refer to uniform enumeration.

## Moment estimate

For $`2t_0`$-wise independent variables $`0\le Y_i\le U`$ with $`\mu=\sum_i\mathbb E Y_i`$, write $`Y=\sum_i Y_i`$. We use

```math
\mathbb E (Y-\mu)^{2t_0}
\le C_{t_0}U^{2t_0}\max(1,\mu/U)^{t_0}. \qquad (1)
```

Scale to $U=1$ and expand. Every summand with a singleton index vanishes. At most $`t_0`$ distinct indices remain, with each absolute centered moment of order at least two bounded by the original mean, using the variance bound and absolute deviations at most one. Summing over the finitely many partitions of the factors proves (1). In particular when $`\mu\le cV`$ with $`V\ge U`$, a deviation at least a fixed positive fraction of $V$ has probability $`O((U/V)^{t_0})`$ for fixed $c$. The usual relative version uses $V=\mu$.

## The catalog checks

For any fixed index, a zero multiplier has probability $1/m$. For a nonzero multiplier the uniform shift puts any one target in its affine subspace with probability $z/m$. The probability of unusability is at most $`1/m+(n+1+p)z/m=o(1)`$. Apply (1) to the number unusable at scale $r$.

Conditional on a particular usable entry, the remaining entries still have $`2t_0`$-wise independence, because the polynomial supply has one extra degree of independence. The probability that another usable entry intersects it is at most $`z^2/m`$ before any catalog checks. The expected number of such entries is at most $`rz^2/m=z^{-3}`$. Apply (1) at scale $r$ and take a union bound over the $r$ indices.

For any fixed nonzero mask, as a function of the uniform multiplier the restricted mask is uniform over the $h$-dimensional dual space. Indeed multiplication followed by the mask identifies the whole field with its binary dual by injectivity and equal dimensions. Restriction to the fixed index subspace is surjective. Hence the number annihilated before removing unusable entries has mean $r/z$. Use (1) at this scale and a union bound over the $m-1$ masks. The combined fraction discarded is at most

```math
O\big((1+r)r^{-t_0}+m(z/r)^{t_0}\big)=o(m^{-a}),
```

using $`r=m/z^5`$, $`z=2^{\lfloor b/100\rfloor}`$ and $`t_0=100d(a+5)`$. In particular subsequent high-probability results over unfiltered coefficients keep the same order of error on conditioning on acceptance.

## Mass outside the middle layer

For a catalog entry $i$ and output position $c$ write

```math
w_{ic}=\sum_{s\text{ at }c}\frac{|A_i\cap F_s|}{z},\qquad
W_i=\sum_c w_{ic},
```

setting these numbers to zero for unusable entries. There are six slots at a position so $`w_{ic}\le6`$ and $`W_i\le6m`$. Here $`A_i`$ denotes the actual set of low-bit labels in the entry. We first show $`\mathbb E W_i\ge\lambda/3`$ eventually.

Removing from the forbidden sets all names outside $`\Omega`$ costs at most $6p$ in $`\lambda`$, since the sets already consist of legal background names. For any remaining name $y$ condition on a nonzero multiplier and an affine subspace containing $y$. Every nonzero multiplier has the same number $z$ of such shifts. The subspace is then $`y+\alpha_i\iota(\{0,1\}^h)`$. Each of the $z-1$ nonzero differences is individually uniform over nonzero field elements. The probability of any invalid label is at most $`(z-1)(n+1+p)/(m-1)=o(1)`$. Thus each such $y$ contributes probability at least $`(1-1/m)(z/m)(1-o(1))`$ of inclusion in a usable entry. This proves the claim since $`p=O(z^2)`$ and $`\lambda\ge z^{12}`$.

By (1) the probability that $`\sum_i W_i\lt r\lambda/6`$ is $`O((m/(r\lambda))^{t_0})=O(z^{-7t_0})`$. But positions in the middle layer $D$ and anchors $H$ read a different alphabet. The loss on these positions must be bounded even though $D$ depends on the entries themselves.

Fix one usable entry $i$ and condition on its pair of coefficients. If $`W_i\ge z^6`$, the total weight at positions in $`H\cup A_i`$ is at most $`6(p+z)=o(W_i)`$. For a different entry $j$ put

```math
Y_j=\sum_{c\in A_j} w_{ic}
```

when usable and zero otherwise. The conditional bound is $`0\le Y_j\le6z`$, and $`\sum_{j\ne i}\mathbb E Y_j\le rz W_i/m=W_i/z^4`$. This only uses the individual inclusion upper bound $z/m$. Apply (1) at scale $`W_i`$. With failure probability $`O(z^{-5t_0})`$ the total from the other entries is at most $`W_i/4`$. Counting a repeated label several times here is safe. Take the union bound over all $i$. Discarding the entries with $`W_i\lt z^6`$ costs at most $`rz^6`$. It follows that

```math
\sum_i\sum_{c\notin H\cup D}w_{ic}
\ \ge\ \frac{r\lambda}{16} \qquad (2)
```

except on a fraction $`O(z^{-7t_0}+rz^{-5t_0})=o(m^{-a})`$ of catalogs. This argument conditions on a single catalog entry at a time, before the global checks.

## From expected hits to the list

Fix a retained catalog satisfying (2). First use the actual row selectors and **uniform independent** inner index bits. Write $Y$ for the total number of excluded slots hit at positions outside $`H\cup D`$. Each summand by record lies in $[0,3]$. By the [lower bound on index selection](printer.md#row-selectors), its aggregate mean satisfies

```math
\mu=\mathbb E Y\ge (8r)^{-1}
\sum_i\sum_{c\notin H\cup D}w_{ic}\ge\lambda/128 .
```

The records are $`2t_0`$-wise independent in this comparison. Apply (1) to their sum.

Now use the actual [inner list](printer.md#distinct-prints-and-the-inner-sample). Expand $`(Y-\mu)^{2t_0}`$ as products of centered record contributions, with centering at the preceding fixed means. For any fixed outer selectors a product uses at most $`6ht_0`$ index bits and has absolute value at most $`3^{2t_0}`$. Each assignment of these bits is an affine region, so the absolute change in this moment, averaged also over the selectors, is bounded by

```math
(2k)^{2t_0}3^{2t_0}2^{6ht_0}\beta=o(m^{-a}).
```

Here the bias price of the printer uses $`z\le m`$. The translation of the truth parameters does not affect index bits. On the event $Y=0$ the centered power equals $`\mu^{2t_0}`$. Dividing the moment bound by this number gives probability $`O(\lambda^{-t_0})+o(m^{-a})=o(m^{-a})`$. Combining with the catalog exceptions proves the asserted avoidance bound. This estimate ignores all truth predicates and record pins.
