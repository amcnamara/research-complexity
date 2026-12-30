# How many prices fit on the complementary wall?

**Adverse case.** Fix the two words $`0^n,1^n`$. Let $`N_R`$ count integer prices of infinity norm at most $`R\ge1`$ at which both words maximize the support of $`C_n`$, allowing other ties. Then

```math
\log_2 N_R
\le \binom n2\log_2(1+R/\sqrt n)+O(n^2+n\log(2+nR)).         \qquad (1)
```

At $`R=n^{1/2+\eta}`$ with fixed $`\eta\gt0`$, the leading term $`\binom n2\eta\log_2 n`$ is attained up to $`O(n^2\log\log(4n))`$ even with **only** those two winners.

Thus for $`R\le n^{1/2+o(1)}`$ there are too few prices on this wall for an $`\Omega(D\log D)`$ lower bound from the entropy of distinct centers. At every fixed exponent above $`1/2`$, [the smaller-box construction](radius.md) actually forces that order of strict reversals on every wall. This threshold concerns **the counting method**. A two-price question can still have a positive answer with very few available prices. Nor do the many prices in the converse below automatically satisfy reflection gaps.

## A spectral restriction on prices

Write the singles as $`l_i`$ and use the symmetric zero-diagonal matrix $`A`$ of pair coefficients, so the score is $`l^\top x+x^\top A x/2`$. Both endpoints score zero. In particular $`\sum_{i\lt j} A_{ij}=-\sum_i l_i`$. Adding the two nonpositive scores at $`(\mathbf 1\pm s)/2`$ gives for every sign vector $`s`$

```math
s^\top A s\le -2\sum_i l_i\le 2nR.                            \qquad (2)
```

We use a signed version of the energy versus surplus argument in [Balla, Hambardzumyan and Tomon, Lemma 9.4](https://doi.org/10.1007/s00208-026-03355-2). Their lemma is stated for graph adjacency matrices. Here the following short verification works with arbitrary real entries of either sign.

Let $`P`$ be the orthogonal projection onto the positive eigenspaces of $`A`$. Then $`\mathrm{tr}(AP)=\|A\|_*/2`$ where the nuclear norm sums the absolute eigenvalues, since $`\mathrm{tr}(A)=0`$. There is a correlation matrix $`B`$ with off-diagonal entries $`\sin(P_{ij}/2)`$. Indeed start with $`I+(P-\mathrm{diag}(P))/2\succeq I/2`$. Changing off-diagonal entries to those sines perturbs absolute row sums of the error by at most $`\sum_j |P_{ij}|^3/48\le P_{ii}/48\le1/48`$, using $`P^2=P`$. The symmetric error therefore has operator norm at most $`1/48`$. The diagonal remains one.

Use the coordinate signs of a centered Gaussian with covariance $`B`$. The expected product of two signs is $`2\arcsin(B_{ij})/\pi`$ by the fraction of separating directions between the two unit Gram vectors in their plane. For $`i\ne j`$ this equals $`P_{ij}/\pi`$. Hence the mean of the left side of (2) is $`\|A\|_* /(2\pi)`$. In particular

```math
\|A\|_*\le 4\pi n R.                                         \qquad (3)
```

## Counting with the nuclear norm bound

Put $`a=1+4\pi R/\sqrt n`$. Thus $`M=A/a`$ has nuclear norm at most $`n^{3/2}`$. The following Frobenius covering estimate is also a case of [Hinrichs, Prochno and Vybíral, Theorem 1.1](https://arxiv.org/pdf/1612.08105#page=2) for the embedding from Schatten 1 into Schatten 2 at entropy index $`n^2`$. We give details to track the integer dimension after rescaling.

For $`M=U\mathrm{diag}(\mu_i)U^\top`$ record $`\lfloor\mu_i/\sqrt n\rfloor`$ per eigenvalue. There are at most $`(2n+2)^n`$ records. Given these floors $`f_i`$, take a Euclidean net on the unit sphere for column $`i`$ with mesh $`1/(1+|f_i|)`$. Its size can be at most $`(3+2|f_i|)^n`$ by taking a maximal separated set and packing disjoint balls of half the mesh. The product of sizes is at most $`7^{n^2}`$ by $`\sum_i |f_i|\le 2n`$ and the arithmetic-geometric mean inequality.

Any two matrices with the same floors and nearest net points are at Frobenius distance at most $`5n`$. Indeed write their orthogonal bases as $`U,V`$ and diagonal matrices as $`E,F`$. Expand the difference as

```math
(U-V)EU^\top+V(E-F)U^\top+VF(U-V)^\top .
```

The outer two terms each have norm at most $`2n`$ since corresponding columns differ by at most $`2/(1+|f_i|)`$, multiplied by eigenvalues of magnitude at most $`\sqrt n(1+|f_i|)`$. The middle term costs at most $`n`$. This uses the actual orthogonal bases. The net representatives need not be orthogonal.

In a nonempty record fix one of the integer matrices $`A`$. Every other such matrix differs in its $`d=\binom n2`$ independent entries by an integer vector $`z`$ with $`\|z\|_2\le5an`$. The number of possibilities is at most

```math
e^{25n^2}\left(\sum_{j\in\mathbb Z}e^{-j^2/a^2}\right)^d
\le e^{25n^2}(1+\sqrt\pi\, a)^d
```

by weighting the vectors and comparing the decreasing tail to the integral. Multiplying by the net counts and at most $`(2R+1)^n`$ singleton choices proves (1).

## Converse for price counts

For large $`n`$ take $`h=\lceil\log_2 n\rceil`$, $`L=\lceil\sqrt{nh}\rceil`$, $`M=\lfloor R/(64hL)\rfloor\ge1`$, $`H=6ML`$. We need a fixed multigraph on $`n`$ positions with maximum degree at most $`2h`$ and at least $`|S|`$ edges leaving every subset of size at most $`n/2`$. In the $`h`$-cube group the $`2^h`$ vertices into $`n`$ blocks of size one or two. Contract the blocks and discard loops. Each side of a lifted cut has at least as many vertices as its number of blocks. The cube boundary has size at least the smaller side, by induction. Indeed for half-cubes of size $`b`$ with subset sizes $`x,y`$, the boundary is at least

```math
\min(x,b-x)+\min(y,b-y)+|x-y|\ge\min(x+y,2b-x-y).
```

Write $`c_{ij}`$ for the resulting multiplicities. Independently choose integers $`Z_{ij}`$ uniformly in $`[-M,M]`$ for all $`i\lt j`$. For a set $`S`$ of size $`k\le n/2`$, $`k\gt0`$, the absolute sum of these entries across the cut is less than $`Hk`$ except with probability at most $`2\exp(-H^2 k/(2n M^2))\le 2e^{-18hk}`$. This follows from the same exponential-moment bound as in [the signed estimate](radius.md#a-simultaneous-signed-bound) with at most $`nk`$ terms. The union bound with $`n^k`$ choices leaves at least half the arrays satisfying all strict tests. For each such array take the quadratic score

```math
-\sum_{i\lt j}(Z_{ij}+Hc_{ij})(x_i-x_j)^2.
```

Every nontrivial cut has positive total weight, hence exactly the two uniform words win. The singleton bounds follow from the singleton cut tests and degree bound. They are at most $`(2h+1)H`$. The pair coefficients are bounded by $`2M+4hH`$. Both fit the claimed radius. The pair entries recover the entire array, so even the exact wall has at least $`(2M+1)^d/2`$ prices. At the stated power this has logarithm $`d\eta\log_2 n-O(n^2\log\log(4n))`$ as claimed.
