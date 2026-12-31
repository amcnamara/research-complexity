# A limit of tests based on the output directions

[The oblique condition](tests.md) is not automatic. Here is a concrete family of directions on which it fails even with arbitrary linear projection, unbounded cancellation in a split, and bounded regrouping. No address or recovery identity is asserted for this family.

Let $d$ run through powers of two tending to infinity, $`u=d^2`$ and $H$ be the orthonormal Walsh matrix of order $d$. Use the $`3u`$ columns of

```math
               [\, I_u\quad \mathrm{diag}(H,\ldots,H)\quad C\,],
               \qquad C_{ij}=1/(i+j),\quad 1\le i,j\le u .          \qquad (1)
```

Every nonzero output functional sees at least $`u+1`$ slots. If its coordinate support has size $l$, its values on the last family evaluate a sum of $l$ simple fractions at $`1,\ldots,u`$. Clearing their denominators gives a nonzero polynomial of degree at most $`l-1`$. Nonvanishing follows by evaluating the numerator at any of the distinct poles. So there are at most $`l-1`$ zeros there, in addition to the $`u-l`$ zeros on the first family. This defeats the short scalar argument in [the last paragraph](tests.md#what-an-escaping-family-must-permit).

Apply any linear map of rank $`\Omega(u)`$ to the directions. Delete $`o(u)`$ original slots and split the other images as sums of $`O(u)`$ pieces in total, allowing arbitrarily large coefficients and cancellations. Partition the pieces into groups of size at most a fixed $k$. Take the spans $`E_g`$, projections $`P_g`$ and any tests $`P_g R_g=I_{E_g}`$ as in [the rank test](tests.md#rank-test). Then

```math
       \sum_g b_g=\Omega(u/d),\qquad
       b_g=\max_{h\ne g}\|P_h R_g\|_{\mathrm{op}}^2 .               \qquad (2)
```

There is no upper bound on the norms of the tests in this statement. Individual nonzero rescalings of directions before or after the common map can be undone on their pieces. The claim also tolerates deleting $`o(u)`$ pieces of a split by marking the affected original slots deleted. It concerns additive splitting with each piece assigned to its own original slot, as used in the group theorem. Arbitrary redesign of the measurements is outside this assertion.

## Two rank comparisons

For a set $G$ of groups let $`\Phi:\bigoplus_{g\in G}E_g\to\mathbb R^j`$ sum the components in the receiving output space. Test with the adjoint of the map that instead sums $`R_g`$ on the components. The resulting square matrix has diagonal blocks equal to identity and off-diagonal blocks $`R_g^*|_{E_h}`$ with squared Frobenius norms at most $`k b_g`$. On the kernel of $`\Phi`$ the difference from identity has unit gain. Thus

```math
                \dim\ker\Phi\le k |G|\sum_{g\in G} b_g .             \qquad (3)
```

Second, let $Z,W$ be real matrices of the same size with $d$ columns and at most $k$ nonzero entries **per row of each matrix**. For any integer $`0\le t\le\mathrm{rank}(Z)`$,

```math
             \mathrm{rank}(ZH-W)\ge t-k^2 t^2/d .                   \qquad (4)
```

Choose $t$ independent rows of $Z$. In these rows the unions of supports of $Z$ and $W$ have sizes at most $`kt`$ apiece, say on sets $I$ and $J$. Any relation among the corresponding rows of $`ZH-W`$ gives a vector supported on $I$ whose Walsh transform is supported on $J$. The map from relations to these vectors is injective. The Walsh submatrix on $`I,J`$ preserves norms on their space. Its squared Frobenius norm is $`|I||J|/d`$, so that space has dimension at most $`k^2t^2/d`$. This proves (4) with no bound on the matrix entries.

## Apply the two comparisons to each block

In a block of $d$ coordinates the first two families after the common map are $X$ and $`XH`$. Use the group set $G$ touched by their surviving pieces. In orthonormal coordinates in each summand, let the columns of $Z$ and $W$ record those pieces, summed within each group and original slot. Use zero for a deleted slot. Each row has at most $k$ entries that can be nonzero. If there are $z$ deletions in the block then

```math
 \mathrm{rank}(Z)\ge\mathrm{rank}(X)-z,\qquad
 \mathrm{rank}(ZH-W)\le\dim\ker\Phi+z .                             \qquad (5)
```

Indeed $`\Phi Z`$ and $`\Phi W`$ differ from $X$ and $`XH`$ on the respective deleted columns only. Therefore $`\Phi(ZH-W)`$ has rank at most $z$.

The sum of the ranks of $X$ over the blocks is at least the rank of the common map. As no block has rank above $d$, there is a fixed $`c\gt0`$ and a positive fraction of blocks with rank at least $`cd`$. Choose $`0\lt a\lt\min(c/4,1/(4k^2))`$. Discard blocks with $`z\gt ad/8`$, losing a vanishing fraction. Also discard those with $`|G|\gt M d`$. For a sufficiently large fixed $M$, a positive fraction still survive, since the total number of pieces is $`O(u)`$. On each survivor take $`t=\lfloor ad\rfloor`$. For large $d$, (4) gives rank at least $`3ad/8`$ and (5) gives nullity at least $`ad/4`$. Hence (3) forces a contribution at least $`a/(4kM)`$ to the sum of the $`b_g`$ in this block. Each group can touch at most $k$ distinct blocks. Summing over $`\Omega(u/d)`$ surviving blocks proves (2).

The first two families alone would be vulnerable to taking one output functional. The third family prevents that step without weakening the relations in the first two. This example separates the hypotheses of the oblique estimate from the unrestricted measurement model. It does not refute the estimate or show a gain in readings.
