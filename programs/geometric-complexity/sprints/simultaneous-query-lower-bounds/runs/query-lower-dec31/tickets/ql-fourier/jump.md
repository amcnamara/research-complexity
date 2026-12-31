# A full rank jump at fixed supports and fixed singleton coefficients

The [reduction](normal.md) can require an additional adverse control. In its transformed examples the common kernel can disappear on an arbitrarily small perturbation **without changing even one activation, the singleton coefficient matrix or the independence of the columns**. Only the list at the central parameter is required to recover the linear functions. This addresses the exact dependence test for the balanced full-target problem.

Let $`d=u^2`$ and let $L$ be the length after taking independent columns. At every sufficiently large size produced by that reduction we may take a real matrix pencil $`A(\lambda)`$ of vector functions satisfying the following table on an open interval about zero. Write $`R(\lambda)=(I-P_1)A(\lambda)`$.

| Parameter | Rank of the list | Rank of the singleton matrix | Rank of all other levels together | Surviving dimension |
|---|---|---|---|---|
| $`\lambda=0`$ | $L$ | $d$ | $`L-d`$ | $d$ |
| $`\lambda\ne0`$ | $L$ | $d$ | $L$ | $0$ |

Each individual column has the same support throughout the interval. The small-projection bounds (13) hold throughout as well, with the same parameters including the arbitrarily small $`\epsilon(u)`$. A fixed invertible change of basis on the columns preserves the entire rank comparison and equality of the singleton matrices. Activation must be recomputed in such a basis.

## Proof

