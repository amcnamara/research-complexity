# Deterministic obstruction without count symmetry

LIFT · consequence of [the overlap bound (29)](correlations.md)

Suppose the approximating products in (29) obey the following condition for fixed $`0\lt\eta\lt1`$ and finite $B$. For each index $i$ there are at most $B$ indices $j$ **including itself** with $`\max_a |r_{ija}|\gt1-\eta`$. Then (15) is impossible. Thus even a fixed number of close neighbors per direction cannot suffice. For $`B=1`$ the condition just means distinct shifts stay a fixed angle away from agreement and opposition in each block. Neither independence of shifts nor any condition on the statistics used by $Q$ is required.

## From overlap to many substantial terms

Let $`E=\{p\le2\}`$. On $E$ an index with $`\lambda_i\gt2`$ contributes nothing. For any fixed $`b\gt0`$, the part of the sum in (29) with $`\lambda_i\lt b`$ is at most $`Bb p`$ there, by summing over neighbors of $j$. The same bound holds for small $`\lambda_j`$. Choose $b$ small enough that these contributions together have expectation below $`\kappa/2`$ eventually. The rest has positive expectation bounded away from zero. Each summand has expectation at most $`4(1+o(1))/T`$, so at least a constant times $T$ indices have weight in $`[b,2]`$. Greedily choosing one and deleting it and its neighbors at each step gives $`M=\Theta(T)=\Theta(n)`$ such indices with pair correlations bounded in magnitude by $`1-\eta`$ in each block. For the upper size bound use $`\sum_i\lambda_i=(\alpha+o(1))T`$.

Fix an integer $k$ with $`kb\gt1`$. Take $Y$ to be the number of these $M$ products containing a uniform word of $C$, and $`Z=\binom Yk`$. We will show

```math
 \liminf\mathbb E Z\gt0,\qquad \mathbb E Z^2=O(1).
 \qquad (34)
```

Cauchy then gives positive probability bounded away from zero of $`p\ge kb\gt1`$, contradicting the vanishing expected excess. All constants below are allowed to depend on the fixed parameters, regardless of their size.

## Many tuples with a full lattice

**Combinatorial step.** A positive fraction of the $k$-subsets have every sign column pattern in each block occurring with frequency at least a fixed $`\xi\gt0`$. The fraction and $`\xi`$ can depend on $k$ and $`\eta`$.

To prove this put $`a=\eta/2`$, so every pair of rows in each block differs on at least fraction $a$ of the sites. Choose a fixed integer $`L\ge\max(2,8k/a)`$. In any collection of $L$ rows, in either block, the average over columns of the minority fraction $u$ is at least $`a/4`$. Indeed the column probability of disagreement for two ordered distinct rows is $`2u(1-u)L/(L-1)\le4u`$. Thus at least fraction $`a/4`$ of columns have $`u\ge a/4`$, since $`u\le1/2`$. In each of these columns a uniform ordered sample of $k$ distinct rows gives any specified pattern with probability at least $`(a/8)^k`$ by sampling successively. Hence the mean frequency of any pattern for a random ordered tuple is at least $`c=(a/4)(a/8)^k`$.

To ensure simultaneous frequencies, color every subset of each size $1$ through $k$ by its two row-product means, one per block, rounded into bins of width at most $`c/2`$. A row-product mean is the average over sites of the product of the chosen rows' signs. By the finite Ramsey theorem applied successively to these sizes, any sufficiently large fixed collection of $R$ indices contains $L$ on which each color depends only on size. For completeness the finite assertion follows by contradiction from the infinite one by passing to a diagonal sequence of bad colorings agreeing on every fixed initial segment. For one subset size the infinite assertion follows by induction on size. Fix a first point and thin the infinite tail to be homogeneous when this point is adjoined to a subset of size one less. Repeat on the remaining infinite tail and select infinitely many of the first points with the same resulting color. Size one is the pigeonhole principle.

In the homogeneous $L$, any two ordered $k$-tuples give frequencies for a fixed pattern differing by at most $`c/2`$. Expand the pattern indicator as $`2^{-k}\prod_{\ell=1}^k(1+\sigma_\ell x_\ell)`$ at a sign column $x$ and prescribed pattern $`\sigma`$. Each nonempty product mean differs by at most the bin width. Thus every pattern frequency in both blocks is at least $`\xi=c/2`$ on these tuples. Every $R$-subset contains a good $k$-subset, so double counting gives a fraction at least $`1/\binom Rk`$. This proves the step.

**Intersection estimate.** For every good tuple one block has joint hit probability bounded below by a constant times $`n^{-k/2}`$. Here is the adjustment to [the Fourier computation for (18)](intersections.md#uniform-intersections-for-independent-shifts). Now the target sums $c_i$ can differ and are $`o(\sqrt n)`$. Each sum of a row of signs differs from its prescribed sum by a multiple of four, so the same $`4^k/2`$ peaks have identical phase. Along each subsequence with convergent column frequencies the limiting Gram matrix $G$ is positive definite, since every pattern has frequency at least $`\xi`$. In fact $`G\succeq2^k\xi I`$ by summing outer products of all patterns. The Gaussian integral after scaling at the origin now has factor $`1/\sqrt{\det G}`$ relative to (18). The scaled phases from the targets tend to one. The same exponential estimate away from the peaks and Gaussian majorant nearby apply. Compactness gives the claimed uniform lower bound, including the factor two for conditioning on block parity. Multiply over blocks and use $`M=\Theta(n)`$ to get the first half of (34).

## Controlling multiplicities of intersections

For any ordered tuple of $`j\le2k`$ distinct selected indices, accept its rows successively when in **each** block the normalized row is at distance at least $`\gamma=\sqrt{2\eta}/4`$ from the span of the previously accepted rows in that block. Otherwise reject that row. At any step there are only boundedly many possible rejected indices. In a given block all normalized rows have pair distances at least $`\sqrt{2\eta}`$. Those within $`\gamma`$ of a span have projections into its unit ball at pair distances at least $`\sqrt{2\eta}-2\gamma`$. The dimension is bounded by $2k$, so a fixed finite cover by balls of less than half this radius proves the bound. Use the union over blocks. Thus the number of tuples with $l$ accepted rows is $`O(M^l)`$.

For each such tuple the probability of hitting even just the accepted rows in one block is $`O(n^{-l/2})`$. Their normalized Gram determinant is at least $`\gamma^{2l}`$ by the successive distances. Hence some $l$ linearly independent sign column types each occur at least a constant times $n$ times. Indeed the Gram matrix is the sum of outer products of sign patterns weighted by frequency. If there were no uniform lower bound, pass to limiting frequencies, where the positive types must still span by the determinant bound. Condition on all signs outside these $l$ groups before imposing parity. Since the types are independent as vectors, the equations prescribe one exact sum in each group. Each sum has point probability $`O(n^{-1/2})`$ by the central binomial bound, independently. Conditioning on parity costs at most a factor two. Hence the joint probability across both blocks is $`O(n^{-l})`$.

In $`\mathbb E Z^2`$ each pair of $k$-subsets has union of some size $`k\le j\le2k`$, with boundedly many ways to assign membership on its ordered union. Summing $`O(M^l n^{-l})`$ over these finitely many possibilities and accepted counts proves (34).

**Remaining case.** The argument only extracts the substantial separated terms from (29) with a bound on the number of close neighbors. Clusters with growing numbers of directions can evade this extraction. Also, the original near-optimal quadratic prices have yet to be shown to admit these product approximations. The [finite checks](angles.py) test the lattice, projection and counting identities on small examples.
