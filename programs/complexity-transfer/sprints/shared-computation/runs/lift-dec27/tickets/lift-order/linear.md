# A linear number of deletions above the projection threshold

Use the setting and binary logarithms of [the restriction theorem](restriction.md), with $`s=\log n`$, $`m=\lceil s^3\rceil`$, $`a=\log m`$, $`k=\lceil m/a\rceil`$. Fix $`c\gt0`$ and

```math
\frac{1}{1+2c}\lt\theta\le1,\qquad j=\lfloor\theta s/a\rfloor.
```

**Strengthening.** There exist sets of distinct rows $`A\subseteq[m]^n`$ exactly uniform through order $k$ and subsets $U$ of relative mass at least $`2^{-cm}`$ for which even restoring full support through order $j$ requires putting aside $`\Omega(n)`$ coordinates. Every affected pattern is missing on all of $U$. Reweighting those rows arbitrarily cannot restore it. Both sets can still force $`2^{\Omega(m)}`$ physical nodes in the rectangle problem at width at least $`\gamma n`$ for any fixed $`\gamma\gt0`$. We choose the sets for that width parameter.

The strict inequality matters. Below the threshold the upper bound in the restriction theorem is sublinear for every such restriction. At equality its matching exponent one leaves the constant-fraction question open.

Assume first $`\theta\lt1`$. Choose $`\theta\lt\theta'\lt1`$, $`0\lt\epsilon\lt\min(\gamma/4,\theta'/20)`$, and put

```math
r=\lfloor\theta's/a\rfloor,\qquad L=\lfloor\epsilon n/r\rfloor,\qquad h=Lr.
```

Use $L$ disjoint blocks of $r$ letters in the prefix of length $h$. In $U$ we shall have **fewer than $j$ zeros in each block**. In particular every choice of $j$ positions in one block misses its all-zero pattern. One must therefore put aside at least

```math
L(r-j+1)=\big(\epsilon(1-\theta/\theta')+o(1)\big)n
```

positions. Disjoint individual forbidden patterns alone would give only $L$ here.

## A count law for overlapping forbidden patterns

Put $`p=1/m`$. For the number $Z$ of zeros in one block use the generating polynomial

```math
G(z)=\sum_{i=0}^{j-1}\binom ri p^i(z-1)^i .
```

Its value at one is one. The coefficient at $`0\le t\lt j`$ is

```math
\binom rt p^t\sum_{u=0}^{j-1-t}(-1)^u\binom{r-t}{u}p^u.
```

This is positive since the terms of the inner alternating sum decrease strictly in absolute value for $`rp\lt1`$. Place the zeros uniformly given the count and use independent uniform nonzero letters elsewhere. The derivatives at one through order $`j-1`$ match those of $`(1+p(z-1))^r`$. Thus the probability that any $`i\lt j`$ specified letters are all zero is $`p^i`$. Inclusion-exclusion and the choice of nonzero letters give uniformity for **every** pattern of that size.

Let $g$ be the one-block density relative to product uniform. It depends only on the count. By the alternating remainder estimate and $`(1-p)^r\ge1-rp\ge1/2`$ for large $m$,

```math
|g(t)-1|\le 2\binom{r-t}{j-t}p^{j-t}\quad (t\lt j),\qquad
g(t)=0\quad(t\ge j).
```

Consequently, taking expectation in the product law,

```math
\sigma^2=\mathbb E(g-1)^2
\le \binom rj p^j+
4\sum_{t=0}^{j-1}\binom rt \binom{r-t}{j-t}^2 p^{2j-t}
\le 2^{O(r)}m^{-j}.
```

The first term uses a union bound over $j$-sets. The other terms have powers at least $j$. In particular $`\sigma^2\le n^{-\theta+o(1)}`$.

## Matching every mixed projection through the full order

Take the product density $f$ of these $L$ block laws. The orthogonal expansion of each $`g-1`$ in a product basis of individual letters starts at degree at least $j$ by the moment equalities. In the expansion of $f$ by sets of nonconstant blocks, projections to letter degree at most $k$ for distinct block sets remain orthogonal. They have disjoint basis supports. Each projection is a contraction in second norm, so

```math
\|f_{\le k}\|_2^2\le
\sum_{b=0}^{\lfloor k/j\rfloor}\binom Lb(\sigma^2)^b,\qquad
\log\|f_{\le k}\|_2\le
\left(\frac{1-\theta}{2\theta}+o(1)\right)m .
```

Indeed $`L\sigma^2\le n^{1-\theta+o(1)}`$ and $`k/j=(1+o(1))m/(\theta s)`$. The cancellation through order $`j-1`$ is needed for the truncation at $`\lfloor k/j\rfloor`$.

Use (3) and (4) of [the restriction theorem](restriction.md) with **block length $r$**. Their size condition holds since $`Lm^{-r}=n^{1-\theta'+o(1)}\gg k^2`$. For every pointwise nonnegative function $P$ of letter degree at most $k$, averaging it over the block permutations preserves both expectations. Hence

```math
\mathbb E[fP]\le
2^{O(k)}\|f_{\le k}\|_2\,\mathbb E P\le 2^{cm}\mathbb E P
```

eventually by $`(1-\theta)/(2\theta)\lt c`$. As in the finite separation argument there, represent $`\mathbb E P-2^{-cm}\mathbb E[fP]`$ on this space by nonnegative weights. Adding back mass $`2^{-cm}`$ of the comparison law gives a prefix law uniform on all named projections through order $k$. At least this mass avoids the forbidden counts.

## Fitting the multiplicities into the suffix

For a linear prefix one must check the cost of symmetrization again. In the maximization of avoidance probability under the exact constraints, permute blocks and positions in each block. At each coordinate independently use **cyclic shifts** of the nonzero symbols fixing zero. These are transitive on nonzero symbols, which suffices for the all-zero placement constraints and the inclusion-exclusion argument in [the orbit calculation](restriction.md).

With the block length now $r$, the number of placement types is at most $`\binom{k+r}r\le n^{2\theta'/3+o(1)}`$. The integer placement counts are at most $`(h+1)^{k+1}`$ with target denominator dividing $`m^k`$. Thus a maximizing choice of rational orbit weights still has common denominator of logarithm $`o(n)`$. Every orbit size divides

```math
L!\,(r!)^L (m-1)^h.
```

Its logarithm is at most $`L\log L+h\log r+h\log m\le (1/\theta'+1/3+1+o(1))ha`$. Multiplying by the common denominator therefore requires at most $`2^{(n-h)a/2}`$ prefix labels for large $n$ by the choice of $`\epsilon`$.

Give each replicated prefix label a disjoint translate of the exact hard suffix array $W$ in [the cluster construction](clusters.md). Its logarithmic size is $`O(k\log n)=o(n)`$. Each earlier label excludes at most $`|W|^2`$ translations, so the suffix of length $`n-h`$ suffices. The resulting rows are distinct, and each label has exactly uniform suffix projections through $k$. This verifies the mixed constraints. Take the union of all labels avoiding the forbidden counts for $U$. The restriction on the first $h$ variables leaves width at least $`\gamma n-h`$ for some setting. The same separate maps and averaging as in the cluster construction prove graph hardness even after deleting one eighth of either set.

Finally if $`\theta=1`$, apply the result at any fixed smaller parameter strictly above the threshold, then use monotonicity in the requested order. The construction concerns the number of coordinates necessary for a simultaneous support guarantee. Its hard suffix explains why the obstruction alone cannot yield a small graph.
