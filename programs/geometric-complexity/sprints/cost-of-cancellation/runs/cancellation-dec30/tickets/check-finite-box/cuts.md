# An exact test on visible coefficients

This is the cut and size calculation for the finite neighborhood claim in [the pinned construction](../dense-mixtures/contraction.md), revision `663628d156324a360a8616f0441af114a80999f9`. It keeps the simultaneous updates, changes the error allowance and the way mistakes are charged, and uses blocks of ranks from just one part. All bounds count physical binary maxima, with signed linear combinations, fan-out and equations free.

## What the test must do

Use the [price pattern (1)](../dense-mixtures/variation.md#rows-winners-and-columns), with $`n=t+p+q`$, positive part sizes $`t,p,q`$, $`0\lt\delta\le1/128`$ and $`P\gt pq(1+\delta)`$. Work first at unit scale. Check the prescribed selector singles $P$, selector pairs $`-2P`$, zero payload singles and within-part pairs, cross weights $`1-\delta\le X_{aj}\le1+\delta`$ and selector-payload entries $`-b_{iv}`$. Bound each total between zero and its incident weight and check the total assigned per selector equals the full edge weight. These are linear conditions. For a single selector suppress $i$ and put

```math
 V(A,J)=X(A,J)-\sum_{a\in A}b_a-\sum_{j\in J}b_j,\qquad
 X(A,J)=\sum_{a\in A,j\in J}X_{aj}.
```

Every feasible split gives $`V(A,J)\le0`$ since the selected endpoints pay at least the internal edges. Conversely, for the support bound we only need the inequalities. With one selector the score is $`P+V(A,J)`$. With zero or at least two, the penalty term is nonpositive and the remaining score is at most $`pq(1+\delta)\lt P`$. One selector and empty payload attain $P$. All tests below see just $`X,b`$. They must detect a positive maximum even at totals coming from **no** feasible split.

## Correcting an order

Take any maximizing pair $`(A,J)`$, put $`S=A\cup J`$, and for each label $v$ let $`Q_v`$ be the opposite part of $S$. Read $X$ symmetrically across the two parts. Write

```math
 r_v=|Q_v|,\qquad g_v=b_v-X(v,Q_v),\qquad d_v=|g_v|.
```

Removal gives $`g_v\le0`$ inside and addition gives $`g_v\ge0`$ outside. For left and right subsets $`I,T`$ both inside, the gain from deleting them is $`\sum_{v\in I\cup T}g_v+X(I,T)`$. The last term corrects double subtraction. For subsets both outside, the gain from adding them is $`-\sum_{v\in I\cup T}g_v+X(I,T)`$. Thus in either case

```math
 (1-\delta)|I||T|\le X(I,T)\le \sum_{v\in I\cup T}d_v. \qquad (1)
```

Consequently at least one part has every outside gap at least $`(1-\delta)/2`$. A pair of exceptions would violate (1) on singletons. This includes a full part by vacuity.

Use spacing $`\eta=1/(1024n)`$ and round down to a translated grid, denoted by brackets. Start at $`z_v=[b_v]`$. Sort each part by its estimates, resolving ties by a fixed ordering of the labels. Let $`k_v`$ be a nearest integer in the range from zero to the opposite part size, with a fixed rule for ties. Use the first $`k_v`$ opposite labels as $`M_v`$. Update both parts from the old estimates by

```math
 z'_v=\left[b_v-\sum_{u\in M_v}(X_{vu}-1)\right],\qquad
 r_v+g_v=b_v-\sum_{u\in Q_v}(X_{vu}-1).
```

For a fresh error calculation take

```math
 e_v=\left(|z_v-(r_v+g_v)|-d_v/2\right)_+,\qquad
 E_L=\sum_{a\in L}e_a,\quad E_R=\sum_{j\in R}e_j,\quad E=E_L+E_R .
```

Let $`\ell`$ be the number of omissions from $J$ among the first $`|J|`$ right positions. Pair the omissions bijectively with the intruders. The estimate of each intruder is at most that of its paired omission, including at a tie. Their target centers are $`|A|+d_{\rm in}`$ and $`|A|-d_{\rm om}`$, respectively. The two gaps therefore sum to at most twice the two errors. Write $B$ for the total gap of those $`2\ell`$ labels, so $`B\le2E_R`$.

For each left label $a$, comparison with the prefix of length $`r_a`$ gives $`|M_a\mathbin{\triangle} J|\le 2\ell+|k_a-r_a|`$. Since $`r_a`$ was available,

```math
 |k_a-r_a|\le 2|z_a-r_a|\le2e_a+3d_a,\qquad
 e'_a\le\eta+2\delta e_a+
           \left(2\delta\ell-(1/2-3\delta)d_a\right)_+ . \qquad (2)
```

Indeed the error before subtracting the new allowance is at most $`\eta+\delta|M_a\mathbin{\triangle} J|`$. Apply (1) twice to **any** left set $I$, pairing its inside portion with all the omissions and its outside portion with all the intruders. Addition gives

```math
 (1-\delta)|I|\ell\le\sum_{a\in I}d_a+B .
```

Use exactly the set where the last term in (2) is positive. Since $`2\delta\le(3/128)(1-\delta)`$ and $`3/128\le1/2-3\delta`$, its sum is at most $`3B/128`$. This also handles $`\ell=0`$. Thus

```math
 E'_L\le p\eta+E_L/64+3E_R/64,\qquad
 E'_R\le q\eta+E_R/64+3E_L/64,\qquad E'\le n\eta+E/16 .
```

The estimate holds for each maximizing cut, whether or not the permutations ever stabilize. Initially $`E\le n(\delta n+\eta)\le n^2`$. After $`s=\lceil\log_2(2n)\rceil`$ rounds,

```math
 E\le n^2/16^s+16n\eta/15\le 1/(16n^2)+1/960\lt 1/16 .
```

The parent uses a quarter-gap allowance in (31). With that allowance the wrong right gaps cost at most $`4E_R/3`$, the nearest bound uses $`5d_a/2`$, and a positive penalty requires $`d_a\lt\ell/4`$. For this set (1) gives $`|I|\ell\le2B`$, so the sum of penalties is at most $`16\delta E_R/3`$. The resulting factor $`(2+16/3)\delta\lt1/8`$ suffices with the parent's stated round count as well.

## Exact value at the final order

The error definition gives the following separation. Inside estimates are at most $`r_v+1/16`$. Outside estimates are at least $`r_v-1/16`$, improved to $`r_v+(1-\delta)/4-1/16\gt r_v+1/16`$ on the part with large outside gaps. The common count within a part makes its chosen subset a prefix there. On either part nearest integers satisfy $`k_v\le r_v`$ inside and $`k_v\ge r_v`$ outside, including at endpoints.

Try both orientations. Suppose the right part has increasing ranks $`\rho(j)`$ from one and let $`J_l`$ be its first $l$ labels. Set $`H_a=k_a`$ and compute

```math
 D_a=\sum_{\rho(j)\le H_a}X_{aj}-b_a,\qquad
 E_j^*=\sum_{H_a\lt\rho(j)}X_{aj}-b_j.
```

For every $`0\le l\le q`$ form

```math
 T_l=\sum_{\rho(j)\le l}E_j^*+
       \sum_{H_a\lt l}D_a+\sum_{H_a=l}(D_a)_+. \qquad (3)
```

This is the **restricted** maximum of $`V(\cdot,J_l)`$. For $`H_a\lt l`$ force inclusion. Its contribution is $`D_a`$ plus the increments strictly after $`H_a`$ through $l$, supplied by the first sum. For $`H_a\gt l`$ force exclusion, contributing zero. Equality admits either choice and contributes the positive part. These choices are attained simultaneously, even when an arm vanishes. At a recovered prefix $`l=|J|`$, every member of $A$ is allowed and every nonmember can be omitted. The largest value across both orientations is the true maximum. Requiring all values nonpositive is therefore sound. No assertion that (3) optimizes freely at *other* prefixes is needed.

## One neighborhood, even for a menu of ties

At each price in the finite menu consider every affine form

```math
 b_{iv}-\sum_{u\in M}(X_{vu}-1)
```

for every selector, label and subset of the opposite part, including the empty set. The constants here are at unit scale. For an empty menu add one feasible point first. The forms forbid only finitely many translations modulo $`\eta`$. Choose a translation $`\theta`$ outside them, and $`0\lt\epsilon\lt\eta/4`$ smaller than half the minimum distance from any of their values to $`\theta+\eta\mathbb Z`$. In $W$ let $U$ require all these distances to exceed $`\epsilon`$. It is relatively open and contains the entire menu by continuity. This choice works before any sorting and includes all changes of hidden allocation that preserve the same price. The exponential list defines the neighborhood and is absent from the circuit.

Use fixed bounds $`[-2n,3n]`$ for the rounded estimates, with room at each end from the incident bounds. There are $`O(n^2)`$ grid positions. Find the greatest grid point below each raw input by trying index bits from high to low from the lowest position. At each candidate use the signed difference $x$ of input and grid point and compute

```math
 u=\min(1,\max(0,(x+\epsilon)/(2\epsilon))).
```

Require $`\min(u,1-u)=0`$ at each step, require the index in range, and require the raw input between the reported grid point plus $`\epsilon`$ and the next minus $`\epsilon`$. These are linear checks on gate outputs. Every intended price passes. On any passing input the returned index is correct. The grid contains every candidate threshold that can be relevant to the search, and oversized trial indices can simply be compared with their extrapolated grid points. All thresholds have the same translation.

For integer data compare at half-integers by the same clipping formula with margin $`1/2`$. In particular each predicate that a nearest clipped count is at least a given integer is a threshold on the grid **index**, precomputed with the chosen equality convention. A further binary search suffices. Composite integer keys with a final serial field are packed by fixed radices. Integer keys may carry bounded real tags. For $`u\in\{0,1\}`$, $`|v|\le C`$, the selector

```math
 \min(v_+,Cu)-\min((-v)_+,Cu)
```

equals $`uv`$. All these bounds are required only along valid computations and follow by induction starting from the linear checks and verified roundings. Each comparison and exchange of a constant number of fields costs a constant number of binary maxima. Use the [Ajtai–Komlós–Szemerédi sorting theorem](https://doi.org/10.1007/BF02579338) for $`O(N\log(2N))`$ comparators on $N$ records. Use a second sort by serial to restore positions as needed. This is the sole external network size input. A replacement charging a second logarithm per sort would require another argument for the stated bound.

## Shared weighted prefixes

Given $t$ right orders and integer prefix lengths $`H_{ia}`$, compute all

```math
 \sum_{\rho_i(j)\le H_{ia}}Y_{aj}
```

for one real matrix $Y$, either $`X-1`$ entrywise or $X$. The transpose operation handles the opposite orientation. For $`E^*`$, sort the left labels by $`H_{ia}`$ and find the lengths $`\#\{a:H_{ia}\lt\rho_i(j)\}`$ by merging the two parts, right first on equality, and counting preceding left labels. Restore by label. This gives exactly the strict sum via the transpose. For (3) sum the right contributions in rank order. Sort left records with a marker last at each key $`0,\ldots,q`$, and scan both $D$ and its positive part. The previous marker and the difference at the current one supply the strict and equal terms. Use a zero predecessor for key zero.

Let $`\omega=\log_2 7`$ and $`m=\lceil n^{(\omega-1)/2}\rceil`$. In the following calculation the blocks are on the right ranks alone.

1. For each multiple $`h=0,m,2m,\ldots\le q`$, form the $`t\times q`$ matrix of bits $`[\rho_i(j)\le h]`$ and multiply it by $`Y^\top`$. For each query select the answer with $`h\le H_{ia}\lt h+m`$. The indicators and selections take $`O(n^2\lceil n/m\rceil)`$ maxima. Index zero handles partial first blocks.
2. Pad square matrices with zeros to a power of two below $`2n`$. Apply the [seven products, pp. 354–355](https://deltadbu.github.io/UCAS_algorithm_course/Lectures/Lec5-Matrix-Multiplication-Strassen1969.pdf#page=1) recursively. A leaf multiplies an integer by a real. The absolute bounds are $`2n`$ and $`4n`$ because each input combination at most doubles per level. Shift the integer by its bound, recover its bits by half-integer comparisons and multiply each bit by the signed real using the selector above. Recombine linearly, undoing the shift. Each product of matrices takes $`O(n^\omega\log(2n))`$ maxima, including negative combinations and arbitrary reuse.
3. Each query has at most $m$ more slots $`h+1,\ldots,h+m`$. Mask out ranks beyond $`H_{ia}`$ and substitute a valid dummy address there. In one batch read the label at each selector and rank, then in a second batch the entry at each left and right label pair. In each batch sort all requests with one source per address, sources first and serials distinguishing duplicates. Scan through the sorted list, replacing a carried value at each source by a bit selection. Restore by serial and apply masks. Both batches together use $`O(n^2m\log(2n))`$ maxima since each has $`O(n^2m)`$ records. The scan has no depth constraint.

The parent blocks the merged list instead. At a label the earlier opposite labels are exactly the desired prefix, with the strict inequality on the right because right labels come first at equality. A bit matrix per block counts earlier blocks via the same products. Ordered pairs within blocks account for at most $`t(p+q)m`$ additional requests, with type and order masks. Both approaches charge duplicate reads.

Sorting, rank recovery, rounding, scanning and final linear tests fit within the same bound. Over all selectors one simultaneous update or final evaluation costs

```math
 O\left((n^\omega\lceil n/m\rceil+n^2m)\log(2n)\right)
   =O\left(n^{(3+\log_2 7)/2}\log(2n)\right).
```

There are $`O(\log(2n))`$ rounds. The constants are absolute. The neighborhood changes numerical constants, never the number of steps. This establishes the count both for the binary maxima and for the linear checks on their exact outputs.
