# One incident mixture per vertex suffices for a column bound

**KERNEL · [slack](../../../../../../OBLIGATIONS.md) · centered result.** Use the [actual simplex, known zero winner, normalized forms and centered addition](radial.md#domain-and-premises). The V4 premise is still limited to the supplied zero-function comparisons. Write $M$ for homogeneous mass and $P_i$ for singleton readings. For each vertex $l$ and actual mixture $w$ write the following **differences of readings** as
```math
                   \widetilde w_l=w-c_l(w)e .
```
This is notation for linear identities. No price at this vector is needed. At a winning vertex every direct loss at this difference is nonnegative by (1). In particular all pair entries are nonnegative. If $w$ is nonuniform then $`M(\widetilde w_l)\gt0`$. The subtraction is zero at any actual anchor with a tight nonzero form where $l$ wins.

Fix $`4\le J_0\le k`$, $`0\le u\le k`$, $`q=\min(2J_0,k)`$, $`q\le v\le k`$ and $m=u+v$. Keep every vertex $l$ winning at **some nonuniform actual mixture** $w$ with
```math
       \#\{i:J_0P_i(\widetilde w_l)\le M(\widetilde w_l)\}
                              \le u .                                \qquad (79)
```
The anchor can differ for every vertex and need not be tight. Also keep all vertices whose $c_l$ is a normalized pair or a normalized mode $01$ form on at most $q$ labels, regardless of (79).

**Claim.** On **all actual rows**, keep all the radial columns just specified. For the joint table keep all words at each of those vertices. Each price at a common positive scale is bounded above by
```math
                  k^{O(1)}\frac{\binom kq}{\binom vq}
                          (m+1)^{O(\sqrt m)} .                        \qquad (80)
```
Here the scale may be chosen separately for the radial and joint prices. In particular the cost is polynomial at fixed $J_0$, $v=q$ and $`u=O((\log k/\log\log k)^2)`$. There is no multiplicative charge for the number of different anchors. Every losing deficit on the retained columns is paid as specified. This is complementary to [the row restriction (76)](mixed.md).

The comparison with [DUAL's position result](../om-dual-losers/positions.md) at `6b7769541` needs care. On the uncentered body one can orient absolute frequency cutoffs on the normal cone. On $L$ one can move freely in the uniform direction inside that cone. We use (79) on the projected readings and let the list of positions change at every digit.

## 1. What survives at every live prefix

At a nonuniform graph contact with pair vector $y$ where $l$ wins, use the least-pair chart $j$ in the lift and a successful copy through termination. For a live prefix $i$ write
```math
         d_i=\sum_{t\le i}\frac{a_t}{Q_t} E v_t,\qquad
         Q_t=\prod_{s\le t}q_s,\qquad d_i=y-y_j e-E R_i/Q_i .        \qquad (81)
```
Use the [digit notation of (50)](cap.md#1-the-contact-test-and-the-digits). These vectors are only for verifying the coefficient identities at contact.

Every centered integral reading of one-norm at most $`H_0\ge2n^8`$ has at $d_i$ either its sign at $y$ or zero. Indeed the first nonzero pairing on the digits has absolute value at least one. After dividing by its positive multiplier, the remaining absolute contribution, even through termination, is at most $`H_0/(C-1)\lt1`$ by contraction and $`\|v_t\|_\infty\le q_t`$. In particular a reading zero at $y$ is zero on every prefix. The singleton order at $d_i$ is fixed by the lexicographic order of the singleton readings on the digits, with ties broken by label index. Differences multiplied by $r-1$ have the required coefficient bound. The order is therefore available at this prefix without any later data.

Take $`c_l=b_z^\top/B_z`$ with $`b_z=r(r-1)G_z`$ in coefficient notation and $`B_z=b_z^\top e\gt0`$. Put
```math
                          a'=d_i-c_l(d_i)e .
```
Three facts hold.

* All direct readings on $a'$ are nonnegative. Indeed $`B_z b_x-B_x b_z`$ is centered of norm at most $`2n^8`$ and nonnegative on the entire cone $N_l$ by [the centered comparison](../om-kernel-boundary/center.md#a-basis-on-this-chamber). Apply (81).
* $`M(a')\gt0`$. Otherwise nonnegative pairs give $a'=0$. But $d_i$ has zero entry at $j$ and is nonzero since $`\|R_i\|_\infty/Q_i\le a_1/C`$ and $`\|y-y_je\|_\infty=a_1\gt0`$.
* For a vertex satisfying (79), at most $u$ indices have $`J_0P_t(a')\lt M(a')`$. Indeed (79) counts **all** equalities at the anchor among the exceptional labels. For each of the other labels $t$ write $`f=r(r-1)(J_0P_t-M)`$. Then

```math
                  B_z f-f(e)b_z                                     \qquad (82)
```
is centered, integral and strictly positive at the anchor. Its norm is at most $`2n^8`$ since $`\|f\|_1\le r(r-1)(4k+12)\le n^4`$ and $`\|b_z\|_1\le n^4`$. Hence its weak sign on $N_l$ is nonnegative, by the [sign property](incidence.md#finite-rows-and-shared-subtractions). It remains weakly nonnegative on $d_i$ by (81). This proves the third fact including ties on the contact or prefix.

For mode $01$ write $V$ for the fixed label set of $z$. Its loss vanishes on $a'$ by definition. Therefore
```math
                   \sum_{t\in V}P_t(a')\le 2M(a').                     \qquad (83)
```
This follows by summing the nonnegative readings on single deletions in [equation (36)](thresholds.md#one-dictionary-and-one-scale). For a singleton the single deletion is the empty word of that mode and the same identity holds. All singleton readings are nonnegative by their pair sums.

Let $D_i$ be the first $u$ labels in **increasing** singleton order on the prefix. The order on $a'$ is the same since the shift is common. Thus every label outside $D_i$ satisfies $`J_0P_t(a')\ge M(a')`$. By (83),
```math
                          |V\setminus D_i|\le q .                     \qquad (84)
```
The labels with small singleton value can change and a tie between many labels can split at later prefixes. The conclusion always concerns the **same prescribed word** and the current $D_i$. For the additional short columns (84) is automatic.

## 2. One integer bound even when the positions change

On every binary prefix use the order in section 1 and a fixed covering list of $v$-sets $R$ as in [the pool count](restricted.md#a-list-of-small-sets-and-a-modified-charge). Use a trace root for each $`D_i\cup R`$, in order of label index and padded to $m$ slots. If any input is not from a clean sequence, the lexicographic rule on its binary data still specifies lists. This requires only polynomially many bounded bit comparisons and counts per list.

For each cardinality, prefix and integer cap use **the conjunction of all these roots as the one bit** $`I_i`$ in [equations (52)–(54)](cap.md#2-a-capped-trace-condition). In particular the earlier $\sigma_t$ in (51) are common to all lists. There is no requirement that a single list cover the word throughout a copy. The two required implications at the current prefix are as follows.

* If the bit accepts, every mode $01$ word obeying (84) has an admissible array (51) at which its reading is nonnegative. Indeed choose $R$ covering the at most $q$ labels outside the current $D_i$.
* If (51) admits a positive multiple of a true law, **every** root accepts. This is the depth argument on $m$ positions with the actual masks restricted to those positions. Take the trace size limit $`\lceil\sqrt m\rceil`$ and depth $`\lceil7m/\lceil\sqrt m\rceil\rceil`$. The [reviewed count](../om-check-depth/review.md) uses no restriction on individual trace sizes before the split.

As in [the position argument](../om-dual-losers/positions.md#1-changing-the-positions-of-the-trace-tests), each leaf uses one ambient array and polynomially many assignment indicators and their products to specify the projected readings. The number of trace variables and number of tree nodes are each at most $`(m+1)^{O(\sqrt m)}`$. The ambient overhead is polynomial per node. Conjunction of the root bits and the dyadic equations for the adjacent bounds keep these costs additive over the list. A new prefix uses the same earlier bounds from the same earlier input bits, even though its own lists can differ.

It follows that all required true vertices admit the lift of [equations (54)–(56)](cap.md#3-adjacent-bounds-with-polynomially-many-bits). The finite-gap and error choices carry over unchanged by the second implication above. At any nonuniform graph contact with a retained winner $l$, the prescribed $z$ is covered at each step by (84), or it is a pair and nonnegative by the direct pair constraints. For a mode $01$ label, the first implication proves (52) at every step where earlier digits agree. The [sign induction (57)](cap.md#soundness-at-every-graph-contact) gives $`c_l(y)\ge0`$. By (1) every other direct reading is then nonnegative at the contact. At uniform contacts pair nonnegativity already suffices.

Apply [the generator argument](../om-dual-losers/contact.md#1-an-exact-contact-condition) only for the retained vertices. A generator with zero deficit for one of them is a contact just checked. Take the same finite scale for all the positive deficits across all words and vertices. This proves (80) on the full actual row simplex, and the zero and prescribed word at each retained vertex give the radial bound by [the first direction of (2)](radial.md#equality-of-orders).

The [independent confirmation](../om-check-centered/review.md) at `2f7d84878` is of the original full upper bound (49) and (58). The change of lists in this note uses the two implications above and the projected readings (81)–(84), outside the scope of that review.

## 3. Many expensive unshifted columns and an adverse test

Let $J_0=4$, $v=q$ and $`u=\lfloor(\log k/\log\log k)^2\rfloor`$ for large $k$. For each $u$-set $V$, take the [one-hit and two-hit contact center](contacts.md#the-centers-and-the-claim). The singleton values inside and outside $V$ are
```math
            \frac{3}{2u},\qquad \frac{r-3/2}{k-u}.
```
Only the inside values are at most $1/4$. The reading on $V$ vanishes, so (79) holds at this center for every vertex winning there. The normalized form of each is exactly the normalized loss on $V$ by [the uniqueness calculation](contacts.md#which-forms-occur). Thus one polynomial shifted width in (80) covers, simultaneously, a vertex for **each** of these sets and every word on each such vertex.

By contrast their unshifted radial width is $`\exp(\Omega(u\log(r/u)))`$. Take all $u$-subsets of $r$ variable labels. On the other side take an arbitrary subset of those $r$ labels and fill it to an actual mask on the remaining labels. After transposing and undoing the normalization the entries are one at disjointness and zero on a single hit. Apply [Sinha v1, equation (1.1) and Theorem 1.3](https://arxiv.org/pdf/1711.10145v1#page=4) at gap one, since $r/u$ tends to infinity. The binomial lower index is a positive constant times $u$. This lower bound concerns just the zero-shift test. For a weaker superpolynomial floor without the sparse bound one may instead use every subset of $u$ fixed positions of size at least two, then adjoin the missing $u+1$ columns at unit cost each and apply [the disjoint-pair count](radial.md#zero-and-bounded-shifts).

**Why the raw singleton test fails.** Take the same type of center $w^V$ now with $`|V|=r`$, and a vertex winning there. For $`0\lt s\lt1/4`$ it still wins at $`w=(1-s)o+s w^V`$, where every raw singleton is above $1/4$. Yet $`c_l(w)=(1-s)h_{\rm unif}`$ for $`o=h_{\rm unif}e`$, so $`\widetilde w_l=s w^V`$. For these parameters $`|V|\gt u+q`$, so (84) is impossible. In fact **no** anchor for this vertex can satisfy (79) by (83) applied directly at that anchor. Thus the use of differences in (79) is essential to this particular coverage argument.

## 4. Further checks

[Columns.lean](Columns.lean) checks the centered scalar reading, persistence of nonuniformity under truncation, the cutoff count, the size bound from deletion and the segment subtraction. The five declarations passed Lean 4.19.0 at trust zero with warnings as errors, using only `propext`, `Classical.choice` and `Quot.sound` or subsets.

[columns.py](columns.py) checks a moving list on actual masks at $r=6$. The marked set has nine labels. Give a first layer of double hits on its first seven labels weight $`10^{80}`$ per mask. Add all one- and two-hit masks with weight one plus the hits on the first two labels. The unscaled layer totals are 2,646 and 7,938. Two prescribed digits satisfying the residual identities through termination have four lowest singleton positions $`(7,8,0,1)`$ and $`(7,8,2,3)`$ in zero-based notation. The word is covered at both steps. This is an exact algebraic fixture for (81)–(84), independent of the comparison implementation. The projected sign, simultaneous coverage, lift and rank arguments are by hand. Independent review and priority of this extension remain open.
