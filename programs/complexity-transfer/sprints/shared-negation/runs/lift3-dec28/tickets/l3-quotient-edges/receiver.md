# One shared count localizes the unresolved differences

**WINDOW · circuit · candidate.** Use the [matched system, graph of directions and physical comparison](directions.md). This construction uses only raw ports. The following condition suffices at every order and every integer $`2\le w\le c\ell`$ with $c$ a sufficiently small constant. Constants in the condition can be fixed before $c$.

## Which failures are rejected

Fix a trial block value $`b_e`$ in the wiring, for example zero, with **no** promise that it belongs to the projected domain. Draw a site graph $K$ with edge $e$ if $`B_e`$ contains a value different from $`b_e`$. Thus at any cut separating its components the only possible crossing value is $`b_e`$. One may add any fixed links to this graph, including all links. The following definitions use the resulting components. Call a component large if its size is at least $w$, both for this graph and for $J$.

Take a connected region of sites under the varying edges $`\dim D_e\gt0`$, with $`r_v\le1`$ throughout, that is inconsistent. There is an odd ungrounded class $C$ of live directions there. The small-region tests already suffice if $`|C|\lt w`$. Otherwise take $X$ to be the component of $K$ containing its edges. Require the following.

1. $X$ is large. Every site in a **small** component of $K$ admits its local vector of trial values.
2. For each pair $`(e,a)`$ with $`a\in B_e`$ and $`a\ne b_e`$ in $X$, call the pair resolved if $`b_e\in B_e`$ and $`(e,a+b_e)`$ belongs to a large class of $J$ or reaches ground. At most $`d w`$ pairs in $X$ are unresolved, with fixed integer $`d\ge0`$.

No bound is imposed on relative codimension or on unresolved pairs in other large components of $K$. Condition 2 also allows arbitrary wrong trial values on $`O(w)`$ edges, with an alphabet-dependent change of $d$. It permits arbitrarily many correct pins, at unknown locations, and arbitrary proper projected spaces through the trial point. A single origin is not included as input. Use the same tests for failures admitting just an odd ungrounded class whose indicator functions are linear and annihilate every local direction, even without the relative codimension bound. Indeed only these facts about $C$ are needed below.

A class containing $w$ nodes need not meet $w$ different sites. The free-boundary tests on connected sets of at most $`2w`$ sites cover an odd class with fewer than $w$ sites in $X$ too, since every contributing block lies inside $X$ and the sites supporting a connected class are connected in the underlying graph.

## Count what is resolved on the other components too

