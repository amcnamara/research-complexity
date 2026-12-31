# All strictly decided comparisons together cost quadratic order

**Decision.** The simultaneous count in [winning.md](../../../../../parity-of-optimization/runs/parity-dec31/reports/winning.md) has a sharp obstruction even if **every** newly strict maximum is charged, with **all** physical predecessors on both branches. Over all ordered disjoint groups, the minimum size of this union among full covering graphs is $`\Theta(k^2)`$. This also holds counting maxima alone and dropping predecessors. There is no stability or supplier selection assumption for this result.

* For any supplied exact cover of size $s$, one graph of size at most $`4s+O(k^2)`$ still covers every generic simple wall. At every ordered truncation **all** copied comparisons are tied. The entire strict union and its ancestry are confined to the added $`O(k^2)`$ gates.
* For every cover, on the first prices alone at least $`N/2`$ different maxima become strict for $`k\ge3`$, where $`N=1+k+\binom k2`$. Even fixing a single group size $`2\le r\le k-2`$ forces at least $`\binom k2/2`$.
* A further constant-factor redesign allows one physical comparison to switch across $`2^m`$ matched wall patches from different orders when $`4m\le k`$. Changing these directions forces at least $`m(m+1)/2`$ distinct reversed predecessors. For $`m=\lfloor k/4\rfloor`$ this is sharp in order. The strictly decided union at the truncations remains quadratic. The reversal count uses subsequent generic contacts, separately from strictness at the truncations.

The hidden cost can remain on tied gates. I give the precise missing overlap bound for a size recurrence at the end. The full size $`L(k)`$ remains open.

## Two columns per strict comparison

Use [the sprint model](../../../../SPRINT.md). Let $`H_x=e-c_x`$ and $`X=\{w:H_x\cdot w\ge0\ \forall x\}`$. Work on the common normal fan of all wires. Full chambers meeting the interior of $X$ in their interiors lie in $X$, since otherwise some generic simple apex contact lies in a chamber interior by openness. This would miss the wall. Call these chambers high. They cover $X$ by closure. A fixed trace of one high chamber has all its oriented input differences spanning $`\mathbb R^N`$. Indeed their weak inequalities define the chamber, by induction using the attaining slopes at all wires. A common kernel direction would give lineality in $X$, which is pointed since empty, singleton and two-element words give spanning $`H_x`$.

Evaluate on any finite family of probes. Take the two columns per maximum given by its actual value minus each actual input value on those probes. A maximum never strict has two zero columns. Modulo the span of all columns, evaluating each wire agrees with evaluating its formal linear slope on the fixed high trace. This holds at raw inputs, adds at sums and follows at maxima since both input values are congruent to the maximum. Thus the evaluations of the trace's input differences belong to the column span. If $h$ maxima are ever strict and $b$ of them are strict in both orientations on the family, the rank of the probes is at most $`h+b\le2h`$. This counts each physical column once regardless of fan-out or trace changes.

