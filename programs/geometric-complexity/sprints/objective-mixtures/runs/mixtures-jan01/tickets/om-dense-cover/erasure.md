# A strongly preferred matching can erase every pattern

DENSE · [faces](../../../../../../OBLIGATIONS.md) · author theorem for the [direct triple contacts](order.md#1-prices-and-contacts). This is an adverse test for grouping, even with perfect information about the chosen pairs and unlimited later refinement of the retained readings.

Let $`N=8l`$, $`l\ge2`$, and fix **any** perfect matching $P$. A row is an actual triple law with edge probabilities $W$. Use these observations:

1. Every singleton probability, and each entry $`W_{i,P(i)}`$.
2. All entries of $`(I-P)W`$, with $P$ also the permutation interchanging mates.

In particular one may observe $`(I-P)W(I-P)`$ and all further readings of it. Denote the combined linear map by $L_P$. For singletons use half the incident sum. These are solely observations of the fixed-core prices. They do not restrict the originally allowed choice of body.

## 1. Test and scope

There is a labeling with $`m=N/4`$ free bits, **exactly two copies of each sign**, no constants and no unused labels, and a relatively open set of positive laws on its entire tight list such that:

* Every matched frequency beats every unmatched frequency by more than $`1/(2N)`$. Each matched frequency is greater than $`(1-1/(32N))`$ times the largest frequency. Each pair is therefore selected in both directions by [the grouping test](groups.md#1-which-components-to-form), with its stated separation. All edge frequencies can be strictly ordered.
* From **any** such law, every one of the $`4\binom m3`$ patterns can be introduced alone at any sufficiently small common positive mass while preserving **all** the observations exactly. One may even keep every reading modulo an explicit space of dimension only $`1+\binom m2`$. This is the least possible dimension loss for preserving the anchor readings for every pattern for this labeling.
* Consequently, if on this region the support of a given edge body is an affine function plus a function of these observations, the body admits at least $`4\binom m3`$ common contacts. The same conclusion holds with the richer quotient just mentioned. The function can come from **any** further projected body, any number of later stages, any ties and arbitrary real fibers. A finite piecewise affine function of the raw prices may also be added as long as its own comparisons do not separate the introduced rows, as detailed in section 5.

The observation hypothesis is local. In particular this test attacks a first step that merges disjoint pairs of maximal frequency and then works only on their signed responses. It leaves unrestricted redesign open.

## 2. The tight law and the wrong matching

Divide the matched pairs into blocks of four. In one block use two new free bits $X,Y$. Assign the four matched pairs the four sign combinations

```math
               (X,Y),\quad(X,-Y),\quad(-X,Y),\quad(-X,-Y).
```

Here signs act on a two-valued bit, with a minus denoting complementation. **None** of the chosen pairs is opposite. For each matched pair put one unit uniformly on the four ways of adding one label opposite to either endpoint. Every triple is tight. A matched edge occurs with mass one. Any other edge can occur only in the two contributions based on the pairs of its endpoints, and gets at most $`1/4`$ from each. Normalize by $`N/2`$. This gives frequencies $`2/N`$ versus at most $`1/N`$.

Take a sufficiently small perturbation toward full support on the tight triples. The strict conditions in section 1 persist. In [the tests of groups](groups.md#1-which-components-to-form) the smallest biased best neighbor beats skip by at least

```math
 \left((1-1/(32N))(1-1/(16N))-(1-1/(4N))\right)\max W
           \ \ge\ 5\max W/(32N).
```

Near the displayed law take $`\max W\gt 1/N`$ and use $`N\ge16`$. The separation from other neighbors follows from the gap and the size of the bias. Ordered raw frequencies are justified in section 5.

## 3. A small space of invisible changes

Write $`t(e)`$ for the edge indicator of a triple. Let $A$ be the span of the $`t(e)`$ on tight triples. Use ordinary dot product on unordered edges. The perpendicular space $`A^\perp`$ has dimension $`1+\binom m2`$. Indeed for a symmetric edge array $E$ vanishing on tight triples all edges on opposite pairs have the same value $g$. For disjoint opposite pairs, add their two triple equations with the other endpoints and reverse the roles. The cross terms cancel, giving equality. For overlapping pairs compare with a disjoint one from another bit. On two copies of the same sign the value is $`-2g`$ by adjoining an opposite. To a third label, the entries from opposite endpoints sum to $`-g`$. Thus for distinct $i,j$ on bits $a,b$ with signs $`s_i,s_j`$,

```math
 E_{ij}=s_i s_j T_{ab}-g/2,\qquad T_{aa}=-3g/2,                      \qquad (1)
```

where the off-diagonal entries of the symmetric $T$ are free. Substitution gives the converse. This is the [opposite-copy identity](../om-dense-triples/walls.md#2-opposite-copies-and-a-necessary-matrix-equality) at `a05955782ae6ba6f5c0e31d0f017d8a25222dc71`.

For distinct matched pairs $p,q$ write $`F_{pq}`$ for the four unit edges between the endpoints of the two pairs, summed. Any combination with coefficient sums zero at every matched pair lies in $`\ker L_P`$. Indeed its two rows per pair agree, it has no internal entries and all incident sums vanish. Write $`v_p`$ for the sum of the two signed bit unit vectors of pair $p$. By (1),

```math
                         F_{pq}\cdot E=v_p^\top T v_q-2g.            \qquad (2)
```

We give changes whose evaluations on (1) are a complete coordinate system.

* In a block number the pairs $1,2,3,4$ as in section 2. Then $`F_{14}+F_{23}-F_{12}-F_{34}`$ evaluates to $`6g`$, by (2). Fix one reference block and divide this change by six to obtain $G$.
* For the two bits $X,Y$ of any block, average $`F_{14}-F_{12}-F_{u4}+F_{u2}`$ over the four pairs $u$ of a different block. Use the reference block if possible, and otherwise a fixed second block. The mean of $`v_u`$ is zero. Thus the average $J$ evaluates to $`3g-2T_{XY}`$. Put $`K_{XY}=(3G-J)/2`$.
* In each block the two coefficient vectors $`d_X=(1,0,-1,0)/2`$ and $`d_Y=(1,-1,0,0)/2`$ have sum zero and give the unit vectors of their bits when applied to the $`v_p`$. For bits $a,b$ of distinct blocks put $`K_{ab}=\sum_{p,q}d_a(p)d_b(q)F_{pq}`$, using their respective blocks. This evaluates to $`T_{ab}`$.

Every change has coefficient sums zero at every pair. Write $K$ for the span of $G$ and all $`K_{ab}`$. Their evaluations show independence and $`K\subseteq\ker L_P`$. They also prove the direct sum decomposition

```math
                   \mathbb R^{\binom N2}= A\oplus K .                \qquad (3)
```

Indeed an element of $K$ orthogonal to all of (1) has every coefficient zero, and the dimensions add up. Thus even the quotient retaining every direction modulo $K$ has the full span already from tight triples. The fraction of ambient dimension dropped tends to $`1/16`$.
## 4. Legal rows at exactly the same readings

For a moving triple $e$ on three different bits let

```math
               k_e=-3G/2+\sum_{\{i,j\}\subset e}s_i s_j K_{a_i a_j},
```

where $`a_i`$ is the bit of label $i$. By (1) and (2), $`t(e)-k_e\in A`$. Write it as $`\sum_f c_f t(f)`$ on tight triples. Each triple has three edges and $`k_e`$ has zero incident sums, so $`\sum_f c_f=1`$. All this can be done on at most four blocks. Include the blocks of the three bits, the reference block and, only if needed for a within-reference term, its auxiliary block. A within-reference term leaves just one other bit. At least two blocks are present. The same description (1) holds on this subsystem and the displayed orthogonality is local. A basis within it suffices, hence at most $`\binom{32}2`$ tight atoms are needed, independent of $N$.

At any positive tight law $`\mu`$ of section 2 take

```math
             \lambda_e=\mu+\epsilon\left(\delta_e-\sum_f c_f\delta_f\right).
                                                                         \qquad (4)
```

All laws have mass one. The finitely many positive decrements in (4) are on positive atoms, so one common arbitrarily small $`\epsilon\gt0`$ makes all the laws nonnegative. The only nontight mass is $`\epsilon`$ on the required pattern. The change in edge readings is **exactly** $`\epsilon k_e`$. Thus all these laws agree with the anchor on both stated sets of observations and retain all open anchor conditions. They preserve the singleton frequencies, including after any fixed core is adjoined.

For minimality, let a linear observation map preserve its value at the anchor on one usable row per pattern, possibly with unrelated positive masses and tight backgrounds. Pair the changes with (1). The corresponding functionals are positive multiples of

```math
               -3g/2+s_i s_j T_{ab}+s_i s_k T_{ac}+s_j s_k T_{bc}.
```

At any three bits the four patterns recover the four coefficients by sign averaging, and every pair occurs. Global reversal and choices of literal copies do not affect these evaluations. Therefore the kernel must have dimension at least $`1+\binom m2`$. This is a sharp dimension statement about **exact equality to the anchor**. A common winning point does not require such equality.

## 5. Consequences for adaptive projections

Suppose on the stated open region of actual prices the support is $`a(W)+f(L_P W)`$ with $a$ affine and $f$ arbitrary, or with $`W\bmod K`$ replacing $`L_PW`$. Take a sufficiently small common step in (4) so that the convex hull of the anchor and all the rows stays in this region. The support is affine on the hull. At a positive average including the anchor any maximizing vertex must maximize on every member by linearity and nonnegative deficits. This supplies a common vertex even if the anchor is on the boundary. Other anchor maximizers need not work.

A fixed finite refinement whose comparisons are nonconstant on the tight list can be frozen at a generic positive tight law as in [the wall test](../om-dense-triples/walls.md#3-one-list-of-any-fixed-polynomial-size). In particular raw order comparisons can always be frozen. To see this, each edge has a tight triple containing it but avoiding any other specified edge. For opposite endpoints take any third label avoiding the other edge. Otherwise there are at least two choices opposite to one endpoint and at most one choice can introduce the specified other edge. Thus all raw frequency differences are nonzero as functions on the tight simplex. The same argument freezes any additional finite comparison list after dropping identities, provided no remaining comparison vanishes on the entire tight list.

In [the first projection](order.md#3-fractional-choices-and-a-single-order) the selector is forced to $P$ for every preimage by the matched gap. With this selector fixed, all further terms there use $`(I-P)W(I-P)`$ only. In [the second](groups.md#4-what-one-winning-point-permits) every preimage makes the two directed choices of each matched pair. There are no skips and $`S=(I-P)/2`$. Its response sees $`SWS`$ and the other summand sees the raw order. The center terms are linear. Both bodies therefore have at least $`4\binom m3`$ common patterns **even when used together**. The same proof applies if all later support computations on this region are replaced with arbitrary functions of the indicated observations, provided the resulting support has the claimed dependence. In particular there is no cost or depth bound on such later refinements. The argument requires actual dependence of the support. It does not infer that dependence merely from a preferred integral presentation in a relaxation.

The [four-atom tests](order.md#5-two-copies-suffice-to-restore-a-cubic-count) examined small movements preserving signs and orders. Here the stronger requirement of equality of whole row differences uses a bounded larger list in (4). Every row still belongs to the same fixed common-winner family. The remaining issue is whether a different first step can change the support on these fibers without triggering a large common contact elsewhere.
