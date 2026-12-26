# Even a valid common rank can be made unstable on these arrays

The [separation of tests on cheap cuts](contrast.md) has a version using **all** the individual rank requirements, conditional only on existence of the starting ranks. We also separate the concrete [averaged condition (34)](sweep.md) from its [degree counterpart](https://github.com/amcnamara/research-complexity/blob/c7f41f6e189f457f70f0576a3a6a701c4ef1c274/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/reports/degree-sweep.md). This addresses the distinction between choosing a well-behaved rank and deducing stability for a rank already given.

## A positive cut throughout an interval of the array sweep

Fix any integer $`p\gt4`$ in (32) and use the same $`b,q,M,V,N`$. Choose the following permissible parameters of the encoding.

* Each position of the parity system occurs in at most $`\lceil\sqrt M\rceil`$ rows. Indeed with $`n=M`$ in [the random construction](controls.md), for $`l=\lceil\sqrt M\rceil`$ the additional failure probability is at most $`M\binom{2M}l(8/M)^l=o(1)`$. The previous union bound leaves room.
* Assign distinct binary strings of length $`r_0=\lceil\log_2 M\rceil`$ to the selectors using complementary pairs, with one remaining string if necessary. No bit value is requested by more than $`\lceil M/2\rceil`$ selectors.

The existing graph, pin counts and game proof use these choices without new vertices. Consider any array with **one** nonempty row, having $`M/2\le z\le3M/4`$ high positions. Let $W$ be the number of nonisolated vertices, fixed by the construction. The number of control vertices is at least $`384M`$ since there are at most $M$ basis parts. There are $`1024M-3M-o(M)`$ fillers, so $`W\ge1405M-o(M)`$. Make the following two positive marks on each vertex, rounding degree cutoffs up,
```math
A_v=[\deg(v)\ge W-3M/4],\qquad B_v=[\deg(v)\ge W-7M/4].
```

Within the nonisolated graph the first mark holds exactly outside the $M$ selectors and the $M$ demanding address vertices. The second holds everywhere except on the $`M-1`$ empty-row selectors. Both are false on isolates. Here is the accounting.

* A selector whose row has $t$ ones has degree $`W-2M-128r_0+t`$ because it misses the other selectors, the zero data positions, and one half of each of its control parts. A demanding vertex has degree $`W-M-2+x`$ with $`x\in\{0,1\}`$ the entry in its column in the nonempty row.
* In a control part at most $`256(1+8\lceil\sqrt M\rceil)`$ vertices can be missed in the controls including the part itself. The field assigned to that part, if any, affects at most $`\lceil M/2\rceil`$ nonneighbours among selectors or at most $b$ among the choices for a single bucket or flag. We have $`b=o(M)`$.
* Every other main vertex misses $`o(M)`$ main vertices. For a bucket this uses $`b=o(M)`$ for its own part. All the section choices and matching row options together have size $`O(q(m+1)m^2)=o(M)`$. An idle address misses at most eight bucket options and its partner. The bit requirements on any single vertex cost at most $`128\lceil\log_2 M\rceil`$ missing edges.

Retain the marks and the positive image
```math
x'_{uv}=x_{uv}\land (A_u\lor A_v).
```
This removes the $z$ high data positions and **all** $`\binom M2`$ edges between demanding vertices. It removes no other high edge. Consequently the bit vector $`(x',A,B)`$ has one fixed weight over the entire interval and all prescriptions. The count is
```math
C-\binom M2+(W-2M)+(W-M+1)
```
with $C$ the number of high pins outside the array. All marks and all edges are included.

On this image an ordinary test identifies selectors and demanding vertices. They are precisely the nonisolated unmarked vertices for the first mark, with new degrees $`W-2M-128r_0`$ and $`W-2M-1`$ respectively. The second mark identifies the unique formerly nonempty selector row. Restore the clique on demanding vertices. Set the whole distinguished row high and all other rows low. This is a graph of (32) with its original controls. Since the host has a perfect matching, the [ordinary polynomial size test](relabel.md) returns one **exactly** when that row is the programmed selector. No labelling is assumed.

Implement this test by positive gates on the fixed weight of $`(x',A,B)`$ by substituting thresholds on other positions for its negative inputs. Compose with the positive image. Also require more than $`V/2`$ vertices of original degree at least $`2V/3`$. This guard always holds on our interval by the degree counts above. It fails on every histogram of the supervisor's degree sweep at this order if $`V=12m'`$, since outside its $`f\lt V/2`$ fillers no degree exceeds $`f+2m'\lt 8m'`$. Here $`m'`$ is its host length, distinct from our $m$.

We obtain one polynomial positive cut $T$ constant zero on the degree-sweep histograms. In the first row of the array sweep it has orbit mean one when the selector names that row, zero when it names any other row. Both are legal prescriptions for the very same $X$. This holds on **every** array in the indicated index interval, even if its columns are arranged adversarially.

## Retaining the level tests

Suppose **any** common rank $r$ as in [the unrestricted result](rank.md) exists, with $L$ values. For an arbitrary positive polynomial cut $T$ let
```math
H=2L+\lceil N/\log_2 N\rceil,\qquad r'=r+HT . \qquad (37)
```
This still has $`O(N/\log N)`$ values. Below $L$ the new cuts are the old cuts OR $T$, in the gap they are just $T$, and above $H$ they are $T$ AND the corresponding translated cuts. Each attained level determines the old level uniquely. Thus the very same positive level tests work for all projections, with constants on unused levels. This is a uniform preservation of the price exponents up to a fixed change.

Use the preceding $T$ at the orders of this array family, zero elsewhere. One can fix a single essential host at each of infinitely many $m$, for instance the cycle with $m$ edges for even $`m\ge4`$. Then for every index of the first row with $`M/2\le z\le3M/4`$ the new $`D_z`$ of (34) is at least $`H-(L-1)\ge N/\log_2 N`$. Thus for these hosts the sum alone is
```math
\Omega(MN/\log N)=\omega(M^2q),
```
since $`M/q=m^4`$ and $p$ is fixed. This violates (34) even for $`e=1`$ and violates (31). In particular if the unrestricted logarithmic criterion holds, there **exist valid ranks** failing these conditions on this family. This rules out simply deducing them for every valid rank. The test distinguishes active from inactive row choices. The proof does not force large errors on a specific pair of laws conditional on both using the active row.

If logarithmic bands hold, start (37) with the weight rank. Its degree-sweep ranges are zero and remain zero under this cut. Hence these degree ranges can vanish even for a rank violating (34) with all its level tests intact.

Conversely, still assuming bands, the triangle example can be used as a **single binary cut** in (37). At each large even degree-sweep host length fix a cycle host. For at least $`m^2`$ indices the triangle counts of the switched and unswitched graphs differ by $`\Omega(m^3)`$ as proved [here](contrast.md#a-game-invariant-with-large-ranges-at-the-degree-indices). Among at most $`\binom{12m}3`$ integer thresholds, one therefore separates $`\Omega(m^2)`$ indexed pairs by averaging. Use this threshold at that order and zero elsewhere. From the weight rank this produces valid ranks with zero game oscillation and total degree range at least $`\Omega(m^2 H)`$ along this subsequence. These violate the degree test.

All these conclusions concern particular ranks and fixed experiments. The **existence** of some suitable stable ranks remains equivalent to bands by the earlier results. Neither the cut nor (37) presumes that the unrestricted ranks actually exist.