Use [the local construction](normal.md#construction) with **two** tag families $`r_{S,j},t_{S,j}`$, with $j$ a table position from zero to $q$. In the tag lemma double the required independence count to $`2(q+1)k`$, with distinct family names as well as indices. The strict growth slack in the choice of $q$ absorbs this constant. We may also require every entry of each tag to be nonzero. Append these finitely many nonzero polynomial tests to the product, since a character on two of the extra signs lies in the orthogonality space and never vanishes.

Immediately **after splitting and before adding tags**, take an independent sublist of the untagged columns. Denote its synthesis map by $C$ and write $L$ for its length. The image contains every singleton. For a coefficient vector let $`z_j(S)`$ be the vector tables of its synthesis, so on each row its value is $`z_0(S)+\sum_{j=1}^q y_j z_j(S)`$. Use the matrix pencil

```math
   A(\lambda)=C+M B+\lambda E,\qquad
   (Bz)(S,y)=\sum_{j=0}^q r_{S,j}(y)(D_jz_j)(S),\qquad
   (Ez)(S,y)=\sum_{j=0}^q t_{S,j}(y)z_j(S).                            \qquad (17)
```

Here $B,E$ act on the same coefficient vector via its tables, and all terms are extended oddly. By row independence modulo affine functions, the three image spaces form a direct sum. Both tag maps have zero singleton projection, and $E$ is injective by independence of the original sublist. The map $C$ is injective, so every $`A(\lambda)`$ is injective. Its singleton projection is the fixed matrix $`P_1 C`$.

On applying $`I-P_1`$, the untagged term is still affine in $y$ on each row. Thus a vector in the common kernel must kill $`\lambda E`$, killing the whole vector when $`\lambda\ne0`$. At zero the kernel is exactly the preimage of the singleton space under $C$, since all discrepancies vanish on linear functions. This gives the ranks by rank-nullity. The proof uses the constant coefficient along with all degrees at least two, and the constructed columns already have odd parity.

For a single column exactly one table position can be used. At a point where the perturbation can be nonzero, the untagged value is therefore nonzero. Avoid finitely many exceptional values of $M$ for which such an entry of $`C+MB`$ vanishes. At every other point with zero central value the perturbation is identically zero. By finiteness, on some interval about zero all supports are unchanged. The same argument works for each scalar entry.

Finally both parts of (13) persist for these larger tag lists. In the first proof by contradiction, even allowing $`\lambda`$ to vary arbitrarily along the sequence, bounded total tag term bounds every coefficient of the first family by independence of the combined list. The discrepancies therefore still tend to zero. The limit row belongs to the combined tag span, with the same independence property on every large subset. The finite estimate for the second bound uses the combined inverse bound and the coefficient of the first family. Choose one sufficiently large finite $M$ avoiding the exceptional values above. Both estimates therefore apply on the claimed interval.

Only the central list is a full sign decoder. The other lists are controls for inference from sparse supports, singleton coefficients and numerical near-dependence. Even the entire singleton matrix and fixed supports leave the two extremes possible. This does not refute the proposed dimension inequality.

## Stronger control at fixed conditional second moments

We can also keep each vector column's entire output covariance fixed. Replace the pencil by a smooth curve of lists with **the same rank table, supports, singleton matrix and estimates (13)**. For every column $i$ and every chart row $S$ we can keep both of the following matrices fixed, writing $`v_i`$ as a column vector.

```math
       \mathbb E_y[v_i(S,y)v_i(S,y)^\top],\qquad
       \mathbb E_y[v_i(S,y)(1,y^\top)] .                         \qquad (18)
```

For every sufficiently small nonzero parameter, **no nonzero scalar linear function** can be formed even by arbitrary mixing of all scalar components at up to $k$ translations. The statement concerns the given columns. Their cross moments need not be fixed.

### Rotating the discrepancy terms

Use the same independent split sublist of length $L$, now with $`C=20+4a+2b`$ as the constant in the definition of $q$ in [the reduction](normal.md#construction). For every row $S$ use one old tag $`r_{S,j}`$ per slot $`0\le j\le q`$, and one additional tag per **column** $i$. Require the same independence modulo affine functions on subsets of density at least $`\rho`$, with count $`k''=(q+1+L)k`$. This works since $`L\le u^3`$, $`(q+1+k'')(k'')^2=O(u^{9+3a})`$ and $`\rho 2^q`$ dominates this quantity. As above the old tags can be everywhere nonzero.

Write $`j(i)`$ for the unique slot used by column $i$. Orthogonalize its additional tag against $`r_{S,j(i)}`$ and scale it to the same norm as that old tag. Call the result $`t_{S,i}`$. Independence on each relevant subset still holds for our tests. At each translated row include all old tags and all additional tags for that translation. The change of basis within the list is triangular and invertible, including after translation and restriction. Orthogonality to the affine functions is preserved.

Put $`c=(1-\lambda^2)/(1+\lambda^2)`$, $`b'=2\lambda/(1+\lambda^2)`$. Take $`|\lambda|\lt1/2`$, so $`c\gt1/2`$ and $`c^2+(b')^2=1`$. In column $i$ and slot $`j=j(i)`$, keep the untagged term and use in place of (14) just

```math
                  M(c r_{S,j}(y)+b't_{S,i}(y))(D_jz_i)(S).           \qquad (19)
```

Here $`z_i`$ is the vector table for column $i$ in that slot. Both matrices in (18) are unchanged by orthogonality and the norm identity. Odd extension gives mean zero on the full cube, hence the covariance assertion. The singleton coefficients and the rank of the list are fixed as before. At zero the construction coincides with (14). Choose $M$ so no scalar entry at zero vanishes by cancellation of two nonzero terms. Since the old tags never vanish and the untagged multiplier is a sign or one, a zero entry requires both the table value and the discrepancy to vanish. This persists at all parameters. Finiteness and continuity give a common interval on which no additional zeros appear.

### Every translated scalar survivor disappears

Merge equal translations up to overall negation. Given a scalar combination of the shifted columns, denote its table from translation $g$ and column $i$ by $`w_{g,i}`$, an arbitrary scalar mixture of the entries of $`z_i`$. At a nonzero parameter, if this combination is a linear function it is affine in $y$ on each row. Thus every additional tag coefficient vanishes there, forcing $`D_{j(i)}w_{g,i}=0`$ everywhere, since $`Mb'\ne0`$ and translation permutes the rows. Each unshifted table with its own slot multiplier therefore extends to a linear function. It is supported on a single prefix piece of measure $`1/K\lt1/2`$. By a coordinate flip it must be zero. This kills all summands. In particular the common vector kernel is trivial off zero.

To check (13), the coefficient of the old tag for $g,j$ still gives $`Mc`$ times the discrepancy of the **sum** of its slot tables. The inverse bound on all tags therefore gives the old discrepancy estimate with at most a factor two loss and the new inverse norm. In the finite estimate the number of untagged tables stays at most $`(q+1)k`$. The compactness argument again applies on the enlarged tag span, uniformly in the parameter. The activity at zero still satisfies (15). This proves the claimed strengthening without any bound on conditioning.

The changes allowed in (18) are important. For example, fixing **all** ambient inner products of pairs of columns as well as their singleton projections would fix $`R^\top R`$ and hence its rank. The comparison isolates the information in relations across different columns. It does not rule out a uniform upper bound on survival in terms of the common activity.
