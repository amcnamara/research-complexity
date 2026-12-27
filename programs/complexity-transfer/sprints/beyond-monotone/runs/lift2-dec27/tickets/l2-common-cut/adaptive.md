# Short certificates for adjacent ranks

The [fixed-score theorem](scores.md) restricts the same $J$ scores across a whole decision tree. Here we can use a different list for each input. We pay for this by requiring certificates for boundaries of the ordered transcript on the promise, by using more room for routing and by allowing fewer exceptional boundaries. The routing below uses expansion alone.

## Statement

Keep [the same host, promise, transcript, comparison and size convention](scores.md). Thus $`Q=2^k`$ and $p$ records the actual NOT inputs as an integer. Mark at most $B$ boundaries of $`\{1,\ldots,Q-1\}`$ exceptional. Define the coarser rank
$`b(p)=\#\{t\le p: t\text{ is an ordinary boundary}\}`$
with $t$ ranging over those positive boundaries. We also write $`b(Z)=b(p(Z))`$. It is nondecreasing under inclusion.

Designate one arbitrary tuple at every vertex, leaving all other labels visible. Fix a menu of $A$ sums of local real scores as in [the score hypothesis](scores.md#hypothesis-and-conclusion). Only the increments from a singleton to that singleton plus the designated tuple need be nonnegative here. There are no oracle gates. For each promised word $Z$ require the following two certificates, each of length at most a fixed $J$.

* There is a list of scores such that any promised $X$ with the same visible labels and at least their values on $Z$ satisfies $`b(X)\ge b(Z)`$.
* There is a possibly different list with the reverse inequalities forcing $`b(X)\le b(Z)`$.

Lists may depend on all of $Z$. Empty lists are allowed. Equivalently one needs the appropriate one-sided guarantees for the adjacent ordinary boundaries at $Z$, when they exist. In particular suppose for each ordinary threshold $t$ the predicate $`[p\ge t]`$ on promised words is a monotone function of at most $J$ menu scores at fixed visible labels. Use the nearest threshold on either side. Even a different nonnegative linear test on the original ports for every ordinary threshold works with $`J=1`$, $`A\le Q`$. We do **not** infer global threshold certificates from tests valid only at a conditional prefix.

Fix nonnegative $`\beta,\delta`$, $`\epsilon\gt0`$, and a positive integer $J$ with

```math
 \beta+(2J+1)\epsilon+\delta\lt 1/2. \qquad (7)
```

For all large orders suppose $`r=B+1=O(P^\beta)`$ and $`\log(2A)=O(P^\delta\log P)`$, allowing any polynomial menu for $`\delta=0`$. Put $`n=\lfloor P^\epsilon\rfloor`$. If $`Q=o(P)`$, every binary span instance on $n$ columns and every window of length at most

```math
 d=\min(n+1,\lfloor c v/Q\rfloor) \qquad (8)
```

admits a **single wire substitution and one comparison** as in (1), for a sufficiently small fixed $`c\gt0`$. Thus $`H(n,d)\le s`$, in particular at $`s\le P^8`$. When there are no exceptions the entire transcript is constant on that window. For arbitrary distinct nonnegative weighted tests for the transcript thresholds without exceptions any $`\epsilon\lt1/6`$ works. The weight width tends to infinity, with no logarithmic loss in (8).

Here is the underlying choice of variables. At a trial center activate many dummy permissions but no data in the current copy. Find two short lists at the **ends** of a rank interval of the padding chain. Only then select one site per variable and remove a matching number of dummy permissions. The selection must be possible simultaneously for every pair of short lists, since the trial center and its certificates can see the routing. We show how to make this choice without changing one wire of the already programmed routing.

## A linear supply of padding

Use $`D_{jw}`$ from [the singleton maximum](scores.md#separate-padding-from-data). Fix a small positive constant $`\theta`$ below, and for each menu entry take $`W_j`$ to be the last value in the top $`\lceil\theta v\rceil`$ vertices by $`D_{jw}`$, breaking ties arbitrarily. We want many pads with increment **at least** $`W_j`$ and many sites with increment **at most** $`W_j`$.

Mark vertices independently with a small fixed probability $`\xi`$. Keep a vertex as a pad only if marked with no marked neighbor. Independently assign to it a uniformly random singleton different from its designated tuple. For any score among its top vertices at least a $`1/17`$ fraction can be picked at mutual distance at least three by greedy deletion. On these vertices the events of surviving with a particular maximizing singleton are independent, each of probability $`\xi(1-\xi)^4/15`$. Consequently with positive probability at most $`2\xi v`$ vertices are marked and every score has at least $`c_1 v`$ good pads, for a fixed $`c_1\gt0`$. Indeed binomial tails for each of these constant-fraction deviations are $`\exp(-\Omega(v))`$, while $`\log(2A)=o(v)`$. The pads are independent in the graph. Choose $`\xi`$ small enough for the [pruning calculation](scores.md#separate-padding-from-data) after deleting all their closed neighborhoods to leave order at least $`v/2`$ and expansion at least half the original. This choice is independent of $`\theta`$. All unused pads will simply remain singletons.

## Place dispersed sites with no minor premise

Choose constants $`\gamma,\lambda`$ with

```math
 \beta+(2J+1)\epsilon+\delta\lt\gamma\lt\lambda\lt1-\gamma .
```

Use $M$ the next power of two at least $`v^\gamma`$ for the number of channels. The following detail of [the sparse tile construction](../l2-parallel/range.md#keeping-the-routed-subgraph-small) allows the unary centers to be chosen from a linear volume, even though $`M=o(v)`$.

In the pruned graph let $h$ denote its fixed positive expansion bound. Take disjoint connected tiles of size $`L=\lceil v^\lambda\rceil`$, totaling a sufficiently small fixed fraction of $v$. To take the next tile, prune after deleting only all previously taken tiles, then take the first $L$ vertices of a breadth first search. The tree depth is $`O(\log v)`$, since until half the graph each ball grows by a fixed factor by expansion and degree four, and balls exceeding half intersect. The fraction is fixed small enough for every such pruning. After all tiles $X$ have been removed prune again and write $Y$ for the extra removals, $H$ for the remaining expander. There are at least $`h|X|`$ edges from $X$ to $H$. Indeed $`|X\cup Y|`$ is at most half the starting order, and at most $`h|Y|/2`$ of its outgoing edges leave $Y$ by the removal rule.

At each vertex of $H$ adjacent to a tile, mark one incident edge to a tile. There are at least $`h|X|/4`$ marks with distinct ends in $H$. Ignore tiles with fewer than $`hL/8`$ marks. Since no tile has more than $`4L`$, at least $`c_2 v/L`$ good tiles remain for fixed $`c_2\gt0`$ independent of $`\theta`$.

Randomly select $`5M`$ different good tiles in sequence, picking one uniform vertex of each. For any score the conditional probability of hitting a top vertex at each draw is at most $`3\theta/c_2`$, because $`5M=o(v/L)`$. Choose $`\theta`$ sufficiently small in terms of $`J,c_2`$. With positive probability fewer than $`M/(4J)`$ of the draws hit the top set for **each** score. For one score the probability of at least $`b_0=\lceil M/(4J)\rceil`$ such hits is at most

```math
 \binom{5M}{b_0}(3\theta/c_2)^{b_0}\le\exp(-\Omega(M)).,
```

by summing over prescribed hit times. This beats the menu size. Keep $M$ independent centers by greedy deletion. They lie in distinct tiles. Any list of up to $`2J`$ scores has at least $`M/2`$ centers outside all its top sets.

Use the OR of $r$ copies and the [permutation network of the first construction](scores.md#choose-permission-sites-after-routing), with the following changes. On the output side give each copy $n$ data groups and a private dummy group. Divide the $M$ output positions equally up to one among $`2rn`$ parts. Each copy gets one part per data group and $n$ parts combined into its dummy group. Each coefficient is the parity of the channels in its group, computed by a binary sum tree. Dummy outputs have unrestricted ends. Hence enabling even one data channel permits the coefficient, and with none it is zero. Pinned leaves, wires and the affine relations alone determine the projected host word. There is no evaluation of an OR or parity by substitution gates.

The graph, including the same extra edge and path, has $`O(M\log M+rn^2)=O(M\log v)`$ vertices plus edges by (7) and the choice of $`\gamma`$. Use two equality subdivisions per ordinary guest edge as before. Give each unary leaf its selected center's tile and every other graph vertex a distinct further good tile. The count fits since $`M\log v=o(v/L)`$. For each guest edge in turn, choose unused marks of its tiles in the current pruned remainder of $H$ and join them by a path of length $`O(\log v)`$ there. Delete previously used paths and recompute the pruning from $H$ for each step. Total deletion including extra pruning is $`O(M\log^2 v)=o(L)`$, so all requests succeed. Inside each tile use the median of the at most three attachments in its tree, taking a path from the prescribed center in a unary tile. These paths give a subdivision, with vertex-disjoint interiors. No choice of the eventual switch settings affects these sites or their used incidences.

Translate as in [the first construction](scores.md#choose-permission-sites-after-routing) so every candidate's optional port is its designated tuple and every pad has its chosen baseline. The unary increment of score $j$ at a selected site $w$ is now a known number in $`[0,D_{jw}]`$. For each list of up to $`2J`$ scores, discard its top sites as above and take a largest cell in the product of meshes on $`[0,W_j]`$ with $n$ equal bins per nonzero interval. At least $`M/(2n^{2J})`$ sites remain in that cell. The increments differ by at most $`W_j/n`$ in each listed coordinate.

## One programming works for every list

Assign the $M$ sites by a uniform permutation to the output positions. Each part has at least $`M/(4rn)`$ sites. For a fixed chosen cell, the probability that a part misses the cell is at most

```math
 \exp\left(-\frac{M}{8rn^{2J+1}}\right)
```

by sampling without replacement. There are at most $`(1+A)^{2J}`$ lists and $`2rn`$ parts. By (7) and $`\gamma`$ their union bound is less than one. Each chosen cell therefore supplies one site per data group and at least $n$ dummy sites per copy. We may fix the permutation and all program tables once for the whole experiment.

As before, a feasible copy gives a translated row and an infeasible direct sum gives matching parity coefficients with odd demands and hence a covering column. There is no coefficient on a spare edge. All unused pads are safe even when enabled. The two subdivisions, spare components and the [equal-weight exchange](scores.md#full-closures-and-the-two-vertex-test) apply unchanged. Fixed fillings can set the weight when all sites and pads are off to $`4v`$. There are $`o(v)`$ routed vertices, the pad fraction is small, and the additional contributions are at most $`M+2\xi v`$. In particular every image has the two-vertex coverage in $`[3v,6v]`$.

## Protect one rank from both directions

Partition the pads into disjoint blocks of length
$`m=\lceil C(d+\log(2Av))\rceil`$,
discarding a remainder, so that in each block at least $`\rho m`$ pads are good for each score, for a fixed $`\rho\gt0`$. This is possible by a uniform permutation of the pads and a union bound. For detail, each designated set has density at least $`c_1`$. Since $`m=o(v)`$, at each draw of a specified block viewed in isolation the conditional probability of a good pad is at least $`c_1/2`$. Thus the exponential moment of minus the number of good pads is bounded by $`(1-(1-e^{-1})c_1/2)^m`$ by iteration. Take $`\rho=c_1/8`$ and $C$ large enough. The same elementary moment argument with independent draws gives the constant-fraction estimates used earlier. The retained length is at least $`c_1 v/2`$ eventually.

Here is a finite rule for **one block**, given any current copy, saved no inputs on earlier copies and earlier blocks fully enabled. For reference words enable all dummy sites of earlier copies and of the current copy. Keep **every future dummy group off**. Keep current and future data off, and turn on successive pads in the block. Future blocks are off. Within this block the reference $`b`$ increases weakly by inclusion. Its endpoint difference $`\Delta`$ is known independently of the order. There is a constant $K$ depending only on $`\rho,J`$ such that either

```math
 m\le K d\,\Delta \qquad (9)
```

or we can freeze the padding and choose current data and dummy sites so that all the images in the window have the same coarse rank.

To prove the rule, order the block uniformly at random, with indices zero through $m$ counting pads enabled. For each attained rank value $a$, let $i$ be its first index and $j$ its last. These can be found as first hits from opposite directions. Fix a lower certificate at index $i$ and an upper certificate at $j$, each selected by the reference word alone. Trim initial indices of this interval until at least $d$ good pads for **each lower score** have been added since $i$. Trim terminal indices until at least $d$ good pads for **each upper score** have been removed since $j$.

Only consider potential surviving indices in the middle third of $`[0,m]`$. Call the order good if both the first and last $`\lfloor m/3\rfloor`$ positions contain at least $`\rho' m`$ good pads for every score, for a fixed sufficiently small $`\rho'\gt0`$. This has probability at least one half for large $C$. Indeed expose just the first $`\lfloor\rho m/4\rfloor`$ of either third in its direction, with conditional success at least $`\rho/2`$, and use the preceding exponential moment estimate and union bound over the menu. Increase $C$ so $`d\le\rho' m`$.

Count discarded middle indices only on the good event. For a fixed rank value, expose the permutation forward to its first hit. If absent or beyond the middle third, there is no loss to count. If any lower-certificate score has fewer than $`\rho' m`$ good pads remaining, the good event cannot hold. Otherwise the remaining permutation is uniform **without conditioning on goodness**. For a listed score with $g$ good pads among $u$ remaining, the expected position at which it gets hit number $d$ is $`d(u+1)/(g+1)`$ because the $`g+1`$ gaps between and around the marked positions have equal expected size by symmetry. This expectation is at most $`2d/\rho'`$. The maximum over the certificate is at most the sum, so expected discarded middle indices times the indicator of goodness cost at most $`2Jd/\rho'`$. The reverse exposure uses the actual **last** hit and its own upper certificate. It has the same bound. No independence between the two exposures or prior knowledge of the applicable certificates is required.

There are at most $`1+\Delta`$ possible integer ranks. If no good order leaves a middle index, at least $`m/8`$ indices are lost in expectation with the indicator included. Therefore $`m\le (32J/\rho')d(1+\Delta)`$. Taking $`C\gt64J/\rho'`$ gives (9) with $`K=64J/\rho'`$, including the case of zero change. This two-sided argument is why the full menu contributes to the minimum **block** size, but costs no logarithm per **rank**.

For a surviving index take the joint cell for the two endpoint certificates. For a window $`[\ell,h]`$ of at most $d$ weights, remove $`\ell`$ enabled dummy sites of the current copy from that cell. Set one data site per variable in that cell to the corresponding wire. The other current data sites remain off. For each listed score the change relative to the reference at the surviving index lies between $`-dW_j`$ and $`dW_j`$. Indeed pair $`\ell`$ live sites with the removed sites at cost at most $`\ell W_j/n`$ and bound the remaining at most $`d-1`$ contributions by $`W_j`$ each. These inequalities include $`W_j=0`$. The pads between the index and each end of its rank interval absorb these errors in the required direction. Visible labels never change. Thus both certificates apply and all window images have rank $a$. This proves the rule.

## Charge failures and stop

If (9) holds, enable the block permanently and go to the next block. Otherwise take the common coarse rank substitution. If (1) holds we are done. If it fails, save the higher-transcript no in the current copy. Its integer transcript is an exceptional boundary since the lower-transcript yes has the same coarse rank. Restore the current dummy group in full, enable the whole block and move to a fresh copy and block, enabling the new dummy group for its reference. Every later trial contains the saved no image. Its data and earlier dummy positions persist, and the new trial can remove dummy positions only where the saved word had the entire group off. Thus the charged boundary can never again lie strictly above a later yes transcript. There are at most $B$ such charges, hence $r$ copies suffice.

**Correction to `d2aa4bfeb`.** The original version enabled future dummy groups too soon. The [regression](trials.py) has a future group whose completeness supplies a NOT input. Switching to that copy and removing two of its sites can drop the rank from 48 to 32. Deferring that group is essential for inclusion across copies. The within-block estimate uses only the current dummy group and is unchanged.

Reference words at consecutive block endpoints only increase, even when data are saved. The total of $`\Delta`$ over blocks satisfying (9) is at most $`Q-1`$. Thus the total length of failed blocks is at most

```math
 Kd(Q-1)+Bm.
```

The first term fits within $`c_1v/4`$ by choosing $c$ small. The second is $`o(v)`$ by (7), (8) and the menu bound. So some block succeeds. As in [the comparison proof](scores.md), constant predicates can use a fixed promised word of the desired sign. In the nonconstant case a successful projection preserves the answer on all inputs in the cube, regardless of the window. Its comparison uses no extra gates. Both the trial center and the list choices disappear from the final substitution.

## Scope

The endpoint certificates differ from [adaptive aggregate rank certificates](../l2-direct/adaptive.md) for a **next bit**. A next-bit certificate is valid only inside a prescribed prefix. To certify a whole threshold on the promise it may be necessary to preserve many earlier decisions at once. In the other direction, arbitrary real local weights can distinguish every pair of assignments even when coarse aggregate counts agree. The [exceptional-prefix proof](../../reports/2026-12-27-180342-prefixes.md) also has a different observation hypothesis. Its saving of an offending no carries over, here with one block lost per exception. Unlike that argument, here the imaginary reference and the compared word need not have equal observations. The [weighted parallel bound](../l2-parallel/mixed.md) concerns a collection of comparison outcomes and arbitrary exceptions, without requiring those comparisons to be the ordered boundaries of one transcript.

The certificate condition is substantive. For a general increasing integer rank, one can certify from below by the sum of the positions present in the word and from above by the sum on absent positions. This trivial construction can use exponentially many different scores. Neither the actual gate budget nor the small number of ranks has been shown to imply the menu and list bounds of (7).
