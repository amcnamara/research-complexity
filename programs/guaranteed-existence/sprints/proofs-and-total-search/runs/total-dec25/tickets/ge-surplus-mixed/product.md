# A minimum rule for independent boards

[Surplus register](../../../../../../OBLIGATIONS.md) · [Formal lemmas](Mixed.lean)

On a finite Boolean domain $D$, possibly a promise, take a collection of violation events covering $D$. An ordinary cube is a conjunction of literals of either polarity, restricted to $D$. Include the whole set and the empty set. A column is a violation intersected with **any** ordinary cube. The cost $T$ is the least sum of absolute real coefficients expressing one pointwise as a linear combination of these column indicators. Every input is handled by the same coefficients. There is no degree bound, randomness, auxiliary variable or approximation. Boolean and twin identities are free on evaluation.

The pointwise formulation follows [Potechin and Zhang, Definitions 5–9 and Proposition 12](https://doi.org/10.4230/LIPIcs.ICALP.2024.117) for literal sources on the whole cube. For a promise we require exact equality only on the indicated inputs.

## Stabilizing a signed test under all ordinary cubes

Suppose a signed measure $`\lambda`$ has positive total $M$ and its mass on each column lies in $`[-1,1]`$. Pairing with any identity gives $`T\ge M`$. Let $B$ be an ordinary cube maximizing $`|\lambda(B)|`$ and put

```math
\mu(S)=\frac{\lambda(S\cap B)}{\lambda(B)}.
```

The denominator has modulus at least $M$. Now $`\mu(D)=1`$, every ordinary cube has absolute mass at most one and every column has absolute mass at most $`1/M`$. The first bound uses maximality of $B$ and the second uses closure of the column family under all further literal restrictions. No support is added. The sign of the maximizing cube can be negative. An arbitrary normalization by total mass alone would not justify the ordinary cube bound.

## Independent conjunctions of inconsistent systems

Take two domains $`D_1,D_2`$ with disjoint variables. On the product use as violations the original violations on either side, allowing arbitrary further literals across **both** sides. Then

```math
T(D_1\times D_2)=\min(T(D_1),T(D_2)). \qquad (1)
```

For the lower bound apply the preceding normalization separately and use the single product measure $`\mu_1\otimes\mu_2`$. A column factors into a column on one side and an ordinary cube on the other. Its mass is at most $`1/\min(M_1,M_2)`$ in modulus. This suffices for any two explicit signed tests. To get equality use finite linear programming duality to take $`M_i=T(D_i)`$. Splitting coefficients into positive and negative parts gives exactly the two-sided bounds on column sums as dual constraints. Each point is a column after restriction, so the primal is feasible with finite cost on any nonempty domain here. The upper bound uses the cheaper identity alone. These arguments also apply by induction to any finite number of nonempty factors.

## The mixed board

Use $`2n`$ rows and $n$ holes with $`0\le k\le 2n`$. The sources are every empty row, every pair of marks in one hole in different rows, and pairs of marks in distinct holes of one row **only** on $`2n-k`$ specified rows. Call those rows functional and the other $k$ rows plain. All $`2^{2n^2}`$ inputs are allowed. A row designation specifies available sources, not a promise on the number of marks. There are

```math
2n+n\binom{2n}{2}+(2n-k)\binom n2
```

sources. Write $`T(n,k)`$ for this cost, $`T_P(m,p)`$ and $`T_F(m,p)`$ for plain and functional costs with $m$ rows and $p$ holes. Permuting rows preserves cost, so $`T(n,k)`$ is nondecreasing in $k$ by source inclusion.

For $`1\le K\le k`$ choose $K$ plain rows. Restore all within-row sources on the other rows for a lower bound. Allocate $q$ holes to the chosen rows, all other holes to the other rows. Set every cross entry to zero. Empty rows restrict to ordinary empty rows of their block. Every same-hole or within-row pair either vanishes or belongs to one block. Further literals on fixed entries either kill a column or disappear. Thus if $`K\gt q\ge1`$ and $`2n-K\gt n-q\ge1`$,

```math
T(n,k)\ge \min\{T_P(K,q),\ T_F(2n-K,n-q)\}. \qquad (2)
```

Indeed the full identity restricts to one on the product with no increase in cost. On that product after restoration, equality in (1) holds. In particular no charge for the number of ways of choosing holes occurs in (2). One fixed allocation suffices. Any dual tests on smaller promises inside the two blocks also give lower bounds on the full board.

Ignoring the $k$ rows altogether gives the comparison in the other direction,

```math
T(n,k)\le T_F(2n-k,n)\qquad(k\lt n). \qquad (3)
```

The full-board upper proof in (3) uses only columns on the retained rows. Neither inequality assumes that a selector of one mark per row has small coefficient cost.