The [group prices](orders.md#statement) $`w_A`$ with $`A\ne\varnothing`$ span for $`k\ge3`$. A linear functional vanishing there restricts to a Boolean quadratic with constant term the height coefficient. Its third difference on three positions is zero, so it also vanishes at the empty set. Evaluation on sets of size at most two now kills all coefficients. For fixed size $r$ as above, the pair columns alone are independent. If all sums of coefficients on the pairs inside an $r$-set vanish, exchange positions $i,h$. The differences between their coefficients at the other $`k-2`$ positions sum to zero on every $`(r-1)`$-set. By single exchanges these differences are all equal and hence zero. All pair coefficients are then equal and vanish. This proves the lower bounds.

## Removing all ordered prices in one graph

Take $`w_A`$ with height one, singles one on $A$, pairs $-2$ inside $A$, and other entries zero. At a truncation $`w=\sum_{j=1}^l t^{j-1} w_{A_j}`$ for nonempty disjoint groups and $`0\lt t\lt1/4`$, we want to remove exactly that sum. The difficulty is extending the removal continuously to **all** signed prices while keeping $X$ invariant.

Use the common defect from [suppliers.md](suppliers.md#one-comparison-per-rank-for-all-orders). For clarity, write $`u_i=(y_i)_+`$, let $`z_1\ge\cdots\ge z_k`$ be these singles in descending order and set

```math
 F_m(i,h)=(u_i+u_h-m|u_i-u_h|)_+,\qquad
 E=\sum_{i\lt h}\big(|y_{ih}+F_3(i,h)|+F_3(i,h)-F_4(i,h)\big).
```

An active value $z$ is a clipped single with $`\beta(z)=(z-16kE)_+\gt0`$. Its band is $`A(z)=\{i:4|u_i-z|\lt z\}`$. As proved in [the band estimates](suppliers.md#protecting-a-whole-positive-component), members satisfy $`|y_i-z|\le E`$, the band boundary is impossible, internal prices are at most $`-2z+9E`$, and cross prices have absolute value at most $2E$. For members $i,h$ we also have $`F_3(i,h)\ge2z-8E`$, and for a crossing pair $`F_3(i,h)\le E`$.

Two bands meeting at an index are equal. Their centers differ by at most $2E$ and every member is within $3E$ of either center. The distinct bands are therefore disjoint. Write $`z_A`$ for the largest single of a band. It is active and gives the same band. Define the map

```math
 \Phi(w)=w-\sum_A \beta(z_A)w_A.                                                \qquad (1)
```

At each ordered truncation, $`E=0`$ and the bands are exactly the groups, so $`\Phi(w)=0`$. This holds for every ordering in the same graph.

### Why the entire subtraction is safe

For every word $x$ and $`w\in X`$,

```math
 H_x\cdot w\ \ge\ \sum_A (1-|x\cap A|)^2\beta(z_A).                              \qquad (2)
```

To verify it compare with a word meeting every band once, changing the bands successively. External coordinates may have any current membership. With zero hits in $A$, adding a position priced at $`z_A`$ increases the base reading by at least $`z_A-2kE`$. With $`r\ge2`$ hits, keep one and drop the others. All $`\binom r2`$ internal terms disappear. The increase is at least

```math
 (r-1)\left(-(z_A+E)+\frac r2(2z_A-9E)-2kE\right)
 \ \ge\ (r-1)^2(z_A-16kE).
```

The last inequality uses $`1+9r/2+2k\le16k(r-1)`$. The estimate is unchanged by earlier bands since it bounds every external interaction by absolute value. A single hit needs no change. The final word's reading is at most the height by $`w\in X`$. Telescoping proves (2), so $`\Phi(X)\subseteq X`$. The argument only compares linear forms.

### Physical implementation

The following formulas work even where membership changes. For each single and pair take

```math
 \begin{aligned}
 s_i&=\max_j\min\left(\beta(u_j),(2u_j-8|u_i-u_j|)_+\right),\\[0pt]
 s_{ih}&=\min\left(s_i,s_h,(F_3(i,h)-E)_+\right).
 \end{aligned}
```

The inner single term equals $`\beta(u_j)`$ for membership in the active band at $`u_j`$, and zero outside. Consequently $`s_i=\beta(z_A)`$ on the band and zero off all bands. The pair term gives this same value inside one band, zero otherwise. The new singles and pairs are $`y_i-s_i`$ and $`y_{ih}+2s_{ih}`$.

For height use $`a-\sum_i e_i'`$, where

```math
 e_1'=\beta(z_1),\qquad
 e_i'=\min\big(\beta(z_i),(4(z_{i-1}-z_i)-z_i)_+\big)\qquad (i\gt1).
```

At an active rank with previous slot in the same band the difference is at most $E$. Otherwise $`2z_i-2(z_{i-1}-z_i)\le E`$ by the cross bound on $`F_3`$, so the minimum equals $`\beta(z_i)`$. Exactly the first rank of each active band pays. This proves (1) as a continuous homogeneous piecewise linear map.

Use the signed-slot arithmetic of [orders.md](orders.md#physical-contacts-and-predecessors). The pair fields, masks and defect use $`O(k^2)`$ physical gates with common subexpressions shared. Sorting by insertion suffices. Compute $`16kE`$ once by binary additions. For the signed rank comparisons (2) in [suppliers.md](suppliers.md#putting-the-pairwise-maxima-on-the-losing-branch), one may also use its faster winning-slot implementation. Every new maximum so far depends only on $y$. Compose the supplied graph with the slots of $`\Phi`$. This costs at most four gates per old gate with exactly one new physical maximum per old maximum and no old copy needed separately.

### Full coverage, including arbitrarily small margins

The pullback here uses [the published component argument](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/components.md#two-facts-about-full-chambers). Take a full new chamber with an interior point $w$ in the interior of $X$. Select an old high chamber containing $`\Phi(w)`$. The entire new chamber maps into that old chamber. Indeed each copied comparison has the old signed gap at the image, linear on the new chamber with a fixed weak sign. A zero at the interior point vanishes identically, so all choices of the old high trace remain attaining by induction. This also works if the image is entirely on ties.

Each $`H_x`$ is nonnegative throughout the old high chamber. For an active rank the band and whether the rank is first in it are locally constant while $`z_i-16kE\gt0`$. The clipped singles cannot cross the forbidden band boundary. The number strictly above the band thus stays fixed, including at ties inside. Hence throughout the new chamber's interior, (1) adds back to $`H_x\cdot\Phi(w)`$ nonnegative multiples of the physical rank gaps, with coefficient $`(1-|x\cap A|)^2`$ at each active first rank. The identity extends to the closure by continuity. The new chamber lies in $X$. Every simple wall must consequently be outside every full chamber interior, or such a chamber would meet both sides. Thus some maximum has a nonpoint face. This proves full coverage with no margin threshold and without requiring that contact directions survive arbitrary projections.

If the supplied graph already has stable identities, the same reasoning pulls them back. At a link with positive copied gap, the two old chambers share the image point with positive old gap, so stability propagates as in [the supplier proof](suppliers.md#a-lower-bound-on-winning-work). The first-rank weights above are themselves stable. At a truncation the whole reading of every word is now paid by the rank labels. In particular each step has one full supplier for its tested payloads, with **no other positively weighted strict supplier for those payloads** under these identities. The old gaps all vanish. No favorable assignment is needed for the bound on *all* strict gates.

## Actual changes of direction

The preceding charge stops before further refinements. Here is a separate test on actual generic simple contacts after the groups have been ordered.

### The price of reversing a predecessor

Suppose that on a family of contacts the same physical maximum has two point input faces and exposes a nonpoint face. Write $`d_\sigma`$ for its first minus second input slope in the original coordinates at contact $`\sigma`$. Assume for the moment every ancestor maximum also has a point face at every contact, as for a common earliest nonpoint comparison. Fix one reference contact. At other contacts follow both starting inputs and then sums and attaining choices backwards, resolving ties toward the reference choice. Take the union $J$ of encountered maxima **strictly reversed** from the reference. Then

```math
 \dim\mathop{\mathrm{span}}\nolimits\{d_\sigma\}\le 1+|J|.                                  \qquad (3)
```

For each reached wire, its slope change lies in the span of the fixed reference input differences at $J$. Sums add. If the chosen child changed, add or subtract the reference difference and continue through just the new child. A reference tie has equal slopes, so contributes zero. This proves the assertion by induction and costs no extra terms for reconvergence. Subtract the two starting changes to get (3).

For several distinct earliest labels take a common ambient generic reference price instead. Its predecessor faces are points. Use the corresponding reference input difference for each starting label. Then the right side is the number of distinct starting labels plus the cardinality of the joint reversed set. The set is charged **once**, never separately per start. Multiple nonpoint witnesses at a contact cause no difficulty since the earliest one has point predecessors. This estimate alone has an ambient dimension ceiling.

### Exponentially many orders in one graph

Use $m$ blocks of four positions. In each block the two groups are the first pair and the last pair. Order blocks consecutively and allow either order of the two groups within each block. For simplicity one can take $`k=4m`$ and any unused positions carry zero in the group prices. Fix $`0\lt t\lt1/64`$. We will identify these $`2^m`$ histories near their terminal prices while retaining the quadratic strict bound even for all other disjoint histories at sufficiently small $t$.

Apply two arrays of block transpositions **before** two copies of the graph from (1). In each block the transposition exchanges the two pairs, preserving their internal order. Move the affected singles and pairs by the clipped rule of [orders.md](orders.md#two-arrays-of-prices). For a permutation exchanging several disjoint pairs of entries, apply the same width to each such exchange, using the pre-exchange values. Height stays fixed. The controls use the original prices. Write $B$ for the largest absolute entry touching this block, $z$ for the maximum of zero and its four singles, and $`y_3`$ for the third single within the block. With no cap in the first block, and cap $D$ thereafter, put

```math
 d=4y_3-2z,\qquad c=\min(D,32|d|),\qquad
 u=(\min(D,32(d)_+)-4B)_+,\qquad D'=\min(c,2(c-8B)_+).
```

Use widths $u$ and $`(u-2B)_+`$, then cap $`D'`$ for the next block. On arbitrary prices, as long as the outgoing cap is positive both arrays make the same exact move or both stay fixed. Earlier block permutations preserve the bound $B$ on entries incident to this block. At the first zero outgoing cap either the first width is at least $2B$ or the second is zero. All subsequent moves stop. Thus at least one map is a permutation at each price. Near any generic simple wall the maps are linear since their auxiliary wires are independent of height. A finite union of proper linear subspaces cannot contain a ball, so one map agrees with a permutation locally. This proves coverage exactly as in [the two-copy proof](orders.md#physical-contacts-and-predecessors).

At **every** ordered truncation, including other partitions, a nonzero block has $`z\le B\le2z`$ and $`z\le |d|\le2z`$. A zero block has $`B=0`$ and stops all subsequent moves. Until a stop the cap is the minimum of earlier $`32|d|`$ values. Indeed if all earlier nonzero scales are at least $z$, then $`c\ge32z\ge16B`$ and $`D'=c`$. Otherwise the earlier smaller scale is at most $tz$, giving $`c\le64tz\le2B`$, zero widths and zero outgoing cap. Thus both maps are genuine permutations at every truncation. The inner maps (1) still send the input to zero. Each block acts on $`O(k)`$ fields at constant cost per field. The total graph costs at most $`32s+O(k^2)`$, and the union of all strictly decided gates and their ancestors at the truncations still costs $`O(k^2)`$.

For the designated block orders all scales at the terminal price are positive and decreasing by block. A block with the last pair first has $`d\gt0`$ and is exchanged, the other orientation has $`d\lt0`$. There is strict slack for these choices and widths, so both maps induce those same permutations throughout neighborhoods. All images coincide at the reference ordered price.

Take the reference word with positions one and four in each block and no others. Its apex wall approaches that price. For example add arbitrarily small single prices positive on the specified positions and negative on the others, adjusting height to retain equality. Take generic variations on that simple wall, avoiding the finite additional exclusions for all pulled-back prices. There are other words hitting every group once at the unperturbed price, so the positive normalized margins can be arbitrarily small. Both copies see the same reference wall. All auxiliary wires depending only on $y$ have point faces. In one copy take the earliest nonpoint maximum. It is the same physical label for every order, with point ancestors and the same strict or tied decisions at every copied predecessor. Its two slopes differ by a nonzero multiple of the pulled-back $`H_x`$.

In each block the pulled-back positions are one and four or three and two. Projection to height, the first singles and their pair coordinates therefore contains all the signed Boolean quadratic vectors on $m$ bits up to nonzero scaling. Their rank is $`1+m(m+1)/2`$ by the empty, singleton and pair words. By (3) at least $`m(m+1)/2`$ distinct predecessor comparisons reverse. All those reversals occur in the block relabeling, costing $`O(k^2)`$ gates total.

One may append a literal last comparison. If the selected inputs are $U,V$, add the same wire $R$ to each, taking $R$ to be the sum of all preceding maximum outputs including the selected one. Compare $`U+R,V+R`$. Its gap is identical, it switches strictly across the matched patches, and both inputs inherit simultaneous witnesses. Its added sums cost linear size in the graph. At every ordered truncation the last comparison ties since the selected comparison is in the original copy after (1). No new strict gate is introduced there. The rank proof uses the earlier point-input switch, without assuming point faces on these translated last inputs.

## What would make a recurrence work

Let $`r=\lceil\sqrt k\rceil`$ and compare two orders of two disjoint groups of size $r$. In each order keep one marker per group and penalize every other position in those groups by an infinitesimal negative single. The remaining apex contacts are those of the free $`n=k-2r`$ positions, with the two markers fixed. Expose each wire successively at the group price and penalty and project to height and the free singles and pairs. A strict maximum is bypassed and ties are retained. This uses original physical labels. The [published restriction argument](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-centers/levels.md#all-approaches-and-a-missing-cost-bound) applies. Indeed a simple wall on the free positions lifts by a further sufficiently small perturbation. A nonzero segment parallel to the full contact direction persists there by density and finiteness even at extra ties. Its projection retains the nonzero height component. A projected nonpoint maximum, or a predecessor if it was bypassed, therefore witnesses the free wall.

Suppose in a **minimum** graph one can find such a pair of restrictions and valid surviving label sets $`T_1,T_2`$ with

```math
 |T_1\cap T_2|\le(1-\eta)L(n)
```

for a fixed $`\eta\gt0`$ at all sufficiently large lengths. Here each set alone must support the corresponding residual cover with the original labels and no unpaid operations. Each then costs at least $`L(n)`$. The physical union forces $`L(k)\ge(1+\eta)L(n)`$. Iterating even just until the length halves takes $`\Omega(\sqrt k)`$ steps and would yield $`2^{\Omega(\sqrt k)}`$.

The missing implication is the overlap bound on these **surviving** labels. All first-strict labels across all orders together can cost quadratic order, even with unrestricted predecessor walks and full wall coverage. The same last switch and its predecessors can serve exponentially many changed directions. No argument here bounds the common tied work by a fraction of a smaller minimum, or preserves minimality in a redesign. This decides the ordered strict charge and leaves the stronger size recurrence unresolved.

## Controls and verification

For the resulting full graphs the [exact subtraction equivalence](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-accuracy/review.md) gives $`P+C=Q+K`$ with $P$ the sum over all physical maxima, $`Q=P\cap(P+C-e)`$. The map (1) does not give a cost for $Q$. The prescribed-precision example from that review fails the full wall premise, including near arbitrarily small margins. The [shared last maximum control](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-check-wall/review.md) concerns a stronger parity model. Our terminal example claims contact on the specified patches. There is no assertion of parity.

The [exponential break padding](../../../../TRANSFER.md#failure-test-for-b) may be included inside the supplied graph before (1). On a line with one single equal to one, other singles zero and an incident pair price two, $`E\ge2`$ and the map is the identity on a neighborhood. The $j$-fold tent using that single and the height retains its $`2^j-1`$ interior breaks in the signed difference, forcing physical breaks, at $`O(j)`$ added cost before the copy. Those two-coordinate directions cannot cover a generic contact of weight at least two. On ordered truncations the entire padded copy still receives zero.

Historical sources are pinned at `bc3db9a5c0f9aa62d2ab3abf79a95e6ad1a51699`. In particular [components.md](../../../../../parity-of-optimization/runs/parity-dec31/tickets/po-sum-links/components.md#independent-coordinates) already subtracts a clipped single code and sends each individual subset price to zero. Here the common defect and disjoint-band identity subtract arbitrarily many unequal scales simultaneously with one quadratic cost. Compare the [published pivot spans](../../../../../parity-of-optimization/runs/parity-dec31/reports/pivot-cuts.md#why-the-pivots-work-for-every-resolution) for changes of input slopes. The specific use here counts strict reversals on actually reached paths. The earlier [relabeling](orders.md) at `f526dd452467198904766b0573a3116c5f4509b1` treats arbitrary profiles. [Stable suppliers](suppliers.md) and the error calculation are at `4dde6b77b28c16797fb9f828d530557d78904404`. The literature checks and gaps there apply. No priority or independent review is claimed.

[Collapse.lean](Collapse.lean) verifies the clipping inequalities, squared removal estimate and cap extremes. [ComparisonRank.lean](ComparisonRank.lean) verifies the local span inductions, finite rank bounds and three-position identity. These 15 reports use at most `propext`, `Classical.choice` and `Quot.sound`. The fan arguments, graph inductions beyond those local steps, actual permutation and band geometry, and asymptotic costs are written proofs. [Exact replay](collapse.py) uses [transport.py](transport.py) and [suppliers.py](suppliers.py). It checks 3,601 truncations and 1,081 signed perturbations on five positions, both probe ranks through nine positions, 400 additional block and subtraction cases and the projected change rank on all orders up to six blocks. These tests concern coordinate maps and linear identities, with no supplied full graph.

```sh
d=programs/geometric-complexity/sprints/exact-apex-coverage/runs/apex-dec31/tickets/ac-charge
python3 -B "$d/collapse.py"
node graph/github_math.cjs "$d/collapse.md"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for f in Collapse ComparisonRank
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean" || exit 1
  done
)
```
