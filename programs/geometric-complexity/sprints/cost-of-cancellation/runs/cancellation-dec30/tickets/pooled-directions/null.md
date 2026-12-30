# The full nonlinear rank can also come from cancellation alone

**Joint adverse control for [(39)](entropy.md) at `ed2e3ec1ca8ee64cf38ba961490e66eb89f8894d`.** At both endpoints of both [joint examples](joint.md), the **combined raw groups** can have common row-function dimension $`\Omega(NL)`$ even modulo all polynomial functions through degree $`\lfloor N/4\rfloor`$. This holds at **every tuple** on its sampled and parity fiber. It coexists with maximal joint output dimension on every large release in [(29)](padding.md) at `df42b5b935d76491c056b921cae98313e675f262`. On the second sample the actual nonzero sides still pass all the weighted rank tests. Both assignments remain wrong on the same two-cell change. No extra width or adjustment of the odd answers is needed.

## Disjoint frequency supports on a fiber

Take the optional disjoint pairs $i,j$ and third cell $`k_0`$ from [the one-partner construction](restriction.md#why-large-variation-and-many-active-raw-positions-alone-can-deceive), on unused nonpivot raw cells. The number of pairs is $(N-o(N))/2$. Their matrix $W$ is the sum of $`f=\lfloor L/4\rfloor`$ outer squares of reserved Vandermonde columns as specified in (29). Let $`\mathcal D`$ denote the **binary space of signature equations**, of dimension $a=o(N)$.

For each pair choose one binary label $z$ with distance from $`\mathcal D`$ greater than $`\lfloor N/4\rfloor+3`$, such that the sum of any two distinct chosen labels has distance from $`\mathcal D`$ greater than six. Greedy choice succeeds. The forbidden count at each step is at most

```math
      2^a\left(\sum_{u\le N/4+3}\binom Nu+
                       N\sum_{u\le6}\binom Nu\right)\lt2^N
```

for large $N$, by the binomial entropy estimate. These choices precede all endpoints and fibers.

Write $`\chi_z(A)=(-1)^{z\cdot A}`$. On equal parities use at $i$ the matrix

```math
    [A_i\ne B_i][A_j\ne B_j]\,(1+A_{k_0})\,
                        \chi_z(A)\chi_z(B)\,W .                     \qquad (43)
```

Give its negative at $j$. On opposite parities give zero. This only multiplies each signed side of the existing paired terms by its own sign. Total price is unchanged at $2f$ copies per orientation per list for (43) plus $2f$ for (29), hence at most $L$. No other raw term was using these cells. The paired contributions still cancel on every pair. The sign product depends only on the difference, so even the short variation comparisons in (23) for the paired terms are unchanged in rank.

## Dimension after all the mixing

On the original fiber of $B$, the scalar in (43) as a function of $A$ is nonzero somewhere, since the two nonpivot bits can both be flipped by adding appropriate pivots. It is a character at $z$ times a polynomial of degree at most three. With $A$ fixed and $B$ varying the analogous fact holds with degree at most two. In restriction to a common fiber two characters have the same frequency exactly when their labels agree modulo $`\mathcal D`$, with a possible constant sign. Hence each pair uses only frequencies disjoint from those of every other pair and from the discarded polynomial space. The argument holds for every translate.

At cell $i$ take linear combinations of output rows annihilating the Vandermonde columns from (29) and isolating each of the $f$ reserved columns in turn. This is possible because the at most $2f$ columns there are independent. The resulting functions are the nonzero scalar of (43) times $f$ independent constant rows. Their classes remain independent after discarding all functions through degree $`\lfloor N/4\rfloor`$. Distinct pairs give a direct sum by disjoint frequencies. One cell per pair already supplies $f(N-o(N))/2$ dimensions on each side separately. All products used symmetric outer squares, so the same argument applies on transposing the contributions. The identical-permission changes of basis in [the support check](padding.md#actual-signed-supports-on-the-second-sample) preserve every group matrix.

Thus the rank scale in (39), even on actual used sides and even with the other tests imposed above, does not certify any new answer. The three-pair inequality (36) was derived for a full solution and was used to force high rank **after arbitrary freezes**. We have not claimed (43) alone passes (36) on all smaller slices, or that any minimum solution must keep such deletable terms.
