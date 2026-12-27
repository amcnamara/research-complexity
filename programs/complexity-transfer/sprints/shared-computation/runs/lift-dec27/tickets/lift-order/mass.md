# How large can a narrow cluster be?

Fix $`k\le h\le m\lceil\log m\rceil`$ named positions and a list of $w$ allowed addresses at each, with $`1\le w\le m/2`$. Put $p=w/m$. A cluster is any subset of rows meeting all these lists. Different clusters in a cover may choose different positions and lists. Use the ticket parameters $m,k$ and binary logarithms. The following estimates are uniform over this range.

## Exact projections

The largest possible fraction of the domain in **one** such cluster is exactly the largest probability $`M(h,k,p)`$ that $h$ Bernoulli variables of mean $p$, independent through order $k$, are all one. In particular, up to an additive $`O(k)`$ in the logarithm,

```math
-\log M(h,k,p)
=\max\left\{k\log(1/p),\ \frac k2\log\frac{h}{kp}\right\}+O(k). \qquad (1)
```

The equality of the optima holds even when requiring a **set** of rows of logarithmic size $`\Theta(k\log n)`$ on which the full graph lower bound holds, also on the extremal cluster separately. Here full means $`2^{\Omega(m)}`$ for every linear subcube width clause search with all tables, arbitrary binary covers and reuse. This is a statement about existence of such maximizing sets.

