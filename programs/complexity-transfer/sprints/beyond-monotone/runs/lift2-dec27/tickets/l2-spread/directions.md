# Moving the switch positions and the addresses

**ESCAPE · a second obstruction and a way around it.** There is a test that does not need to know the bank of possible switch ports. It uses the directions of the physically allowed tuples. It works for the free padding of the earlier projection. Equally valid padding forced to zero internally can defeat this test. The two experiments distinguish a global freedom from a local rank increment.

Use the [same graph, charge and cost rules](spread.md#exact-scope). In (1) below only a scalar count of the fixed wiring is prescribed. No hypothesis is made about which physical sites realize it. The equations, switch sites, edge translations, padding order, direct-sum matrix and flags can all change with the experiment.

## Recognize a direction without locating any switch

At each physical vertex $w$ with list $`Z_w`$ and each four-bit vector $a$ of weight at least two use the positive bit
```math
B_{wa}=[\,\exists s,t\in Z_w:\ s+t=a\ \text{over the binary field}\,].
```
Consider faces of the following kind.

* Ordinary lists are nonempty affine spaces in which no two distinct tuples differ in a single bit.
* Each switch list is a single tuple, with the optional addition of its neighbor in one coordinate. Switches are distinct and individually enabled. For this test require no other distance-one pairs. An unused permission may be fixed low.
* When the switches are regarded as **linear variables** before permission constraints, the attainable vectors of variables are exactly the solutions of the direct-sum span equations, with every padding variable free. The switch value is zero at its base tuple and one at its optional tuple.

These conditions hold for the [two linear networks](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/simultaneous.md#two-networks-in-series) with the [socket construction](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/zones.md#a-local-realization-on-the-existing-socket-cycles) and free unused last terminals for padding. An equality on at least two used incidences and a parity check have no distance-one pairs. Ignore unused tree arcs by pinning them. The [routes to other sites](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/anywhere.md#reach-a-chosen-vertex-inside-a-zone) also use equalities along paths. Only the optional endpoints can add a distance-one pair. Address translation cancels in every difference. Global equality of the first and last terminals identifies the projected solution space. In particular each extra target column for a bypass is represented by its own variable. This condition is stronger than knowing just the forced Boolean truth table.

Fix the total number of present directions across the whole collection of programs by requiring
```math
\sum_{w,a} B_{wa}=C . \qquad (1)
```
The bits in (1) never change with a switch setting. Their locations can be unknown. There is no requirement that the whole physical word have a fixed weight. At each vertex extend an incident vector by zero to the full edge set. Put
```math
W=\mathop{\mathrm{span}}\nolimits_{\mathbb F_2}
\{a\text{ extended from }w:B_{wa}=1\}
\subseteq\mathbb F_2^{E}.
```
For a switch changing the address on edge $e$, its unit vector $`e_e`$ belongs to $W$ if and only if its span column is zero.

To prove this, take a global solution before applying permissions. There is one by nonconstancy. Consider the difference to another such solution. Each ordinary vertex may take any vector in the direction space of its list. Their sum ranges over $W$ because the lists are affine and all their nonzero differences have weight at least two. The edge equations on differences require the sum including the switch contributions to vanish, since each edge has two incidences. Conversely any such vanishing sum gives a global difference, by assigning the chosen vector to each row. Thus changing just that switch among switches is possible precisely when $`e_e\in W`$. In the prescribed linear system this is precisely a zero column.

Now count
```math
D=\sum_{w,\,e\ni w}
 [\,\text{a pair at }w\text{ differs only on }e\,]\,[e_e\notin W] .
\qquad (2)
```
All enabled bypass flags count once since the target is nonzero. All enabled data columns except zero columns count once. No padding counts. These assertions are uniform even when an experiment chooses entirely new sites after seeing the circuit.

The producer sees just port bits. The predicates asking whether a pair is present are constant-size monotone circuits. From (1), thresholding all other $B$ bits at $C$ gives the complement of any one of them. Use the two signs to compute all linear membership tests by ordinary binary elimination and De Morgan simulation as in [the decoder](decode.md#physical-implementations). There are $`O(P)`$ generators and $`O(P)`$ queries in dimension $`O(P)`$. Even running a cubic elimination separately per query costs $`O(P^4)`$. Thus (2), truncated at any prescribed cap, has a unary threshold table in $`O(P^4)`$ monotone gates. It has a monotone extension away from the specified programs even though the displayed formula with unrestricted $W$ need not be monotone.

## Probability and actual NOT cost

Use the [pooled experiment](spread.md#exact-scope) with $R$ copies and $`R-1`$ bypasses. Let $X$ and $Y$ count enabled **nonzero** columns in one true and one false block under their respective laws. Assume
```math
\Pr[X\ge a]-\Pr[Y\ge a]\le\delta\qquad\text{for all integers }a .
\qquad (3)
```
Every test here is an ordinary monotone threshold of a fixed subset, costing at most $`2n^2`$ binary gates. Hence (3) holds on the earlier hard laws when that test price fits. There is no test of the hidden assignment in (3).

Couple the two counts so that $`X\le Y`$ except with probability at most $`\delta`$. To see this, use the least integer at which the cumulative probability reaches a uniform level $`t\in(0,1)`$. For $Y$ use level $`t+\delta`$ modulo one. If $`t+\delta\le1`$, then at the chosen value for $Y$ the cumulative probability of $X$ is at least $t$, by (3). Ignore null endpoints. Take independent copies of the coupling for the blocks. At each score, the stage counts have joint realization
```math
D_i=i+\sum_{j\lt i}Y_j+\sum_{j\ge i} X_j,\qquad 0\le i\lt R .
```
If $b$ is the list length, write $m$ for the number of nonzero columns in one block. Either a union bound on the $`R-1`$ possible coupling failures or the counting argument below gives
```math
\Pr[\text{hit}]\le \frac bR +\frac{R-1}{R}\min(R,b,m)\delta .
\qquad (4)
```

Indeed fix the score and list. For an integer $t$ put $`F(t)`$ equal to the number of listed distinct values strictly below $t$. If the step from $`D_i`$ to $`D_{i+1}`$ is positive then its increase of $F$ pays for a hit at $`D_i`$. Otherwise $`X_i-Y_i\ge1`$, and the hit plus the decrease of $F$ counts at most the listed values in $`[D_{i+1},D_i]`$, bounded by $`\min(b,X_i-Y_i)\le\min(b,m)`$. Sum these inequalities and include the last hit, for which $`F(D_{R-1})`$ plus the hit is at most $b$. This charges at most $`\min(b,m)`$ per failed step. Divide the expectation by $R$. The union bound gives the alternative $R$ in the minimum. Compare the supervisor's [single-step list argument](https://github.com/amcnamara/research-complexity/blob/598f7b1fdf216aa9998e4e83838e3c3e425174c7/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-184842-hour-four.md#how-much-probability-can-a-short-transcript-list-carry) using the drift of transcript tails.
There is no dependence on how the dummy bits fill the score. The argument is about projections for which the actual observations are determined by that score. Changing padding in a way that reveals the stage to the predictor falls outside the comparison.

There are at most $`A=R(n+1)`$ values to encode. With no zero columns and interval $`[u,h]`$ all counts are in $`[Ru,Rh+R-1]`$. Clip below and above this interval and subtract the lower endpoint using shifted unary thresholds. Then $`A=R(h-u+1)`$ suffices. The [selector](spread.md#the-producer-price) uses $`\lceil\log_2 A\rceil`$ NOTs and size $`O(P^4)`$, including every producer. One can take a common upper bound for $A$ when using the unshifted variant across different questions. With $H$ possible values of $C$, use the [layer guards](decode.md#physical-implementations) on the $B$ bits to obtain $`HA`$ values for $`O(HP^4)`$ gates. The offset is fixed for an experiment.

For example, with $`0\lt\epsilon\lt1`$, $`R=\lfloor v^{1-\epsilon/2}\rfloor`$ and $n$ a small multiple of $`v^{\epsilon/4}/\sqrt{\log_2 v}`$ rounded down, the unshifted range is $`O(v^{1-\epsilon/4}/\sqrt{\log_2 v})`$. It allows $`H\le v^{\epsilon/4}`$ and still $`HA=o(v)`$. For $`b=O(v^{1-\epsilon})`$ and $`\delta=1/(vR)`$ the right side of (4) tends to zero. At $`P^8`$, [adding this rank to the old interval index](spread.md#a-correct-separator-at-the-original-cap) gives a correct implementation retaining sixteen saved NOTs on all large orders. In this application take projections where the old aggregate rank is a function of the score, as in the simultaneous construction. The price remains $`O(P^6)`$. This construction has the same gap to a growing saving as the earlier example. With the small producer alone there is no decision. With the actual decision the transcript budget is linear in $v$ when written as a number of values.

There are many programs at one value of $C$. For example in the [routing construction](routing.md#random-placement-on-a-fixed-bank) with the mandatory block left without a bypass one can fix a program for each ordered placement. Since $C$ has at most $`11v+1`$ choices, at least that total number of placements divided by $`11v+1`$ share one value. All consistent edge translations preserve it. This counting argument does not permit one to prescribe $C$ **after** constructing a producer specialized to a different value.

## Pinned padding defeats this calculation

Choose $f$ with no zero columns. This loses no essential window question. An arbitrary predicate can instead replace each zero column by a separate new basis vector with target entry zero. Feasibility is unchanged at every input and all input weights are unchanged. The extra equations are private pins.

At an unused last terminal of each padding index impose the additional equation $`y_i=0`$. The switch stays at the first terminal. The global system still accepts precisely (2) of [the pooled experiment](https://github.com/amcnamara/research-complexity/blob/2c6c2a3a5d1e4a0fd2fc41c96d6ed52a202e1893/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-final-gate/fibers.md#prepare-copies-with-a-common-score). The new equations simply force the padding variables to zero independently of which ones were permitted. For this countertest use the simultaneous construction without additional overlapping tests. These last-terminal equations can be imposed at the owners as local affine restrictions before eliminating internal bits. They introduce no new incident variable. The number of independent equations still does not exceed the number of variables in the local relation.

This modification preserves the [small-group argument](https://github.com/amcnamara/research-complexity/blob/e65fb2052ffddf22fae70a893133cbfd0eb7abcf/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-direct/simultaneous.md#why-every-small-boundary-sees-exactly-one-unit-per-switch). At the last terminals fix a global solution with all the extra variables zero. The dual network on a small set of zones allows these prescribed last terminals with any first-network outputs. The independence and boundary determination in the first network are unchanged. Restriction and extension by zero still apply on physical subsets. In particular aggregate ranks and total weight are functions of the same score. The global affine inconsistency on false inputs yields one common Bob cover as before. No permission has been simulated by a negative wire.

But now every padding column is nonzero too. Formula (2) equals the entire switch score. Even giving the detector the **correct** new value of $C$, its transcript at a score has one possibility. This also holds after the sum with the original coarse rank. For an experiment with this use of (2), use a cap high enough to include all switch counts or simply saturate at the producer's old cap. Either is constant at a score. The first, component-based decoder still works under its own program and bank hypotheses because these private columns are irrelevant to the Boolean function.

Thus changing the **linear representation** of the same hard question can collapse the second statistic on a common score fiber. It leaves arbitrary supplied transcripts unresolved. This test and the producer construction leave the three lower premises in [the earlier comparison](spread.md#other-choices-and-the-remaining-gap) untouched.

## Finite check at the same structural count

[The replay](directions.py) uses the square of a cycle of length 24 as a small four-regular test graph. The first center has address choices $`(1,1,0,0)`$ and $`(0,0,0,1)`$ on its three data edges and bypass. The other center has a fixed $`(1,1,0)`$ on its three data edges. Thus the two blocks test the AND of the first two bits, with the third permission on an independent pinned coordinate. The base target is nonzero and all data columns are nonzero. At each padding cell two edges out of a triangle vertex must agree by the other two vertices. Requiring equality with the third incidence leaves that bit free. Requiring even parity forces it low. An unused second cell uses the opposite rule with its leaf fixed low, making $`C=9`$ in both experiments. No stage identifications are given to the detector.

The 36,864 words cover all 256 subsets, 24 rotations, three address translations and both rules. The 288 stage samples have score five. The true block enables the first two bits and the false block the first and third. The detector returns $`(4,5)`$ on the two stages with free padding and $`(5,5)`$ with pinned padding. The replay checks global assignments on both sides by the edge equations. The law is deliberately easy and tests the statistic. A separate computation checked 3,136 pairs of quantile arrays of length five and 7,504 bounds on optimal lists for the pairs having $`\delta\le1/5`$. These small checks do not verify the large host, its routing or a window lower hypothesis.
