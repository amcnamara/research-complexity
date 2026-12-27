# Exact cost of averaging the matching rows

FACE · `alg-dec27/bt-joins` · [constant attenuation](attenuation.md)

Let $n$ be even, $`E=E(K_n)`$, $`N=\binom n2`$ and $`0\lt t\le1`$. A column is an odd vertex set $U$. Write $`d_{ij}=[|\{i,j\}\cap U|=1]`$ for its cut bit and $`c_U(X)=\sum_{ij\in X}d_{ij}`$. The two matrices have entries $`c_U(X)-t`$. For $J_t$ the rows are all simple graphs $X$ of odd degree at every vertex. For $P_t$ keep only perfect matchings. The degree sum on $U$ shows that each crossing count is odd.

For each $X$ allow an arbitrary probability distribution $`\mu_X`$ on perfect matchings, fixed for all columns. Given any nonnegative factorization of $P_t$, averaging its left factors with these distributions costs no additional terms. To reach $J_t$ exactly by addition we must pay for the residual

```math
R(X,U)=c_U(X)-\mathbb E_{M\sim\mu_X}c_U(M).
```

Call a family of distributions admissible when $`R\ge0`$ entrywise. Unrestricted nonnegative real factors are allowed for $R$. Then

```math
\min_{\mu\ \mathrm{admissible}}\mathrm{rank}_+(R)=\Theta(n^3).
```

In fact the rectangle covering number of its positive support is already $`\Omega(n^3)`$ for every admissible law. The cost does not depend on $t$, even if $t$ varies arbitrarily with $n$.

## Shortcuts give the upper bound

Use the path description of minimal joins in [Walter and Weltge, v1, p. 4](https://arxiv.org/pdf/1805.10325v1#page=4), with the terminal set equal to all vertices. Here is the direct construction. Remove cycles one by one from $X$ and keep their edges for a separate payment. In the remaining forest every degree is odd. Pair incidences at each vertex except for one unpaired incidence. Following these pairings partitions the forest edges into paths. There is no closed trail, and each vertex is a path endpoint exactly once. Internal vertices need not be exclusive to one path. Joining the two endpoints of each path gives a perfect matching $M_X$. All choices depend only on $X$.

Take the point mass at $M_X$. For a path $`v_0,\ldots,v_l`$ use

```math
\sum_{i=1}^l d_{v_{i-1}v_i}-d_{v_0v_l}
=\sum_{i=2}^l
  (d_{v_0v_{i-1}}+d_{v_{i-1}v_i}-d_{v_0v_i}).
```

Each parenthesis is twice the indicator that the middle vertex lies opposite both others. Sum multiplicities on the row side, indexing a column function by the middle vertex and an unordered pair of other vertices. Removed edges use the corresponding cut bit. This gives at most

```math
n\binom{n-1}{2}+N \qquad (1)
```

terms. No shortcut or path is chosen with knowledge of $U$.

## An outside pair is forced

The star test and successive disjoint packings below were suggested by the supervisor. Use $`n\ge6`$. Set $m=n-1$ and let the first $m$ vertices have independent uniform shore bits. Use the last bit to make the shore odd. For each choice of center and three distinct unordered leaves in the first $m$ vertices put just the three star edges on these vertices. Pair off every other vertex in any fixed manner for this row.

Fix one outside pair $ij$. For each leaf $v$ take $`U=\{i,j,v\}`$. Then $`c_U(X)=1`$. Admissibility and oddness imply that $`c_U(M)=1`$ almost surely, simultaneously on all three tests. Each tested triple must contain an edge of $M$. If $ij$ were missing, each leaf would have to be partnered to $i$ or $j$, which is impossible for three leaves. This forces **every** outside pair, regardless of how the matching law was chosen.

Only a matching on four vertices remains. Let $k$ count the leaves opposite the center. At $k=0,1$ the two crossing counts on the star vertices agree, so $R=0$. At $k=3$ the star contributes three and the matching one, so $R=2$. At $k=2$ it suffices that the residual is nonnegative. Thus at least one eighth of all entries on these rows are positive, and every positive entry has $`k\ge2`$.

## Size of a positive rectangle

Consider a nonempty rectangle of positive entries. Write $p$ for the density of its column set among the $`2^m`$ assignments. We show that there is a set of at most $`192\log(1/p)`$ bit positions meeting every star in at least three vertices. Logarithms here are natural.

Start with no bits fixed. Repeat three times, each time maintaining relative density at least $p$ for the surviving columns in the subcube of unfixed positions.

1. Consider only the stars with fewer than three vertices already fixed. Each such constraint $`k\ge2`$ forbids at least one assignment to its remaining bits. If the center is fixed, at most one leaf is fixed and the others can copy the center. If the center is free, choose it to agree with at least one fixed leaf whenever there is one, and have all free leaves copy it.
2. Pack a maximal family of these remaining supports disjointly. Each constraint has at most four free bits. If the packing size is $r$, the allowed density in the subcube is at most $`(1-1/16)^r`$ by independence. Thus $`r\le16\log(1/p)`$.
3. Add the union of the packed supports to the fixed set. At most $`64\log(1/p)`$ positions are added. Fix their values in a way preserving at least the previous relative density, possible by averaging. Every considered star gained at least one position by maximality.

After three repetitions every row in the original rectangle has the claimed three positions. This counts the original rows even though only a slice of the original columns was used to find the positions. A set of size $s$ permits at most $`4ms^3`$ stars, by designating three positions and choosing the remaining vertex and center. Hence rectangle area divided by $`2^m`$ is at most

```math
4m\cdot192^3 p\log^3(1/p)=O(m).
```

There are $`m\binom{m-1}{3}`$ rows. Covering the positive density just proved takes $`\Omega(m^3)`$ rectangles. A nonzero nonnegative rank-one term has a rectangular positive support and none of those rectangles can meet a zero. This proves the lower bound.

## Passing to the full oriented matrix

Write $F_t$ for the oriented matrix $`|x\setminus y|-t`$ on **all** yes and no graphs of the predicate that every component has even order. Each odd-degree graph is accepted by summing degrees in each component. Each complement of an odd cut is rejected. Conversely choose an odd factor $`X(x)\subseteq x`$ for each yes graph and an odd component $U(y)$ of each no graph. An odd factor exists by taking a spanning tree in each even component, resolving degrees from the leaves up and using even component size at the root. Let $`Q(y)=E\setminus\delta(U(y))\supseteq y`$. The [earlier FACE boundary identity](../bt-face/boundary.md#the-oriented-matrix-reduces-to-the-extreme-inputs) reads

```math
F_t(x,y)=J_t(X(x),U(y))
 +\sum_e(x_e-X_e(x))(1-y_e)
 +\sum_e X_e(x)(Q_e(y)-y_e).
```

In particular

```math
\mathrm{rank}_+(P_t)\le\mathrm{rank}_+(J_t)
\le\mathrm{rank}_+(F_t)
\le\mathrm{rank}_+(P_t)+n\binom{n-1}{2}+3N .
```

Repeated columns for complementary shores are harmless. The same bounds hold after minimizing each rank over positive shifts. In particular polynomial size on either end implies polynomial size on the other. The lower proof concerns a **separately factored remainder**. It places no cubic lower bound on the difference of two unrestricted ranks. An unrestricted decomposition might reuse the original terms in a different way. Ordinary Hamming distance also charges reverse mismatches and is a different matrix.
