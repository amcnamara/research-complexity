# Supplying the hypotheses of a grouped change

The [edge result (5)](bridge.md) can be used given its endpoint assumptions without this calculation. Here is a sufficient realization using just the two overlapping block mixings from [the shared projection scan](../l3-shared-amplification/codes.md#nested-projections-that-move-only-a-short-boundary) at `b2eabb6e61424f6eee2ce8777f3eda50d526f4cb`. We need accurate rank close to the moving prefix twice, with different tails. The estimates here serve only to supply (5) and (8).

Use [the same scales](section.md#setting), with $N$ the least multiple of $`4S`$ at least $`n+32S`$. This is also divisible by $`16s`$ for large $n$. Fix the mask for the probability estimates. For a prefix let $W$ be its actual span and $`W^+`$ the span also including the fixed mark and next column, omitting a nonexistent column. Write $`\rho=\dim W`$, and use $R$ for the dimension of either of these two spaces.

## Common data and centers

Take $N$ independent uniform binary forms $C$ on the ambient space. For both spaces at all prefixes, require surjectivity through row $`\max(0,R-S/4)`$ and injectivity at row $`R+S/4`$. Nonzero dual vectors on the range and nonzero vectors in the domain give total failure at most $`4(n+1)2^{-S/4}`$. Independent centers now apply their own invertible mixings $A$ on the $N$ rows of $C$. Use uniform invertible matrices first on consecutive blocks of size $`4S`$, then between consecutive midpoints of those blocks, including both end pieces. Both $A$ and $`A^{-1}`$ have bandwidth less than $`8S`$. For one center require on each space
```math
     AC\text{ onto through }\max(0,R-4s),
       \qquad AC\text{ injective through the first }R+4s\text{ rows}.   \qquad (10)
```
Here injectivity means that agreement on that whole prefix determines the vector.

We verify failure $`2^{-\Omega(s)}`$ for (10) conditional on the common event. Between endpoint ranks $`l_0,U`$ the additional rank at offset $x$ before conditioning a random square block to be invertible is that of a uniform $x$ by $`U-l_0`$ rectangle. Conditioning costs at most four. Thus when the dimensions differ by at least $s$, failure of full smaller rank costs at most $`4\cdot2^{-s}`$. In any rectangle loss above $s$ costs at most $`16\cdot 2^{-s^2}`$ including conditioning, by the [one-block estimate](../l3-shared-amplification/codes.md#rank-loss-in-one-block).

For a first-stage midpoint $j$, the left and right endpoints have indices $`j-2S`$ and $`j+2S`$.

* If $`j\le R-s`$, the left projection is onto. The right rank is at least $`j+s`$. Indeed if the right index reaches $`R+S/4`$ it is full, and otherwise the right rank is at least the minimum of $`j+2S`$ and $`R-S/4`$, exceeding $`j+s`$ in the latter case. Thus the midpoint is onto except for the stated small failure.
* If $`j\ge R+s`$, the right rank is full. If the left index is at most $`R-S/4`$ it has its exact rank, so $`l_0+2S=j\ge R+s`$. Otherwise $`l_0\ge\max(0,R-S/4)`$, again giving $`l_0+2S\ge R+s`$. The midpoint is injective except for the same failure.
* Within $s$ of $R$, the start is onto and the end injective. Rank is at least $`\min(j,R)-s`$ except for the loss event.

For a second-stage requested prefix at $`j\le R-4s`$, the left endpoint is onto. If the right one is also onto at its own index, the whole block stays onto up to that index. Otherwise the right rank is at least $`R-2s`$, giving surplus at least $`2s`$ at $j$. For $`j\ge R+4s`$ the right endpoint is injective. If the left is already injective the claim follows. Otherwise its loss from its index is at most $`2s`$, so its rank plus the offset at $j$ is at least $`R+2s`$. Apply the rectangle estimate in both cases. The outside endpoints zero and $N$ are exact. Union over the polynomial number of prefixes and endpoints proves (10).

## Fine versions

Within each center choose independently $p$ further mixings $`P_j`$ by the same two stages at scale $`4s`$, with first blocks of length $`16s`$. At rank $r$ the equation matrix on $`Z=CY`$ has rows
```math
                      T_j=(P_j A)_{[r]} .                             \qquad (11)
```
By (10) the [two-stage argument](../l3-shared-amplification/codes.md#why-two-stages-suffice) applies at this scale. At each first midpoint $x$ the initial endpoint rank plus $`8s`$ and the final endpoint rank are both at least $`\min(x,\rho)`$. Thus first midpoint loss is at most $`f/2`$ except for the one-block tail above with $`f/2`$ replacing $s$. The second stage adds at most $`f/2`$ more loss by the same argument. Conditional failure of any required rank bound $`\min(r,\rho)-f`$ per fine version is at most $`32(n+1)(N+1)2^{-64u}`$.

Use the literal frame of $`A Z`$ at
```math
                         J_r=(r-32s,r+32s]                            \qquad (12)
```
with zero padding. A center's core at this rank is the first $`l=\max(0,r-32s)`$ rows of $A$. This supplies the [three geometric requirements](bridge.md#what-is-granted).

* By bandwidth of $`P_j`$ and its inverse, strictly below $`32s`$, (11) contains the core and uses only the frame rows modulo it. The core is onto on $`CW`$ by (10) since $`r\le\rho+d`$. The frame separates its kernel since $`r+32s\ge\rho+4s`$. On the ambient core kernel its rank is $`r-l+32s`$ by invertibility.
* By bandwidth of $A$ and its inverse the core contains the early units through $`e=\max(0,r-16S)`$ for large $n$. The rest after eliminating the early units and every row of (12) are supported on the band $`(r-16S,r+16S]`$. The common event for $C$ gives separation on the supported kernel of those early units by the band.
* In each fine system choose $t$ independent uniform lists $E$ of $d$ columns in the common $N$-space, and $t$ independent uniform $q$-bit linear label maps on the frame and auxiliary value. As in [the local rank calculation](section.md#a-common-block-of-rows), the kernel is separated by these data, a strict majority of maps per list are good and at a true rank some list is onto, with per-version failure at most $`n^{-12}`$ eventually including a union over prefixes and ranks. We also include here the protected digit routings of the ordinary scan, with the same tail since the per-family routes use independent mixes and the difference-space bound there is $`q_0-7`$.

Treat any such fine failure as an error of this whole version, covering every prefix. Given the center matrices, these choices and failures are independent across fine versions. The within-center exchanges use (2) with the center core and frame (12). They have independent interior choices conditional on all fine endpoints. Use the same mathematical events throughout that center, also at large block boundaries. Their truth does not depend on the success of received data. Even counting separate occurrences through all times gives at most $`n^4`$ choices eventually. Above the budget $b$ of (3) for either structural defects or bad edges between good systems, the conditional failure probability is at most $`2(n^4n^{-10})^b`$. Thus including (10) a center is structurally faulty with probability at most $`2^{-\Omega(s/u^2)}`$ given good $C$. Distinct centers use independent choices given $C$. This is the required input of (8).
