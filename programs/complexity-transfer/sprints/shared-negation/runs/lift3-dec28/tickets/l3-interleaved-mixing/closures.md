# Enlarging both signs of the example

We can keep the same NOT bound and the $`O(P\ell^2)`$ mixed prefix for intact regions with $`T=\lceil\ell^{5/2}\rceil`$ even when the two tested signs are enlarged by **all raw supersets on the positive side and all raw subwords on the negative side**. This statement concerns both restrictions together. We also give the precise one-sided statement below. The actual circuit remains correct everywhere on $U,V$. All placements use the host and resources in [the interval comparison](grid.md).

## One sum on the ordinary sites

Keep the projected data regions and their rank intervals (7). Keep [the extra matching pieces](layers.md) separate. At the remaining individual sites replace the requirement of a particular rank at each site by a single interval $[a,b]$ for the **sum** of their ranks, with $`b-a=O(P/\ell)`$. Choose an interval containing the old prescribed total. The sum can be linear. This allows the ranks at linearly many unknown locations to change together.

At every such site each cut of its rank is a positive constant-size truth table. Sort all these bits and read the cuts of their sum $Q$. Include in the early score the unary cuts of
```math
                  \min(b-a+2,\max(0,Q-a+1)).
```
These are selected from the sorter including possible constants. The two overflow flags are determined from this summand. At an interior value one knows the exact $Q$. Recover all signs on the sorted list and reverse that sorter exactly as in [the original index](index.md#the-actual-not-word). Constant tables now give both signs of the individual canonical descriptions. The old per-site rank guesses are unnecessary. Empty hulls still force rejection. The extra sorter costs $`O(P\ell^2)`$ and its reversal for the solution can come after all NOTs.

## Comparable words across the two modes

On each matching piece take the fixed ranks in the first mode of [the layer construction](layers.md#recognition-without-extra-inputs), in particular rank one on a permission leaf. Require at least these ranks everywhere as a common lower guard. Allow either of the following upper conditions on the collection.

1. Every site has at most its prescribed rank.
2. In each bounded group of fixed sites, switch sites or one permission leaf, the offered lists are contained in some complete legal pattern for that group. Here for a permission leaf use the two-element list containing zero and the unit on the used incidence. Require the other groups to be precisely the fixed factorization into sites and complete switches of the prescribed wiring.

The failure bit of each upper condition is positive. For the second take the AND, over the constantly many legal patterns in a group, of the OR of entries outside the pattern. Then take the OR over groups. Use the AND of the two failure bits for overflow of this collection. The first mode is unchanged. On the common lower guard and the second upper condition, each non-leaf list has affine hull **equal** to its part of a legal pattern by inclusion and equality of ranks. This remains true even if the raw list omits tuples. Test containment of a legal pattern **in the affine hull** by positive constant tables, which recovers the unique setting at a switch. On a permission leaf exactly the three nonempty sublists of its two tuples are possible.

Thus a row can impose either sign on its equality, or be deleted. It is important to allow the singleton with used bit one. It occurs below a free leaf and has the same rank as the old pinned zero. Treating it as a deletion could give the wrong answer.

## Signed equalities

Replace each exposed position $i$ by two positions $(i,0),(i,1)$ representing its bit and its complement. For a matched row between $i,j$ with a singleton slack $s$, join $(i,c)$ to $(j,c+s)$ for both $c$, using addition modulo two. For a free slack add no edges. The absence test for this layer and sign $s$ is the OR of mismatch and presence of the **opposite** leaf value. This is positive on raw inputs and exact on the recognized mode. Apply the disconnection calculation and (15) on the doubled vertex set.

At the solution impose the equality of the represented bits for every connected pair, using both signs of the connection flag. This imposes each original forced relation, and conversely that relation holds transitively along every path. A path from a bit to its complement imposes a contradiction, as required. A deleted row can always fill its own slack. Thus this is exact for feasibility of the joint hulls, including both signs of arbitrary equations in the generic programs. It costs a constant factor times the preceding layer estimates. The all-zero witness outside the parity graph in [the local obstruction](installation.md#why-the-earlier-propagation-stays-undecided) is used only for the original zero-or-free leaves. The extended decision does not assume that the new signed words are all in the disagreement.

## Including every superset and subword

The resulting active class $`\mathcal A`$ has the form $`L_0=1,H_0=0`$ for two increasing bits. For the lower guard combine the lower endpoints of the projected regions, the total and the common piece ranks. For overflow take the OR of the projected and total overflows with the piece overflow above. The [three scores](index.md#repeated-weight-with-a-local-rank-increment) give the projected tests, including their opposites at the exact score. All other flags and their opposites are recovered as before. We need only that $`L_0,H_0`$ are increasing as functions. Their positive evaluations and complements may use the **exact** early flag.

One full decision with the enlarged score and the active test still has (9), cost $`O(P^6)`$ and at most $`\lceil\ell\rceil-17`$ NOTs. Its entire positive prefix beyond the local lists is still $`O(P\ell^2)`$ for the indicated $T$. The active words include the original family with the old rank choices and the layer construction. Use the enlarged score in all of the following tests on that same circuit.

Define
```math
      U'=\uparrow(U\cap\mathcal A),\qquad
      V'=\downarrow(V\cap\mathcal A).
```
These are subsets of the full closures. Every word of $U'$ has $`L_0=1`$ and every word of $V'$ has $`H_0=0`$. Therefore at the exact score the bit
```math
             H_0\ \lor\ (L_0\land\text{joint answer})
             \qquad (16)
```
is correct on both sets, even if the joint answer is arbitrary off activity. With a constant early flag for $j$ this is a positive circuit, say $`C_j`$, of size $`O(P^4)`$. Use
```math
            [S\ge j+1]\lor([S\ge j]\land C_j).
```
It accepts the positive upper tail of $U'$ and rejects the negative lower tail of $V'$ for any endpoints in that coarse block. This applies also to $`X\cap U',Y\cap V'`$ without assuming closure of the disagreement. Thus even on the enlarged tests the disjoint packing on the actual NOT word of this one full separator has size $`\Theta(P/\ell)`$ at the literal threshold. The hard product in (10) gives the lower bound. Equation (16) also gives a decision on the enlarged pair alone with $`\ell-L+O(1)`$ NOTs and $`O(P^4)`$ gates by searching just the early score.

For a **single** restricted sign against an unrestricted opposite sign the $`O(P/\ell)`$ upper bound from the earlier two witnesses still applies to $`\mathcal A`$. It need not apply by this proof after the upward or downward enlargement of just that sign. For instance (16) accepts on overflow regardless of a possible negative outside $V'$. For unrestricted $D$ the earlier reduction to two inactive signs at $`P^8-O(P^4)`$ still applies. The polynomial costs and all-order claims have the same degree and subsequence qualifications as (12).

## Control with the earlier propagation included

The [previous full bypass](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-opposite-cuts/branches.md#one-physical-search-and-a-full-fallback) and its [bundle version](https://github.com/amcnamara/research-complexity/blob/38a241f76b3908bf314ba7fba5c45795e14b4ed2/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-opposite-cuts/bundles.md) use one-sided output bits $A,B$ with $`A\le\text{answer}\le B`$ on the promise. Given their exact coarse indices these are positive circuits of size $`O(P^4)`$. Their agreement on the old tests and disagreement on the new installation are separate controls.

One may cover both collections with the **same** implementation. Add the old raw weight quotient to $S$. Recover its value by the same reversal. Then the tree and bundle bits are available at a proposed early flag. They need not enter any NOT computation. At that flag take the OR of their lower certificate and the new active lower certificate, and the AND of their upper certificate and the new active upper certificate. This gives the one-sided block witnesses of [the original argument](index.md#consequence-for-unrestricted-intervals) on the union of the two agreement classes. In particular a packing on that union is $`O(P/\ell)`$. The cost of the extra positive raw weight sorter preserves the mixed prefix bound. This step concerns the hard-interval count and does not require suppressing the fine digits on the old tests.

To include also the old sparse class with its arbitrary exterior, add its positive coarse index $s$ to the same sum. This version may spend $`O(P^4)`$ gates before the last NOT. Include the old sparse certificates in $A,B$. If the old chain variation guarantee is desired too, gate the true remainder thresholds $`T_i`$ of (9) by
```math
         [\text{inactive}]\land (A\lor(B\land T_i)).
```
At activity use the new answer. Otherwise return $`A\lor(B\land G)`$ with $G$ the reviewed continuation at the reconstructed index. On promised inactive inputs, disagreement gives the true remainder and agreement leaves the answer independent of the continuation. The fine digits are constant zero at activity and either all zeros or all ones on the older agreement. Within each early value this yields at most two labels on the union. The same block witnesses still work. All additions to the early range are $`O(P/\ell)`$, so choosing the fine multiplier last again suffices. This last variant retains the full $`O(P^6)`$ gate and $`\lceil\ell\rceil-17`$ NOT bounds. The near-linear prefix estimate is for the earlier variants.