The moment problem itself is classical. See [Peled, Yadin and Yehudayoff, v3, Theorem 1.1, Corollary 1.2(3) and Claim 4.2](https://arxiv.org/pdf/0801.0059v3) for stronger comparisons in their range and [Berend and coauthors](https://arxiv.org/abs/2407.18688) for exact regimes. We give the coarser estimate needed here directly, including the transition between the two terms.

**Realize the optimum with distinct rows.** Membership indicators give the upper bound. Conversely symmetrize an optimizing bit law by permuting positions. Its count $Z$ of ones has the first $k$ moments of $`X\sim\mathrm{Bin}(h,p)`$. Conversely these moments suffice. Given the count, distribute successes uniformly. Any pattern of length $j$ with $i$ ones has probability given by the expectation of $`(Z)_i(h-Z)_{j-i}/(h)_j`$ in falling factorials. For $`j\le k`$ this agrees with the binomial expectation.

Take a maximizing count law with at most $`k+1`$ atoms. Indeed, on more atoms there is a nonzero signed perturbation preserving these moments and total mass. Optimality forces zero change in the objective. Move until one atom disappears and repeat. Each atom probability equals the expectation under $X$ of the corresponding Lagrange basis polynomial on the support. Its denominator divides $`m^k h!`$ since the denominator at node $i$ divides $`i!(h-i)!`$ and the binomial factorial moments of orders up to $k$ have denominators dividing $`m^k`$.

At a successful position choose a uniform address from the list, otherwise from the complement, with independent draws conditional on the indicators. This gives exact projections through order $k$. All prefix probabilities have common denominator dividing

```math
m^k(h!)^2 w^h(m-w)^h .
```

Indeed the factor for choosing a success set is $`\binom hi`$, which divides $h!$. The displayed integer has logarithm $`O(h\log m)=o(k\log n)`$. Treat each copy of a prefix at that denominator as a separate label. Use a disjoint translate of the same exact, hard suffix array for each label as in [the cluster construction](clusters.md). Its disjointness and size estimates still apply. This gives the required distinct rows with full joint projections. The cluster contains whole labels. Restricting to any one label gives the claimed graph bound by fixing the prefix tables to a width-preserving Boolean setting, just as there. This works also after erasing an eighth of the cluster by averaging.

**Upper bound on the fraction.** The first $k$ coordinates give $`M\le p^k`$. Put $`j=\lfloor k/2\rfloor`$. Products of the centered and standardized indicators on sets of size at most $j$ are orthonormal by exactness. At the all-one point the sum of their squared values is

```math
H=\sum_{i=0}^j\binom hi ((1-p)/p)^i.
```

Weight each basis function by its value there and sum. The resulting function has second moment $H$ and value $H$ at that point, so $`M\le1/H`$. The last term alone gives (1) in the required direction since $`\binom hj\ge(h/j)^j`$ and rounding costs $`O(\log m)`$.

**Lower bound on the fraction.** When $h=k$ use the product law. Otherwise take $`k+1`$ equally spaced integer nodes $`z_i=z_0+is`$ for $`0\le i\le k`$ below $h$. Interpolation at $h$ gives coefficients

```math
c_i=\prod_{j\ne i}\frac{h-z_j}{z_i-z_j},\qquad
|c_i|\le\frac{h^k}{s^k i!(k-i)!}\le \left(\frac{2 e h}{sk}\right)^k .
```

Increase the binomial mass at $h$ by $`\Delta`$ and subtract $`c_i\Delta`$ at each node. This preserves total mass and all required moments. We may take $`\Delta=(sk/(2 e h))^k\min_i\Pr[X=z_i]`$.

Write $`\mu=hp`$. For $`\mu\le16k`$, take nodes zero to $k$ with spacing one. Each point has mass at least $`\exp(-2\mu)\min(1,\mu/k)^k`$ by the elementary binomial lower bound. This gives $`\Delta\ge2^{-O(k)}p^k`$. For $`\mu\gt16k`$, take $`s=\lfloor\sqrt{\mu/k}\rfloor`$ and $`z_0=\lfloor\mu\rfloor`$. The nodes lie below $h$ since $`p\le1/2`$. Each has probability at least $`2^{-O(k)}`$. Indeed for $`q=z_i/h`$ its probability in the binomial with mean $`hq`$ is at least $`1/(h+1)`$ by the mode property. Switching back to $p$ multiplies this by $`2^{-hD(q\Vert p)}`$, with $`hD(q\Vert p)\le(\log_2 e)(z_i-\mu)^2/(hp(1-p))=O(k)`$ by the logarithm bound. Thus $`\Delta\ge2^{-O(k)}(kp/h)^{k/2}`$. This proves (1).

## Only an upper factor, even near uniformity

Under a fixed upper factor $C$ the fraction in one cluster is at most $`Cp^k`$ by summing over the lists in $k$ positions. This bound has the right exponential rate for **covering the entire domain**. There are near-uniform sets partitioned into just

```math
L=\lceil n^4 p^{-k}\rceil
```

equal clusters on these $h$ positions. Each projection atom through order $k$ is within a factor $`1\pm o(1)`$ of the uniform atom. Each cluster retains the same full graph lower bound, including an eighth of erasures. Hence even requiring a vanishing relative error permits a cluster of fraction $`p^k 2^{-o(k)}`$.

To construct them, independently choose $L$ boxes by taking a uniform $w$-subset at each position. Each named prefix pattern on $`j\le k`$ positions lies in an expected $`Lp^j\ge n^4`$ boxes. By multiplicative Chernoff with relative error $`n^{-1/2}`$ and a union bound over at most $`(1+m)^h`$ choices, fix boxes meeting every count. Picking a uniform box and independent uniform letters within its lists thus gives the required prefix projections in expectation.

For each box take $`n^3m^k`$ independent rows with such a prefix and an independent unrestricted uniform suffix. The second concentration and disjointness argument in [clusters.md](clusters.md) works directly. The mean for every full pattern through order $k$ is at least $`(1-o(1))Ln^3`$, and the simultaneous relative error added is at most $`n^{-1/2}`$ with high probability. All suffixes are distinct with high probability. The hard sample estimate there applies to every box simultaneously since $`\log L=O(m)`$. The row index costs $`k\log m+k\log(1/p)+O(\log n)`$ bits, which is $`m+o(m)`$ whenever $`\log(1/p)=o(\log m)`$.

**A smaller sample.** The same partitions, with the same asymptotic projection error and hardness on the whole set, are possible with just $`n^3w^k`$ rows per box. Now the least expected count on any full pattern is $`(1-o(1))Ln^3p^k\ge(1-o(1))n^7`$. The concatenated suffix list consists of at least $`n^7m^k`$ independent uniform entries, so use the robust transfer once for that whole list and fix the prefix tables as before. The row index costs only $`k\log m+O(\log n)=m+o(m)`$ bits for the entire range of $w$. If $`w\ge m^\epsilon`$ for fixed $`\epsilon\gt0`$, then each box still separately has the full linear exponent, with a constant depending on $`\epsilon`$. For this use the [finite transfer](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/transfer.md) and [the erasure estimate](https://github.com/amcnamara/research-complexity/blob/151d41e3f1d019c5b9806af7c352762ab8c7d56a/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-sparse/result.md) at capacity $`\lfloor 2^{\epsilon m/2}\rfloor`$. The per-box sample exceeds the required size by an exponential factor, so all boxes pass simultaneously with high probability. For $w=1$ this last per-box conclusion is unnecessary and is not claimed for the smaller sample.

## Compare at the spread scale

Let $`a=\log m`$, $`b=\log a`$ and take $`p\asymp b/a`$ by rounding the list size. With $`h=m`$ the least logarithmic cover size under near-uniformity is $`k(b-\log b)+O(k)`$. Exactness forces at least $`k(b-\tfrac12\log b)-O(k)`$, even allowing arbitrary overlaps and different positions for each box. The separation is unbounded after dividing by $k$. This uses the bound on a **single** exact cluster. We have not proved that a full exact cover attains that latter lower bound.

There is also a sharp obstruction for shorter memories. With $`h=k+1`$, exact domains admit a partition with log size $`k(b-\log b+O(1))`$. Use the prefix construction of [clusters.md](clusters.md) with $`a'=\lceil a/b\rceil`$ coarse labels and as coarse array all length $`k+1`$ strings summing to zero modulo $`a'`$. Every $k$ coordinates are independent uniform and there are $`(a')^k`$ labels. The available alphabet fraction is $`1/a'+O(a'/m)`$. All clusters have the same mass. The projection upper bound shows optimality up to $`O(k)`$ in log size.

Every support in any of those clusters leaves at least one narrow position after fixing at most $k$ coordinates. Fixing just its accessible cells to one value costs $`\Theta(kb)`$ table bits. Changing the constant in $`a'`$ makes that cost smaller than any specified positive constant times $kb$, at the expense of an additive $`O(k)`$ in the logarithm of the number of labels. Thus the scale of [the universal exponent](bound.md) through the triple logarithm already occurs for a prefix of a graph defeating cleanup that requires a uniform singleton test against **all** column sets of density $`2^{-\Theta(kb)}`$. This is a limitation of that requirement. The suffix still makes the actual graph hard.
