# A single matching projection for the entire experiment

The [selector experiment](switch.md) realizes the requested reduction at unchanged absolute test price, with a mixture on each forward comparison. There is also a construction with **one component**, the same cubic host and the very same full-cube native projection throughout. Even the particular edge added at each intervening step is fixed in advance. This uses the [label transfer](labels.md) for arbitrary input deficiencies. When every negative has deficiency one there is no loss in price or accuracy.

## Statement

Use $`Y,Z,h,m`$ from (1), $`K\ge2`$ and a desired output price $s$. Put
```math
S=h(Rs+2R^2+1),\qquad \eta=\sqrt{\frac{\ln 2}{2R}}+\sqrt{\frac{\ln(h+1)}{2R}} .
```
The original words may have arbitrary weights. There is a simple cubic bipartite host with $M$ essential flags and a single positive projection of this host to HALF-CLIQUE at
```math
v=8(M+2),\qquad N=\binom v2
```
with the following laws on that one flag cube.

* They alternate matching yes and no for $K$ pairs. All selected graphs have minimum degree two, remain connected under deletion of any vertex and have the edge expansion in (7) of the [earlier construction](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/lift.md#selected-expansion-and-connectivity). Every negative has deficiency one, with all deficient sets on both shores in the central range of the earlier (10).
* The original words are retained on $K$ disjoint sets of $m$ coordinates with their exact marginals. The forward gaps at price $s$, on the flags and natively, are at most $`\Delta_S(Y,Z)+\eta`$. Each forward comparison gains exactly $`\delta=\mathbb E|Z|-\mathbb E|Y|`$ in expectation. The intervening comparisons raise one prescribed flag and one corresponding native edge, with all else unchanged in the common experiment. Their directed gaps are zero at all prices.
* If the two source weights are $a$ and $`a+d`$, each new law is at one weight. The successive increases are $`d,1,d,1,\ldots,1,d`$. For arbitrary source weights the total expected increase is $`K\delta+K-1`$. These counts hold both on the matching flags and on all $N$ native positions.
* One may take $`M=O(Km^2)`$ by elementary padding, or $`M=O(Km)`$ with the [established superconcentrator theorem](https://doi.org/10.1137/0206022). For deficiency-one negatives there is an elementary $`O(Km)`$ version giving the exact forward gap $`\Delta_s(Y,Z)`$.

## Assigning the same available repairs on both sides

Write $`\nu(x)`$ for maximum matching size. Apply (6) with the one trivial label on $Y$ and label $`J=h-\nu(Z)`$ on $Z$. This is an integer from one through $h$. The resulting joint experiment $`(Y,Z,J)`$ uses the original marginal laws exactly and satisfies
```math
\sum_j\Pr[J=j]\Delta_s(Y\mid J=j,Z\mid J=j) \le\Delta_S(Y,Z)+\eta . \qquad (7)
```
In (7) the two arguments are the two conditional laws given the indicated event. If the deficiency is constant the label needs no transfer, and (7) holds with right side $`\Delta_s(Y,Z)`$. We never need to recognize $J$ by a small test.

Take one copy of the original board with $l$ repair positions, where $`l=h`$ in general and $`l=1`$ suffices when the negative deficiency is one. Add $l$ pairs of type $A$ and $l$ of type $B$, each pair a row and a column with their self-edge high. Join every old row to every $A$ column and every $B$ row to every old column, all high. The $l$ repair positions are the edges from $A$ row $i$ to $B$ column $i$. The resulting side, number of possible edges and fixed high count outside the data and repair positions are
```math
h_0=h+2l,\qquad m_0=m+2hl+3l,\qquad c=2hl+2l .
```
With $b$ repairs high the deficiency is
```math
\max\{h-\nu(x)-b,0\}. \qquad (8)
```
Indeed all new edges except the repairs meet the $`2l`$ vertices made of $A$ columns and $B$ rows. At most $`\nu(x)+2l+b`$ edges can be used. Starting with a maximum old matching, use up to $b$ unmatched pairs, one per available repair. For each such pair take the old row to the $A$ column, the associated repair edge and the $B$ row to the old column in place of two self-edges. Use all other self-edges. This attains the upper bound truncated at $`h_0`$.

For the linear general version use [the two networks of (17)](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/scale.md#a-common-set-of-slots-for-missing-matches) with $`l=h`$. They give (8) for **any** subset of $b$ bridges. In the attainment proof choose the required number of indices among the available bridges, route the unmatched rows to these first-network outputs and route the corresponding second-network inputs to the unmatched columns. No prescribed pairing of the unmatched endpoints is needed. Take the counts $`h_0\le161h`$, $`m_0\le246h`$ and $`c=m_0-m-h`$ from that construction.

At label $j$, keep the first $`j-1`$ repairs high and reserve the last position $l$. Before turning on the reserve, the augmented $Y$ passes and the augmented $Z$ has deficiency exactly one. Turning on the reserve repairs **every** sampled negative. This works for the extreme cases $`j=1,l`$. No source flag changes in the repair.

## One path of inputs

Draw $K$ independent triples $`(Y_i,Z_i,J_i)`$ with law (7). Take the disjoint union of $K$ augmented blocks. Use all initial repair settings selected by the labels throughout. At the two positions in pair $i$ use

* $`Z_t`$ with the reserve high for $`t\lt i`$,
* $`Y_i`$ and $`Z_i`$ respectively with the reserve low at $i$,
* $`Y_t`$ with the reserve low for $`t\gt i`$.

The union requires **every** block to pass. Earlier negatives have been repaired and later positives pass already. At the current no exactly one block lacks a single match. From that very no to the next yes the only change is switching on reserve $i$.

The board at this point need not be subcubic. Put
```math
n=Kh_0,\qquad r=Km_0,\qquad H=60r+3n,\qquad M=3H,\qquad W=7H/3 .
```
Apply the [spliced cubic construction and its exact deficiency identity](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/defect.md#joining-the-cycles). Each of the $r$ positions becomes one data flag, and the other flags of this cubic host are fixed in the experiment once the labels have been sampled. Take $a$ equal to the source yes weight for fixed weights and zero otherwise. Use the same optional prefix throughout the path, of length
```math
8r-3n-a_*,\qquad a_*=K(c+a)+\sum_{t=1}^K(J_t-1).
```
Since $`0\le a_*\le r`$, the length lies between $`4r`$ and $`8r`$. The resulting selected weight is
```math
W+\sum_{t=1}^K(|x_t|-a)+i-1 \qquad (9)
```
at either position of pair $i$, using the actual current data words $`x_t`$. The prefix cancels the random initial repair count. It never compensates for any later increase. If prescribed, choose its order as in [the earlier profile deletion argument](https://github.com/amcnamara/research-complexity/blob/2f96ed89f1c5a3b22b2af637fe89772e3ea0d565/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-core/avoid.md#a-common-order). The successful order works for every word and all these prefix lengths together when the stated bound is below one.

## What counts as the projection

The projected predicate is perfect matching of the **entire cubic host** on all $M$ independent flags. Its edges are essential since the regular bipartite host decomposes into perfect matchings. The restrictions and label-dependent choices above define laws of inputs to this predicate. They do not enter the native wiring.

Use the [single selector and leaves](wires.md) on these $M$ flags, with $`v/2-H-1`$ fillers and every remaining vertex isolated. This fixed map realizes matching on the whole cube. Every flag has one occurrence, so the native weights equal (9) plus a common fixed count. There is only one forward component at each step, with the same projection at all steps.

To bound a forward gap, freeze all triples outside the current block and the current label. On both signs one common positive coordinate substitution from its $m$ old flags gives all $M$ flags of the law, including the optional prefix. Under this conditioning the only data comparison is between the two conditional laws in (7). Integrate the bound over the current label and outside triples using independence. This proves the claimed gap for **each test**, even if the label is readable from the graph. The labels here are a way of bounding a test on one component. We impose no componentwise assertion on the subevents of that component. For a constant label one can also read the original active wires, giving equality of gaps.

This construction retains the source marginals in the data positions and fixes one native experiment from the outset. It does not take a previously given pair of interior native laws and replace them individually.
