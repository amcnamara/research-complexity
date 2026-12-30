# One paid graph answering the crossed prices

**Author control.** In [the original equal-size projection (1)](collisions.md#1-one-objective-space) there is a single homogeneous signed graph with $`O_A(D\log D)`$ physical binary maxima. Its scalar $`\widehat F`$ satisfies $`\widehat F\le F`$ on all real prices. It agrees with $F$ on all the following tests at once.

1. Open neighborhoods of the [parent probes, opposite-mode crossings and three-group swaps](../paired-chains/reuse.md), with the other pairs frozen as there. Take all positive lengths, all modes and any choice of the tested pair in each payload.
2. Open neighborhoods of **every** [three-group intersection test](collisions.md#2-a-family-of-crossed-prices), including both executions, all permutations, every assignment, any sentinel, arbitrary overlaps and ties. Dense active lists and different simultaneous winners in different modes are allowed.
3. Arbitrary real mixed tables if, for each mode and pair, one of its private lists has at most $`R=\ell`$ lengths within $`3\|C_{se}\|_\infty`$ of its own maximum. The side and lengths can vary freely. There is no promise on item scores.
4. Arbitrary private prices if in each table at most $`r=\lfloor(\log_2\ell)/2\rfloor`$ raw threshold **rows**, or at most $r$ cumulative rows, are nonzero. Locations and entries can vary freely across pairs. This includes all tags with zero mixed prices.

The last two guarantees can be used locally wherever they hold. A winning mode only needs equality for its own pairs. The graph is fixed before any prices, with no random choices in evaluation. Section 6 gives a strict loss outside the tests. The construction gives no all-price support identity.

## 1. A lower estimate with a continuous index

All computations below use affine gates and binary maxima. Negating both inputs and the output implements a minimum. Each hinge costs one maximum. Fix one payload and pair. Write $`t=\max_{ij}|C_{ij}|`$ and $`H=2t`$. For each mode let $`M_X=\max_i X_i`$ and $`M_Y=\max_j Y_j`$. Use normalized lists

```math
 x_i=\max(-H,X_i-M_X),\qquad y_j=\max(-H,Y_j-M_Y).
```

Replacing the private scores by these lists and adding back $`M_X+M_Y`$ preserves the pair optimum. At a clipped entry, replacing its length by an original best private length gains $H$ in normalized private score and can lose at most $H$ in the table. Apply this on both sides as needed. Every original optimum remains optimal. This includes $`t=0`$.

Here is a shared calculation for a list $`a_i\in[-H,H]`$, $`0\le i\le p`$. Nonnegative priorities $`d_i\le3H`$ will be specified later. Lay out consecutive intervals of lengths $`d_i`$ starting at $`S_i=\sum_{l\lt i}d_l`$. Use the $`3R+1`$ markers $`u=kH`$, $`0\le k\le3R`$. Inside interval $i$ put

```math
 V=\min(H,u-S_i,S_i+d_i-u),\quad
 I=\min(V,iH/p),\quad P=\min(V,(a_i+H)/2).                            \qquad (5)
```

At endpoints or outside all intervals return three zeros. No discontinuous test is needed. To get a tag $`\min(V,b_i)`$ with $`0\le b_i\le H`$, put $`v_i=\min(d_i/2,b_i)`$. Subtract the lengths covered to the left of $u$ by the second family from those of the first,

```math
 [S_i,S_i+v_i],\qquad [S_i+d_i-v_i,S_i+d_i].
```

Completed intervals cancel, and within the current interval the difference rises to $`v_i`$, stays there and falls to zero. Taking $`b_i=H,iH/p,(a_i+H)/2`$ gives (5). If $`H\gt0`$, $`d_i=3H`$ and at most $`R-1`$ earlier intervals have positive length, some marker in $`[S_i+H,S_i+2H]`$ gives $`V=H`$. Indeed take the first grid point at or above the left end.

For a receiving list $`b_i\in[-H,H]`$, let $f$ be the covered length to the left of its argument for the intervals $`[4iH,4iH+b_i+H]`$. They have disjoint interiors. Define

```math
 Q(w)=f(w+2H)-f(w)-H,\qquad
 L=(2P-H)+Q(4pI)-8p(H-V).                                           \qquad (6)
```

Here $L$ is one local score. The function $Q$ is 2-Lipschitz, and $`Q(4iH)=b_i`$. The distance of $`4pI`$ from $`4iH`$ is at most $`4p(H-V)`$. Also $`2P-H\le a_i`$. Thus (6) is always at most $`a_i+b_i`$ for the **same** index and is equal when $`V=H`$. For zero tags use index zero in this bound. At $`H=0`$ all normalized scores and returned values are zero. The penalty in (6) prevents a fractional index from mixing the merits of incompatible choices.

[Signals.lean](Signals.lean) checks the clipped replacement inequality, the difference of covered prefixes inside one interval, the Lipschitz bound on the lookup, and the safety and exactness inequalities of (6) given the exact read at the intended key. Producing the prefix values and exact keys is proved here on paper.

## 2. Physical cost of the simultaneous reads

Use the [interval calculation of permutation-masks, Section 3](../permutation-masks/local.md) at `02bf5c3436730c40963a637714a421576c5ece83`. For $`m'`$ disjoint-interior intervals and $`l'`$ requests add an empty interval at every request. Sort starts and ends separately. The sorted endpoints obey $`s_j\le t_j\le s_{j+1}`$ where defined. The first inequality follows by order statistics. A strict failure of the second leaves two intervals crossing a cut between those endpoints. The covered length at $`s_j`$ is the affine prefix $`\sum_{i\lt j}(t_i-s_i)`$, since the sorted lists give the original coverage counts away from endpoints. Equal starts receive equal values.

Reverse the start sorter. At an ascending comparator on $`a,b`$ save $`[a-b]_+`$ from the forward step. For sorted tags $`c\le d`$ return $`c+v,d-v`$ with $`v=\min(d-c,[a-b]_+)`$. Monotonicity and the 1-Lipschitz bound for covered length make this exact, including ties and empty intervals inside other intervals. Thus all the requests together cost $`O((m'+l')\log(2+m'+l'))`$ physical maxima by [Ajtai, Komlós and Szemerédi, abstract](https://link.springer.com/article/10.1007/BF02579338). This pays for both sorters and one return comparison per start comparator. Formula (6) uses two requests to the same list per marker. Repeated indices and arbitrary request order do not affect the count.

## 3. Which requests the graph makes

Run the following fixed passes. Each row of the table specifies a sender, its receivers and a final addition to (6). Restore $`M_X+M_Y`$ on every pass. Subscripts on $x,y$ always refer to the **same** mode.

| Sender indexed by varying length | Receivers | Add |
|---|---|---|
| $`a_i=x_{\alpha i}`$ for each mode | $`b_i=C_{ij}`$ for every $j$ | $`y_{\alpha j}`$ |
| $`a_j=y_{\alpha j}`$ for each mode | $`b_j=C_{ij}`$ for every $i$ | $`x_{\alpha i}`$ |
| $`a_j=C_{ij}`$ for each row $i$ | $`b_j=y_{\alpha j}`$ for every mode | $`x_{\alpha i}`$ |

For the first pass use **three separate** priority rules. Take $`d_i=3\min(H,[u_i]_+)`$ for each rule, with

```math
 u_i=2(3t+X_i-M_X),\qquad
 u_i=32(X_i+t/4),\qquad
 u_i=32(X_i-\max(t,M_X,M_Y)/2).                                     \qquad (7)
```

In the last two rules set $`d_0=0`$. In the second pass exchange the private sides. For the third pass use $`d_j=3\min(H,[8(C_{ij}-2t/3)]_+)`$. Take the maximum over all returned scores, the border scores $`M_X,M_Y`$, and the estimates in Section 4. Sum over the pairs of each mode, add its offset and maximize over modes and endpoints as in (1). Every estimate is safe separately. No stage combines a private score from one selector with another selector's private score.

For $`k=k_s`$, the first pass generates the tags of $k$ lists at cost $`O(k(p+R)\log n)`$. Each of $`p+1`$ receiving lists of size $`p+1`$ handles $`O(kR)`$ requests together. The second pass is symmetric. In the third pass $`p+1`$ senders serve $k$ receiving lists with $`O(pR)`$ requests each. Including final reductions, this costs $`O(R(k+p)p\log n)`$ per table. Summing gives

```math
 O\big(R(MEp+L)\log n\big)=O_A(D\log D),
 \qquad MEp=\Theta_A(D/\ell),\quad R=\ell.                            \qquad (8)
```

The original item and length calculations cost $`O(Mhz\log(2+z))=O_A(D\log D)`$ by [paired-chains, Section 2](../paired-chains/control.md#2-the-graph-and-its-split). These read the original prices, including all item ties. All priority rules and routing operations are signed affine or paid comparisons, shared by fan-out in one graph. The bill counts each physical maximum once in every topological order, regardless of which prices or ties use it.

## 4. Arbitrary prices on several mixed rows

Use a fixed family of subsets $`S\subseteq[p]`$ realizing all traces on any $r$ positions. There is such a family of size $`O(2^r r\log(2+p))`$ for $`1\le r\le p`$. For $`m'`$ independent fair subsets the union bound on failure is $`\binom pr 2^r \exp(-m'/2^r)`$. Fix one successful family, which covers smaller sets by extension. This is the usual universal set bound, e.g. [Saharoy and Vaya, p. 2](https://arxiv.org/pdf/1606.01376v1). Only existence is used.

For each mask use both possible lists

```math
 B_j=\sum_{i\in S} C_{ij},\qquad
 B_j=\sum_{i\in S}(C_{ij}-C_{i-1,j}).
```

For each such list take $`A_i=\min_j(C_{ij}-B_j)`$, including the border. Offer each mode the estimate

```math
 \max_i(X_i+A_i)+\max_j(Y_j+B_j).                                    \qquad (9)
```

Always $`A_i+B_j\le C_{ij}`$. If at most $r$ rows of $C$ are nonzero, every row occurs as a whole list $B$ by isolating its index among the active rows, or selecting none. If instead at most $r$ rows of raw prices $w$ are nonzero, at most $r$ first differences of cumulative rows are nonzero. Select their trace up through the desired index in the second formula. Again the full desired row occurs, so its $`A_i`$ is zero. Taking a maximizing row proves exactness for arbitrary private prices, even with ties. In fact the two sparse types can differ by pair.

The preprocessing of $A$ costs $`O(p^2)`$ per list for all modes together. Each mode pays $`O(p)`$ per list. At $`r=\lfloor(\log_2\ell)/2\rfloor`$ the family size is $`O(\ell^{3/2}\log(2+\ell))=o(\ell^2)`$. The total $`o(\ell^2)(L+MEp)`$ fits (8). This optional pass uses nonuniform fixed masks and needs no input advice.

## 5. Verification of the open tests

If $`t\gt0`$, every optimum has both private deficits at most $`2t`$. Thus the first priority in (7) gives a full interval to each optimum and gives no length positive priority at deficit at least $`3t`$. The third guarantee follows by (5)–(6). When $`t=0`$ the graph is exact unconditionally.

For the [parent's private probes and two-mode conflict](../paired-chains/reuse.md#4-why-the-identity-alone-misses-conflicts), every private list has a unique best length with a strict gap when the mixed table is sufficiently small. The preceding guarantee applies throughout a neighborhood. In particular two different selectors each raised on just one side cannot defeat the endpoints by pooling.

For the [parent's unit tests and all their swaps](../paired-chains/reuse.md#5-a-priced-obstruction-to-separated-alternatives), the frozen pairs stay at zero length under small perturbations. The active part has one unit boost in each of the three groups. Each winning mode has a winning cell using at least one boost, since value at least one is possible. This persists in the sense that only alternatives attaining the original maximum can win sufficiently near the test. A boosted private index alone in its list has full priority by the last rule of (7) and every other positive index there is inactive for this rule. A boosted table entry alone in its row has full priority in the third pass. This covers every possible winner. For payloads with zero mixed price the private boost argument still holds for small nonzero $t$. At zero use exactness directly. These tests include the crossed objectives at which the three boosts cannot be simultaneously realized.

In the [intersection experiment](collisions.md#2-a-family-of-crossed-prices) we have $`t=24`$. Each permutation entry gets a full interval as the only active entry in its row in the third pass. This covers all interior winners of the ordinary modes. For each reserved mode the fixed column or fixed row has its private score $`-2`$ with all other positive scores on that side $`-40`$. The middle rule of (7) covers it alone. For the designated mode in the second execution an unmatched target has both scores $`-5/2`$ and all others disabled in that pair, again covered. A matched target is already covered by the third pass. All remaining winning pairs take the border. The strict gaps in the scores and in these priority tests survive small simultaneous perturbations. Thus the equalities hold on full open neighborhoods, including at the centers and at resolved ties. This proves the same signed graph passes (2)–(4) of [the derivative test](collisions.md), with the whole table visible.

## 6. A dense price outside the guarantee

For large $n$, choose $`i_0\gt R+2`$ so neither its singleton nor its prefix occurs among the fixed masks. There are $`o(p)`$ masks. Take $`j_0\gt R+2`$ and in one pair put

```math
 C_{ij}=1+u_i v_j,\quad
 u_i=3^{i-p}/100,\quad v_1=1,\quad v_2=-1,\quad v_j=0\ (j\ge3)
 \qquad (i,j\gt0).
```

Keep the border zero. In one mode make all positive private scores 1, with a bonus of $`1/20`$ at $`i_0,j_0`$ respectively. The unique best cell is $`(i_0,j_0)`$. In every private pass all preceding positive indices have full intervals. The same holds along row $`i_0`$ of the table pass. No marker reaches the target in any pass. Every score is bounded by that of an actually reached index or the zero index, hence loses strictly.

For (9) the coefficient of $`v_j`$ in $`B_j`$ on positive columns is either a subset sum of the $`u_i`$ or of their differences starting at zero. The first equals $`u_{i_0}`$ only on its singleton. The second equals $`u_{i_0}`$ only on its prefix since the next difference alone exceeds the prefix sum and all differences are positive. Thus every list has a different coefficient. One of columns 1 and 2 has strictly smaller residual $`C_{i_0j}-B_j`$ than column $`j_0`$. Therefore (9) loses at the unique best cell and gives a strictly smaller value overall.

Set all other pairs to zero and suppress competing modes and endpoints by offsets. This gives $`\widehat F\lt F`$ on the original price space. Thus an argument using global convexity or all dense refinements would have genuinely additional information.
