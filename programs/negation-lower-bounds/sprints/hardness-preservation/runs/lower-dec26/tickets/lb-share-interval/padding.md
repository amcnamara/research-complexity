# How an active discrepancy propagates through the suffix

Use this comparison only with an agreed prefix and an agreed upper **active** interval as in [equation (24)](band.md). It cannot establish that any discrepancy exists.

## The polynomial argument from the supervisor

Let the two rules ignore the same $P$ suffix bits. For one scalar statistic suppose their active counts agree through $V$ except possibly at totals $`a,\ldots,a+d`$ contained in that range. The statistic can be total rejections or rejections at one value of any fixed graph pin, always using the total including any pinned zero. Let $`c_j`$ be the active count difference at $`a+j`$.

At total $`a+x`$ for $`0\le x\le\min(P+d,V-a)`$ the padded difference is
```math
D_x=\sum_{j=0}^d c_j\binom P{x-j},\qquad
\frac{x!(P+d-x)!}{P!}D_x
=\sum_{j=0}^d c_j (x)_j(P+d-x)_{d-j}. \qquad (45)
```
The subscripts are falling factorials. When $`x\lt j`$ or $`x-j\gt P`$, a falling factorial vanishes just as the binomial does. The right side is a polynomial of degree at most $d$. For a nonzero profile it is nonzero at the first index with $`c_j\ne0`$, by triangularity. There are therefore at most $d$ matching totals in this range. Checking any $`d+1`$ distinct such totals for all three observations in [equation (2)](layers.md#1-three-integer-observations) forces the whole active band to agree. This implies full padded agreement through $V$ as well.

## Support, rank and sign changes on the upper interval

There is a stronger version on $`d\le x\le\min(P,V-a)`$. For the K3 lengths, $`P=n-r-Q\gt100w=V`$ eventually. Stack the active differences as a matrix with one row per index $j$ and one column per statistic. Delete zero rows, leaving $k$ rows of rank $b$. If $`k\gt0`$, the number of **simultaneous** padded matches in this upper interval is at most
```math
k-b . \qquad (46)
```
Also any nontrivial linear combination of the columns with a nonzero profile bounds this number by the sign changes of that profile, ignoring zeros. For example a one-signed discrepancy in a single statistic prevents a joint match at even one upper total.

To see this, every square minor of $`(\binom P{x-j})`$ with increasing row indices in the upper interval and increasing column indices in $`[0,d]`$ is strictly positive. For completeness, use the path cancellation of [Gessel and Viennot, Lemma 5](https://sites.math.washington.edu/~billey/classes/561.fall.2019/past.articles/Gessel.Viennot.1985.pdf#page=3) in the following array. A path starts at height $j$ and at each of $P$ steps stays or rises by one, ending at height $x$. The binomial counts just these paths. In the signed determinant expansion, exchange tails at the first shared vertex, breaking ties by least height then the first pair of source indices. This involution reverses sign. Disjoint paths preserve order, so their signs are positive. For ordered pairs $`(j_i,x_i)`$ one disjoint family has heights $`\min(j_i+t,x_i)`$ at step $t$. These start and end correctly because $`j_i\le x_i\le j_i+P`$, and the minima strictly increase with $i$.

If there are $m$ simultaneous matches, the corresponding $`m\times k`$ matrix on the selected support has rank $`\min(m,k)`$. Its kernel contains all the discrepancy columns, so has dimension at least $b$. This proves (46). For the sign bound, suppose the chosen scalar profile has $l$ successive nonempty blocks of constant sign after deleting zeros. If there were $l$ matching rows, choose those rows and combine columns within each block with positive weights given by the absolute values of the discrepancies. The resulting square determinant is positive by multilinearity and the increasing order of the blocks. Yet its columns would sum to zero with the alternating signs, a contradiction.

For [the band](band.md) we have $`d+1=O(\sqrt{wL})=o(w)`$. Thus either all active counts match or at least one statistic differs at all but $`o(w)`$ of the upper padded totals. This concerns the same deterministic output throughout. It makes no claim about changing the output to fill the band.
