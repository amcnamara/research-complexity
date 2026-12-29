# One true branch already contains a growing window

Use [the specified raw experiment](local.md#fixed-experiment), [the physical terminal construction](host.md#statement) and the interface of [the reserved slack computation](reserve.md#the-sufficient-hypothesis). The implication below concerns the **actual live inputs** to (14). It does not need the correctness of (14), or even the existence of its other tests.

## Exponentially many choices on one range

Choose any full good block starting at $w$ in $`[P/4,P/2]`$ from the scan. Such blocks exist since only $`O(P/u)`$ weights have no good width. Keep its chosen $W$, $`a=w\bmod W`$, $`d=\lfloor u/16\rfloor`$, $`g=CW`$ and $`j=\lfloor W/8\rfloor`$. Apply (3) with this group count. Pick one eligible group $`i_*`$ and request **all** $n$ permission ports there. For any interval $`[q,q+d-1]\subseteq[0,n]`$ choose $`b=w-q`$ in (4). The margins allow this since $`n=o(P)`$. Every word in this interval now has raw weight $`w+|x|-q`$. At permission weight $q$ the fine vector $`c=m`$ is unique and independent of the positions of the ones. Throughout the interval this same vector stays live, with

```math
 c-m=(|x|-q)e_{i_*}.
```

In particular for **each** set $T$ of size $j$ containing $`i_*`$ the corresponding coarse vector in (13) is fixed, live and truthful. The guard $`E_T`$ stays zero. Every vertex has at least one star, so the count margin in (11) holds. All exterior bits in both polarities are constants. Even the inaccurate extra complement wires at that coarse color are all one on $T$. There are

```math
 M=\binom{g-1}{j-1}=2^{\Omega_C(u)}                              \qquad (15)
```

different vectors and distinct colors, since they are simultaneously live. This is one placement for all these tests. For arbitrary balanced groups the same concentration works away from the high-count margin of (11), by taking $T$ among the eligible groups with size a sufficiently small linear fraction of $W$ and reserving $`2W`$ fixed high ports there. The full (11) conclusion uses the indicated vertex ordering.

The argument also permits several designated groups. For each, request a chosen set of permission ports with at least $`q_i`$ ones. Replace $q$ by their summed lower endpoints, and bound the sum of weight increases by $`d-1`$. The slack vector then increases coordinatewise by precisely those amounts. Any $T$ containing the varying groups works. No independence of permission values is needed under this restriction.

## Freeze exactly what was purchased

Both $`R_{\rm old}`$ and $`R_0`$ in [the selector](branches.md#count-the-selectors-together) have at most a constant number of changes over the $d$ permission weights. This follows from (4), since the steps of the two numerators are one and $`d_D+d_H=O(1)`$, and the two divisors are fixed multiples of $`\ell`$ up to rounding. The constants can be large. The component rank $`\rho`$ is zero. Hence a **common** subinterval $`[q',q'+d'-1]`$ has length $`d'=\Omega(u)`$ and all these ranks fixed together. The fine block and coarse ranks are already fixed. This works on all points of these weights. It would not follow from a bound on variations along just one chain.

Thus any one of the tests indexed by (15), correct only on its true fiber of (11), restricts to a positive decision on that subinterval for the given column instance. An AND of tests may be taken as one. If they see the auxiliary wires, reproduce the positive gates using the fixed flags. This includes **all** color tables, omissions, old pruning gates and old outputs after flag substitution. The other colors need not be constant. One may also recompute every further positive gate in the charged cone. The fixed color itself could have been decoded in either polarity. Wires for the complements of arbitrary live indicators, or unrelated NOT transcripts, are not supplied. In total, for a branch cone of size $s$ the price is at most

```math
 s+O_C(P^7).                                                      \qquad (16)
```

Already charged preprocessing need not be counted twice. There is no dependence here on the number of wrong guesses. If validity were required just on an arbitrary distribution of signs or on the initial coherent rows alone, the implication would fail to follow.

## Smaller orders, literal cap and sharing

Take $p$ ports of the **same family** at a smaller order, a multiple of sixteen. Use its $p$ columns (12) with at most $`5p`$ nonzero entries. Add $`2p`$ dummy zero columns. Set $`n=3p`$ and $`q=p`$. Then (3) holds for all sufficiently large suppliers if

```math
 p\le c' P/(g\ell^2)
```

for a sufficiently small fixed $`c'\gt0`$ and $`p\ge d`$. The target on these permissions is unaffected by any dummy values. For **each** interval of at most $`d'`$ weights starting at $l$ on the $p$ source ports, turn on $`q'-l`$ dummy bits. This lies between zero and $`2p`$ since $`p\le q'\lt p+d`$. The one positive circuit agrees with (12) on that whole interval. The same padding works for any prescribed sparse binary column predicate in place of (12) within (3). This is a consequence about genuine growing monotone windows as well as low NOT count.

On all weights simultaneously take the single rank $`\lfloor|x|/d'\rfloor`$ of the smaller raw word and use its flags to turn on the first $`q'-d'\lfloor|x|/d'\rfloor`$ dummies. This selects one of the preceding substitutions. All counts, flags and dummy choices together take $`O(p^2)`$ binary gates, by prefix thresholds, a padded binary selector and direct ORs. There is **one copy** of the branch. Both smaller closures are correct by (12), even if their images in the larger host are strict supersets of rows or strict subsets of columns. Writing $`\ell_p=\log_2 p`$ gives

```math
 k\le\ell_p-\log_2 u+O_C(1),\qquad
 \text{size}\le s+O_C(P^7)+O(p^2).                                \qquad (17)
```

At a supplying subsequence take $p$ the largest multiple of sixteen below $`c'P/(g\ell^2)`$. Then $`p\to\infty`$ and $`\ell_p=\ell-O(\log_2\ell)`$. A supplying power strictly below eight suffices for the literal $`p^8`$ cap, as does $`s=o(P^8/(g\ell^2)^8)`$. A bare $`P^8`$ transfers by this argument at any fixed degree above eight. In general degree $`a_0`$ transfers at every fixed degree above $`\max(a_0,7)`$. At all supplying orders one may instead choose $P$ near a sufficiently large constant times $`p(\log_2 p)^3`$ for each desired $p$. The strict exponent criterion still works at every such order. The smaller overhead criterion in that direction is $`s=o(p^8)`$ for the chosen $P$. Any diverging $u$ yields a diverging gain, $`\Theta(\sqrt\ell)`$ yields the midpoint and $`\Theta(\ell)`$ the upper endpoint. On a supplying subsequence alone these conclusions hold along a subsequence. No thinning by a fixed polynomial power of the order is needed.

The implication requires the branch on the constructed instance, for example a family correct for every live pair satisfying (11). It does not infer such branches from an arbitrary small-NOT decision. Conversely, positive window tests of the desired width for all sparse binary column predicates would cover (11) simply by using (12) at the coarse weight interval. If separate tests are used for every starting weight, the physical copies must still be charged.

For a joint implementation let $`h_e`$ be the number of the $M$ cones in (15) using physical gate $e$, excluding the common preprocessing already priced in (16). Some branch costs at most $`\sum_e h_e/M`$. Hence total at most $`P^8`$ suffices for the literal smaller cap if, for example, $`h_e\le M/\ell^{25}`$ throughout. Here $`(g\ell^2)^8=O_C(\ell^{24})`$. At either target $`h_e=2^{o(u)}`$ also suffices. Completely shared gates can cost as much as their original price in every cone. The sum of their multiplicities cannot be replaced by the physical union size. The [same-order assembly](reserve.md) has no order loss when all the tests and preprocessing together fit the cap.

The placement is new relative to [the single-band comparison](../l3-short-bands/band.md) at `38dd1c475a467c036bfe4e2268965a4fefaed5c4`. Here a single group in a **specific live color** carries all changing data while the exterior and actual previous selectors are usable. The one-copy padding idea is shared. No use is made of a rank selector that would drop only a few times under arbitrary previous NOT producers.