All large-class tests and the resolution predicate are increasing. Compute the merged scores of [the direction calculation](directions.md#one-increasing-count-distinguishes-separated-large-classes) on **both** $J$ and $K$. At their respective selected bins we have positive formulas with the bin indices fixed for whether two large components coincide or differ. Use also the positive guard
```math
                I=\bigwedge_v\big([v\text{ in large }K]\lor[b|_v\in A_v]\big).
```
Consider every direction root $r$ whose $J$ class is large and whose edge lies in a large component of $K$. The latter can be tested at a fixed endpoint because a large direction class consists of live nodes. Exclude the ground vertex from the list of roots. Let $`g_r`$ indicate these two sizes and $I$. For roots with $`g_r=1`$ write $X$ for that component of $K$.

Count all resolved pairs in large components of $K$ in a **single** positive sum $`Q_*`$. For each active root compute two more counts.

* $`P_X`$ counts all pairs in $X$, using reachability to the fixed endpoint in $K$.
* $`Q_{\rm out}`$ counts resolved pairs in other large components, using the separation rail of $K$ from that endpoint with both size tests.

These are exact at the selected score bins. If $`t_X`$ is the number of unresolved pairs in $X$, then
```math
                 P_X+Q_{\rm out}=Q_*+t_X.
```
At $`j=\lfloor Q_*/w\rfloor`$ pass the root by default when
```math
                P_X+Q_{\rm out}\ge(j+d+1)w .
```
This never passes for $`t_X\le dw`$. If it does not pass then $`t_X\lt(d+1)w`$. The count outside uses all the resolved pairs even if their components also contain many unresolved pairs. There is **no separate index** by location, root, or size. Charging only sites touching the direction root could miss the opposite endpoint of an edge that needs joint treatment.

## A positive test with the indices fixed

Pass any root reaching ground. For the remaining active roots compute the following test, independent of whether the default was used. Put $`m=2(d+1)w`$. Use a public family of $`2^{O(m)}O(m\log P)`$ two-colorings of the underlying graph. Every set of at most $m$ sites appears green with its outside neighbors red in some coloring. Indeed a random coloring has probability at least $`2^{-(D+1)m}`$ for any one set at degree bound $D$, and there are at most $`(O(P)+1)^m`$ sets. A union bound gives a fixed family. This uses the separation of [Cai, Chan and Chan, Section 2](https://www.cse.cuhk.edu.hk/~lcai/papers/rndspr.pdf#page=4) as in the [supported-sign calculation](https://github.com/amcnamara/research-complexity/blob/b4e0ce4afa1d01d652482dae1726d4637447ffbb/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-supported-signs/receiver.md). No sampling is done on the input.

For one coloring take its green connected components of size at most $m$ as parts, and all other sites as singletons. At every site permit an ordinary local point of $`A_v`$. Also permit the trial vector at a site certified by the $K$ separation test to lie in a **different large** component. For each part enumerate points satisfying exact agreement on internal edges. For an incidence with value $a$ leaving the part use these possible signs.

* If $`a=b_e`$, allow only zero.
* Otherwise require $`a,b_e\in B_e`$. Use $`Y_r(e,a+b_e)`$ for sign one and $`N_r(e,a+b_e)`$, including the ground alternative, for sign zero.

Compute the two possible parities of the boundary signs by the local ANDs and ORs, including the point tests. There may be neither. Combine choices from different parts by forming both sum flags, each the OR of two ANDs. Pass if even is possible for **some** coloring.

**Feasible input.** Only roots with $`g_r=1`$ and no default need a proof. Keep a common solution in $X$ and use trial vectors elsewhere. This agrees across its boundary, and is permitted by $I$ and the large-component separation tests. For every unresolved pair in $X$ put both endpoints into a set, of size at most $m$ by the default calculation. Some coloring puts both ends of each such edge together in one part. All nontrial crossing values used by this assignment are resolved. The two occurrences of each crossing value have a common sign by the direction comparison. They sum to zero. This uses no dimension hypothesis on a positive.

**Odd target.** At every root in $C$, all contributing sites are in $X$ and must use genuine local points. For analysis choose an actual origin from each $`B_e`$, choosing $`b_e`$ whenever available. The sign of every used boundary occurrence on a contributing edge is exactly its indicator under this origin. Indeed a trial value used there proves its presence, and any other boundary choice explicitly requires both values. Internal edge contributions cancel by agreement even on edges with no trial point in the domain. Elsewhere the indicator is zero, and a one sign would require connection to the root. Thus every admitted sum is $p_C=1$. If no sum is possible the test also fails. This applies to every coloring. The default never passes by condition 2, and $C$ is ungrounded.

## Combine all roots and the reviewed pair

Write $`h_r`$ for $`g_r`$ AND the disjunction of the three ways to pass, namely ground, default or possible even sum. Form $`G_0=\sum_r g_r`$ and $`H_0=\sum_r h_r`$. The first is increasing in raw ports. Only the second uses selected bins. At $`k=\lfloor G_0/w\rfloor`$ return $`[H_0\ge kw]`$. On any feasible system both sums agree. On an odd target at least $w$ roots are lost, and $`h_r\le g_r`$ everywhere. The output is zero there. Empty and small-region failures are rejected separately.

Each of the two graph scores, the count $`Q_*`$ and the count $`G_0`$ is positive and has range $`O(P)`$. Form their four bin tables before selection. No cuts of $`H_0`$ or $`Q_{\rm out}`$ are needed to form those tables. Include a fixed number of trials, graphs or projections and both applications if desired. AND their raw answers, with the core and conflict OR applied only to the socket answers. Join this bit $G$ to the reviewed pair by
```math
                            F_-\lor(F_+\land G).
```
Here $`Z=\{(F_-,F_+)=(0,1)\}`$ for the [actual tests](https://github.com/amcnamara/research-complexity/blob/e19221cea2f5b9a84a12e56f9555f32cd008740c/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-projections/review.md). The answer accepts every $U$, rejects every $`V\setminus Z`$ and rejects the residual negatives covered above in either application. Other residual negatives can still pass.

Before sharing, separate bin selectors could cost four logarithms per test plus the pair budget. Add their indices and the pair indices by [positive count tables and exact split decoding](https://github.com/amcnamara/research-complexity/blob/642400602e5a2a795358e39a32d0083dcc0ced0f/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-mixed-excess/cut.md#join-and-price). The total range is $`R=O(1+P/w+P/\ell)`$. The one padded selector costs $`4(2^{\lceil\log_2R\rceil}-1)`$ gates including $`\lceil\log_2 R\rceil`$ NOTs. Decoding costs at most quadratic in the total table length. The two graph calculations including all merged scores cost $`O(P^5)`$. Multiplex their cuts using the recovered flags in $`O(P^3)`$ gates. The root counts, default and final comparisons cost $`O(P^3)`$ using unary tables. Even separate coloring computations at every root cost $`O(P^2)2^{O(w)}O(w\log P)`$, bounded by $`O(P^4)`$ with the fixed small $c$. Include the small tests, normalization, core with one extra NOT, and the pair with $`O(P^{7/2})`$ gates. Thus the simultaneous price including the final answer is
```math
              O(P^5)=o(P^8/L),\qquad \ell-\log_2w+O(1)\text{ NOTs}.
```
This reaches $`\ell-L/2+O(1)`$ and $`\ell-L+O(1)`$ respectively at widths a small constant times $`\sqrt\ell`$ and $\ell$. Any slower diverging width in the range gives the indicated smaller growing saving. These conclusions hold at every fixed exponent strictly above five including the literal eighth power, on the respective restricted promises. No exponent depends on the saving, and there is no unrestricted subsequence claim.
