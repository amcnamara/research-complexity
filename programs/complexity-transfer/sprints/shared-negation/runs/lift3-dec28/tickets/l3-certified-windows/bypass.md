# The compensated interleaving does not certify short hard intervals

Use [one actual decision and its full positive cuts](cuts.md) on [the fixed comparison](plateaus.md#fixed-decision-and-quantifiers). There is an evasion on each of two families of residual tests. The larger sign set in each result is a **full physical closure**, including words far from any installation. The smaller one includes the corresponding closure of the entire indicated family, even where it leaves the residual.

Write $`E_c`$ for the crossing edges of the reviewed grouping. For each group $g$ with nonempty hull $`S_g`$ on its crossing incidences, form formal columns

```math
           (e_g,z),\qquad z\in S_g ,
```

in the binary space on groups and $`E_c`$, extending $z$ by zero. Every crossing edge has the **same** coordinate at its two groups. Put $`T=(\sum_g e_g,0)`$. The sum of an odd number of points in an affine space is in that space, and conversely one point suffices. Thus $T$ in the span of the columns is exactly the reviewed feasibility test $F$. A consistent crossing assignment witnesses membership. A common table cover contradicts it by cancellation of the internal and crossing edge contributions with odd total charge. In particular $F$ accepts $U$ and rejects $V$. Reject an empty list separately throughout.

## Two positive circuits on raw ports

**Positive witnesses.** Fix any reference bit $`b_e`$ on every crossing edge. Write $`b_g`$ for its restriction at $g$, extended by zeros. For each $g$ and each allowed neighborhood $A$ of groups containing it, ask whether

```math
               (e_g,b_g)\in
       \mathop{\mathrm{span}}\nolimits\{(e_i,z):i\in A,\ z\in S_i\}.
                                                                    \qquad (5)
```

Require some such answer for every $g$. Success implies $F$ since adding the targets gives $T$. The same columns can be used in many witnesses and cancel. Membership needs only $`O(|A|)`$ rows and columns since groups have bounded size. It is increasing in the supplied spaces and has ordinary polynomial cost by binary elimination. On any nonempty input the condition means using an affine point at the designated group and directions at the others. A direction may be zero. This extends [the reviewed response test](../l3-review-projections/review.md#what-the-raw-ports-certify) with a reference chosen to carry a long path.

**Negative witnesses.** A functional $(a,s)$ on the same space proves $F=0$ when

```math
            \sum_g a_g=1,\qquad
            a_g+s\cdot z=0 \quad(z\in S_g,\ \text{every }g).        \qquad (6)
```

Specify a list of patterns, each with a set $A$ of groups, some free slope bits only on edges with both endpoints in $A$, free $`a_g`$ only inside $A$, and fixed values everywhere else. Return one if **no** pattern can realize (6). This accepts every $U$. For one pattern, impossibility outside $A$ is just an OR of violations on positively available points. Otherwise impossibility of the remaining equations, including the residual parity of $a$, uses only the groups in $A$. It is increasing under enlarging their hulls and has ordinary polynomial cost in $`|A|+1`$. OR the two reasons for impossibility and AND over patterns. Every listed witness can reject all subsets of its certified word. This calculation needs neither complemented membership bits as free inputs nor an exterior supplied with each word.

For scopes $`|A|\le t=O(\ell J^\gamma)`$ as in [the price](cuts.md#clipping-local-affine-tests-with-varying-exterior-rank), use its positive DAG for each interval. The fixed exterior part of (6) costs $O(P)$ per pattern. A union of positive witness families takes OR after the ANDs of (5). A union of negative witness families takes AND over their impossibility tests. These operations preserve the respective guarantees. A single family using $O(P)$ neighborhoods or patterns needs at most $`O(P^4)`$ gates **jointly for all bins**, by (4), even paying separately for exterior tests. Up to $`P^2`$ such families cost $`O(P^6)`$, eventually within $`P^8`$. The positive wires implementing (5) and (6) here are clipped answers. No unbounded-width positive implementation of these span tests is claimed.

## The exact changing tops and controls

Use the [three controls and branched stem](../l3-weak-guards/law.md#install-three-large-pieces-alongside-the-sweep) at `316488dc01033a6cb3dc5b011f2754de21bc34ff`, as used for [the simultaneous compensating ranks](../l3-active-fraction/ranks.md#independent-padding-directions) at `94143a0ad0f82e54083bf673324c23503ee436b6`. The core sends one down a linear stem. At the junction the two outgoing bits sum to the incoming bit. One demand goes to $`C_R`$. The other goes to $`C_L,Q`$ and every small trial $`D_i`$. Each task is connected to the core by one demand edge. The active relations are homogeneous at zero demand, except for the forcing source. The trial vertices have no other used interaction with the exterior. Therefore the actual decision on the installation is

```math
             C_R\ \lor\ (C_L\land Q\land\bigwedge_i D_i).
```

A task succeeds at demand one when there is a binary coefficient solution on its enabled tuples, matching all cell equations. Take the actual fixed pins, arbitrary padding containing the zero stars, and any permissions, even noncanonical successes or failures. Other edges incident to trial vertices are fixed zero there. These are residual words on the corresponding full sides by the cited construction. Their equality trees, parities and single optional ports need no new host labels. For the original interleaving there are $`\Theta(P/\ell)`$ separate trials of size $`O(\ell)`$, including the pruned pieces. The proof also allows trial sizes $`O(\ell J^\gamma)`$.

### All negative words

Fix any one successful left control and carrier with witnesses for demand one. Keep the whole active exterior assignment with the stem, junction, one on the left tree, zero on the right, these control witnesses, and zero on unused edges. Take this as $b$ on crossings including the fixed demand edges, with zero on all crossings **internal to trials**. The prescribed values need not themselves extend inside the trials. Let $`U_0`$ be the upward closure of the installation positives obtained with every $`D_i`$ successful, these two witnesses still available and the right permissions arbitrary.

For trial $i$ let $`g_i`$ be the group of the **trial endpoint** of its demand edge. For (5) at $g$ include $g$ and all groups meeting trials with $`g_i=g`$. At most the group size many trials are assigned to $g$, so this neighborhood costs $O(t)$ even for the reviewed grouping when it cuts wires or contains unrelated owners.

Here is a direct verification of (5) at an installed positive. At $g$ take the fixed exterior, and the successful assignments of all trials assigned there. Turn every other trial at $g$ to zero. No demand of any such other trial has its trial endpoint in $g$. If its core endpoint is in $g$, the demand is a crossing, so the core value is retained on this side. The resulting point belongs to $`S_g`$. It gives exactly $`b_g`$ plus the crossing contributions from the selected trial interiors.

At each other touched group $i$ use just the direction that turns on the selected trial interiors. It is the difference of two locally allowed points. To see this, restrict an installed solution to that group, then turn off the selected trials there, keeping all other values. There is no selected trial demand endpoint there. Used interior equalities and zero unused incidences make this a valid second local point, even when the group meets the core, an unrelated active trial or the forcing source. A crossing edge to a different group may have its value changed on the trial side freely in a local list. The two points have even total and give exactly the requested direction. All selected internal crossing contributions now occur twice, giving (5). This argument is insensitive to how many groups a trial meets or to how often they overlap.

Increasing the raw input preserves all these span memberships. Conversely their success on **any** input implies $F=1$. Thus the tests separate $`(U_0,V)`$ on every indicated bin and its tails. In particular no selection of new negative probes, different products, repeated wires or new tops with all tested positives in $`U_0`$ can force even one shorter hard window. Passing through the same hull rank at some extra exterior ports was never assumed.

### All positive words

Fix any failed right control with one contradiction to its unit demand, allowing all smaller settings too. Allow **arbitrary** left control, carrier, padding and other data permissions. Let $`V_0`$ be the downward closure of the installations in which at least one small trial fails. For each candidate failing trial take one pattern in (6).

Here is why its exterior is fixed. For any failed unit task its homogeneous local equations imply that the demand edge is zero even without imposing a value on that edge. Thus the row of this coordinate is a sum of the equations by binary linear duality. Use this identity at the failing trial and the fixed failed right control. Add the source pin, copying equations along the stem and the two paths to these tasks, and the junction parity. Their sum is a contradiction. Unused incidences have no coefficients. Summing the selected equations **within each group** yields a bit $`a_g`$ from the right sides and an equal slope at both ends of each crossing edge. Internal terms cancel. The bit $`a_g`$ is one just at the source group. The equations hold on every locally extendible string and hence its hull.

Only slopes of internal trial crossings can depend on the failed permissions of that trial. The coefficient on its entering demand is fixed to one. Take $A$ to contain all groups meeting that trial, and allow free slopes on its internal crossings. This costs $O(t)$ groups, with the pattern including the indicated fixed exterior. All certified subsets retain the contradiction on any nonempty hulls. This proves the tests for $`(U,V_0)`$ on both tails. Even exponentially many right masks work if the same exterior contradiction is available, or one of a paid collection. No knowledge of a successful left witness is needed here.

### A single bounded scope can change with the word

Each trial can be replaced by **any** homogeneous piece within its reserved vertex set using its same demand terminal and no other used interface. Different internal wires and relations, missing sites, padding choices and logical repetitions may be used at every trial, provided the stated solution or contradiction exists as required. Fix the scopes at the entire reserved sets. The two proofs did not inspect a permission layout. The first uses assignments and the second uses possible slopes only within the corresponding scopes. For instance, choose internal expanding sets once and vary independently the tuple permissions and the links retained inside each trial, keeping the demand socket in a connected retained component. A retained component that still has a sufficiently large middle boundary still gives a hard trial by [the original three inputs](../l3-product/product.md#the-map-and-constants). This last condition concerns individual hardness only.

With fixed successful controls one may thus cover all orders of the small trials, all eligible row draws and all compensating prefix settings **simultaneously**. The choice made in the earlier interleaving to silence one-sided filters is allowed before constructing the bin tests. In the second proof one can even allow the successful controls to change completely while keeping the right contradiction. These are two separate bounds. Taking all left and right control changes independently, with no common exterior witnesses on either side, need not admit either certificate.

## Price, packing and one decision on the covered words

The prefix shifts of the interleaved comparison are still genuine. In [the common-vector construction](../l3-active-fraction/ranks.md#independent-padding-directions), the diagonal varies the reviewed rank by a fixed positive integer at every step, for $`\Theta(P)`$ steps. Thus $`\Theta(P)`$ **attained** labels remain even just on these positives. For a lag of seven the indicated pairs gain at least one full label. The same applies to the negative-to-next-positive link. With the hard-law step and small additional variation this permits linearly many strict comparisons. The failed inference is from those comparisons to (1). A clipped cut can distinguish the signs at all these positions **within its own band**, irrespective of the side variation budget imposed on an ordered decoder. The new cuts read the raw inputs through positive local and exterior computations. They need not obey that budget.

For either family, every certified interval from a hard restricted comparison has $`h-l\ge w`$. Disjointness gives at most $`(2^k-1)/w=O(PG/\ell)`$ intervals, even allowing all hard tasks on the indicated two sets of words. For the original $J=1$ case this is tight up to constants. Choose one product of $`m=\Theta(P/\ell)`$ original trials, each individually hard above $`P^8`$ by choosing its constant large enough. Fix both successful witnesses and the failed right control. The minimum rule of [the packing proof](../l3-packed-drops/packing.md#minimum-rule) gives one interval per trial, disjoint because the previous saved positive is the next top and every failure is below it. Thus with $j=0$, $k$ the actual reviewed count and $`W=\alpha=1`$, the single sequence gives $m+1$. The deterministic choice requires zero conditioning. There is no sampled claim about realizing a particular prescribed sequence. The lower and upper packing bounds both hold on the residual intersection. No unbounded gain over $`P/\ell`$ is possible there by pooling these certified comparisons.

Choose consecutive bins of $w$ labels. Obtain the bin index $`\lfloor R/(7w)\rfloor`$ by a padded flag tree, using the positive rank thresholds. Gate one paid tail test per live bin and OR. This is a **new** decision for each indicated pair of sign sets with

```math
        k'\le\ell-L+\log_2 G+O(1),\qquad s'=O(P^6)=o(P^8)
```

including $`O(P^2)`$ rank thresholds, one NOT per tree depth, all binary gates, final masks and all counted families above. This achieves the upper endpoint there at bounded $J$, the midpoint at $`G=O(\sqrt\ell)`$ and a growing saving whenever $`G=o(\ell)`$. These are all sufficiently large order statements. They concern two restrictions, with a full negative or a full positive side respectively. The evading source itself solves both **full** closures at the reviewed price before the new decision is made.

The [earlier restricted construction](../l3-active-fraction/ranks.md#scaling-matches-and-scope) used a separate raw weight and control exports. The [previous small numerical union](../l3-packed-drops/synchronize.md#full-physical-circuit-and-label-set) uses a routed selector and leading zeros, giving only $`O(PG/\ell)`$ integers on its branch. Neither changes the original labels of the circuit studied here. In this test the small **packing** coexists with linearly many labels. The disjoint intervals of one certified descent need not themselves cover the gaps. One can nevertheless obtain a linear numerical union even for the certified minimum rule. At diagonal maximum retain a failed trial with the other trials at top. Add this negative to a hard comparison on one trial at minimum diagonal, and add a positive top above both using all trials and padding at top with the same fixed controls. The minimum positive label is at most the old positive top label at minimum diagonal. The negative maximum exceeds that label by $`\Omega(P)`$, since changing the one trial costs only $`O(\ell)`$ rank. This is a single hard comparison on the same two sets. No upper bound on the numerical union would follow from the bin count.
