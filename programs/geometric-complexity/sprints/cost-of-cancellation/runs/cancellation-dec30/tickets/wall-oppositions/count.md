# How far the chain count takes a single pair

This is an author derivation for `signed`, including a check of the inputs of [the supervisor’s (5)](../../reports/2026-12-30-100827-visible-chains.md#5-recovering-tags-and-charging-one-endpoint) at `afe712a79fcef49b23a46c522943143dcc62852c`. It supplies no independent review verdict. Logs are binary. Write $`D=n(n+1)/2`$ and $`C_n=\mathrm{conv}\{p(x):x\in\{0,1\}^n\}`$, with $p$ listing bits and distinct unordered products.

Use a signed real affine graph with $G$ physical binary maxima computing the scalar support, allowing arbitrary sharing, cancellations, depth and skips. For exact local computation take the original graph. For bounded uniform absolute error on **all** real prices take the homogeneous graph first. Dividing the computation along a ray by the scaling parameter and taking the limit removes every affine constant by induction and gives the exact support. Strict signs at finitely many nonzero test prices in the limit persist after common sufficiently large scaling in the biased graph. This last assertion localizes directions, with no fixed-radius neighborhood guarantee for the biased approximation.

## What is charged

Fix **any** edge. Use [FAN’s recoding and price](../merged-fan/edge.md#an-exposed-join-at-any-two-words) at `42e6ad27fc609c811288e93dcfa5b6c69aaf32fa`. Permutations and complements are affine on this display. For words differing only at $k$, toggling each other bit by $`x_k`$ is an involution. The new product on two other bits is $`x_ix_j+x_k-x_kx_i-x_kx_j`$, and the new product with $k$ is $`x_k-x_kx_i`$. Thus we can write the words as $`(1,0,a),(0,1,c)`$. The price

```math
 w_0=-st-s\,d_H(z,a)-t\,d_H(z,c)
```

on $`(s,t,z)`$ exposes just these and the base $`s=t=0`$. The two endpoint coordinates, $`\beta=p(z)-s p(a)-t p(c)`$ and $`H=1-s-t`$ give the join $J$ and extend base affine scores by zero at the endpoints. Work in this chart by pulling back prices, ignoring additive constants.

At $`w_0`$ freeze the strict comparisons, differentiate the affine nodes, and use a maximum of the two changes at a tie. Induction verifies exact changes for small positive steps in any one direction. Thus the directional graph computes $`h_J`$. For a finite list of directions in the open edge wall of $J$, one common step recovers the same strict decisions of the tied physical comparisons and exposes just the original edge. The step can fit any prescribed neighborhood.

Use [the earlier split](../merged-fan/reversals.md#larger-polynomial-budgets), related to [Hertrich and Loho, v4, Theorem 4.1 and Proposition 4.2](https://arxiv.org/pdf/2411.03006v4#page=12). Collect each maximum as an affine bypass plus a hinge on the difference, retaining labels. Split each argument into $`P_i-N_i`$ by substituting the earlier $`A_j-B_j`$, assigning its terms according to sign after collection, and keeping raw linear forms in $`P_i`$. Use $`A_i=\max(P_i,N_i), B_i=N_i`$. At the linear output do the corresponding split. Nonnegative dependence of the two supports on earlier convex nodes gives

```math
 h_J=A_o-B_o,\qquad A_o=h_R,\quad B_o=h_Q,\quad J+Q=R.
```

The positive side has a lift of width $`b\le2G`$. Minimize its output subject to the two lower bounds per maximum and the affine equations. The evaluated values are feasible and minimal by induction. Dualizing yields a fixed feasible region with two nonnegative variables per maximum, free variables for equations and objective linear in prices. Finite support in every direction bounds the polyhedral coefficient image. This argument does not duplicate gates with many consumers.

Count only the physical labels whose $`A_i`$ feeds $`B_o`$ on a positive-coefficient path through either slot. Let $h$ count those with both strict signs somewhere on the open wall. Let $j$ be the maximum number opposing strictly on **one pair** there. Zero on either side pays nothing. Write $W$ for the equal-endpoint price space, $U$ for that open wall in $W$, and $K$ for its closure.

## Checking the trace lower bound

Use one arbitrary representative of each vertex of the projection of $Q$ to $W$ exposed uniquely somewhere in $U$. Every price in $K$ has a maximizing representative. Indeed one may move toward a price in $U$, avoid the finitely many proper projected tie hyperplanes, and take a constant subsequence of winners. This applies after every further refinement retaining both endpoints. Small successive positive perturbations retain all earlier strict losses on the finite vertex sets. For any exposed target subface $S$ containing the edge, choose a price in the relative interior of its normal cone avoiding the hyperplanes of differences of negative vertices outside $`\mathrm{span}(S-S)`$. They are proper there by the span of the normal cone. Thus all differences of negative maximizers belong to $`\mathrm{span}(S-S)`$. This choice can preserve the earlier strict losses.

Here are my checks of the combinatorial and numerical steps of the supervisor’s construction.

1. Use its $B$ ordered blocks of $`m=h_0(p+q)`$ data positions each, with $`h_0`$ chains per block, $p$ anchors and $q$ items per chain. For each block reserve two mode flags and a binary count through $m$. The squared flag penalties and the forbidden ordered products force one earlier selector block and one later payload block. In the remaining zero-penalty equations the count vanishes outside the payload, so each block weight is exactly its selector flag there. In the payload the count records the unrestricted weight. Pin unused bits to zero. Thus there are $`\binom B2 m`$ modes including the selected position $i$. This reuses [BRIDGE’s ordered blocks](../scalar-records/blocks.md).
2. In one chain write $`u=\sum_a U_a`$ for the number of anchors and choose item tags $`\lambda_j\in[p]`$. With $`A(u)=\sum_j[2u+1-2\lambda_j]_+`$ the item reward is at most $`A(u)\le2pq`$. Charge each set anchor $a$ the increment $`A(a)-A(a-1)\ge0`$. A missing predecessor costs $`2pq+1`$ per inversion, so no such choice ties. On prefixes the charge telescopes since $`A(0)=0`$, and the unique best item bits indicate $`u\ge\lambda_j`$ by odd coefficients. All maxima equal zero.
3. The within-block quadratic coefficients are independent of the tags. They vanish on the single selected bit as well as on empty blocks. All remaining linear coefficients, including the expanded inversion penalties, use the cross products of the earlier selected position with later payload positions. Any such pair is nonzero only in its own mode. Thus one quadratic price realizes **every** prescribed array simultaneously. For a fixed mode write $`R_a,T_j`$ for the cross readings of anchors and items. Then $`T_j=R_{\lambda_j}`$ on the exposed face, including other modes and endpoints. By the generic choice above the relation holds on differences of the trace, the set of listed representatives winning there.
4. Choose $g$ with $`(3/2)^g\gt b+1`$ and set $`k=g(g+1)/2`$. If $k$ chains in a mode each have a pair $`a\lt a'`$ with $`R_a-R_{a'}`$ constant on the trace, isolate that mode. Keep just lengths $`a-1,a`$ in each chosen chain by setting the predecessor to one when present and the next anchor to zero. The next exists since $`a\lt a'`$. Empty the other chains. On the surviving base the $k$ differences are the selected raw bits $`U_a`$, freely independent before the next step. Use the first $g$ as inputs and impose each pair product in another of the $k$ positions. The quadratic penalty $`xy-2xv-2yv+3v`$ for raw bits has values $`3v,v,1-v`$ according as $`x+y=0,1,2`$. Its zeros are exactly $`v=xy`$. This step uses raw coordinates, avoiding multiplication of cross readings.
5. In the refined trace choose a representative minimizing the linear part of $H$. For each nonempty $`I\subseteq[g]`$ perturb by $`\epsilon(\eta_I-H)`$, where $`\eta_I`$ sums the corresponding input differences with coefficient one and the pair differences inside $I$ with coefficient minus two. The new increment divided by $`\epsilon`$ is zero on the endpoints and $`-(1-|I\cap T|)^2`$ at the base word indexed by $T$. Every tested price has a winning representative in the refined trace for a common small $`\epsilon\gt0`$. The input and product differences are constant there. Thus the **same height minimizer** wins at all these prices, even if another representative would fail.
6. Add that point to each base word, taking one preimage in the positive lift per column. The scaled slack is exactly $`(1-|I\cap T|)^2`$. Optimal dual multipliers give nonnegative rank at most $b$, including for unbounded fibers. Append the all-ones empty row at cost one. By [Kaibel and Weltge, v6, Lemma 1 and proof of Theorem 1, pp. 2–3](https://arxiv.org/pdf/1307.3543v6#page=3), a positive rectangle avoiding singleton intersections covers at most $`2^g`$ of the $`3^g`$ disjoint pairs. This contradicts the choice of $g$.

Consequently at most $`k-1`$ chains per mode can have coincident anchor readings on trace differences. The trace alone detects which ones, and in every other chain it recovers each tag. No independence of the optimizer choices across arrays is assumed. If $`T_*`$ counts traces, the supervisor’s (5) follows.

```math
 \log T_*\ge \binom B2 m(h_0-k+1)q\log p .                              \qquad (5)
```

For $`G\le n^A`$ take $`g=\lceil\log_{3/2}(2n^A+2)\rceil`$, $`\ell=\lceil\log n\rceil`$, $`B=\ell`$, $`h_0=k\ell`$. Set $`z=\lfloor(n-2-B(2+\lceil\log(n+1)\rceil))/(Bh_0)\rfloor`$, $`p=\lfloor z/\ell\rfloor`$, $`q=z-p`$, $`m=h_0z`$. Then $`Bm=n-O_A(\ell^4)`$, $`p=\Theta_A(n/\ell^5)`$ and the prefactor of $`\log p`$ in (5) is $`D(1-O_A(1/\ell))`$. In particular

```math
 L=\log T_*\ge D\log n-5D\log\log n-O_A(D).                              \qquad (6)
```

I found no defect in these premises of (5). The count concerns sets of winners, which can intersect.

## Removing the cost of the wall itself

Substitute a fixed weak winner for each charged comparison without both strict signs. This is valid on $K$ by continuity. Keep all $h$ other comparisons, including those only feeding an unused branch. Each complete binary resolution gives a linear minorant of the negative support on $K$. The gap propagates through the selected slots with nonnegative coefficients, adding the local loss of choosing a losing slot. Hence attainment is equivalent to weak winners at all labels reached by positive coefficients under this resolution. This is determined by the ternary record, with ties allowed throughout. Each listed projected vertex has some resolution attaining on an open patch, by piecewise linearity and density. The minorant then agrees with that vertex as a linear functional on $W$. Consequently the record at a boundary point determines the full trace.

Let $N$ count the full-dimensional ternary records in $U$. One record describes a convex region by substitution. Two distinct such records have opposite strict signs somewhere. Otherwise substitute common weak choices. A comparison vanishing on an open patch then vanishes identically as a substituted linear form on $W$, so every tie and every strict sign agrees. In particular $`N\le2^h`$.

Fix one compatible resolution on each open region. In $W$ impose just its $h$ weak substituted comparisons, omitting the target wall entirely. This gives a cone $P$ which may extend outside $K$. At every point of the region closure the ternary signs are precisely the active set and the chosen strict signs of this system, since the substitution is still valid there. Thus the number of traces from this closure is bounded by the number of faces of $P$. **We never count faces introduced by intersecting with the target wall.** The closures cover $K$ by density and finiteness.

Quotient by the lineality of $P$, preserving faces. In the resulting pointed cone of dimension at most $`D-1`$, section transversely away from the apex. The section has at most $h$ facets and dimension at most $`D-2`$. The zero cone contributes one. By [the section bound](../merged-fan/incidence.md#counting-the-pieces-of-a-cover), using [Seidel, 1995, pp. 115–116](https://graphics.stanford.edu/courses/cs268-16-fall/Notes/upper_bound_theorem.pdf#page=1), each record contributes at most

```math
 U_D(h)=1+2^D\sum_{l=0}^{\lfloor(D-2)/2\rfloor}\binom hl,\qquad
 \log U_D(h)\le \tfrac D2\log(1+h/D)+O(D).
```

This bound allows dependent and redundant rows. The [bounded biclique estimate](../merged-fan/reversals.md#why-ties-cannot-explain-the-separation) of [Alon, Theorem 1.1(ii) and Proposition 1.2](https://web.math.princeton.edu/~nalon/PDFS/gp.pdf#page=2) now gives

```math
 L-\log U_D(h)\le\log N\le
 \log\left(\sum_{l=0}^j2^l\binom hl\right)
 \le 1+j\log(2\mathrm e h/j) .                                           \qquad (7)
```

Use zero for the product at $`j=0`$. Indeed the entrywise polynomial $`\prod_{l=1}^j(1-s/l)`$ of the opposition counts gives the identity. For each subset of $l$ labels the corresponding product of opposition indicators has rank at most $`2^l`$ by listing orientations. This reasoning never awards a separation for a change between a tie and a strict sign.

## Rates

* From $`N\le2^h`$, either $`h\ge D\log n`$ or the section cost is $`O(D\log\log n)`$. This recovers the supervisor’s **union** bound $`h\ge D\log n-O_A(D\log\log n)`$ for every fixed $A$.
* If $`G=O(D\log n)`$, (7) gives $`j=\Omega(D\log n)`$. At $`G=(1+o(1))D\log n`$ if attainable, $`j=(1-o(1))G`$ by [Alon, Grytczuk, Kisielewicz and Przesławski, v4, Corollary 1](https://arxiv.org/pdf/2212.05133v4#page=2), using the two half intervals and the whole interval for ties. More generally for $`G=n^{2+o(1)}`$, (7) gives $`j=\Omega(D\log n/\log(2+G/(D\log n)))`$ by substitution of a small constant times this quantity on the right.
* At fixed $`2\lt A\lt3`$ with $`h\le n^A`$ the lower side of (7) is at least $`((3-A)/2)D\log n-O_A(D\log\log n)`$. Thus $`j\ge((3-A)/(2(A-2))-o(1))D`$, by testing constant multiples of $D$ in its increasing upper side with $h$ replaced by $`n^A`$. Budgets $`G\le n^2`$ are already excluded by the union bound.
* With $`h\le n^3/(\log n)^K`$ for fixed $`K\gt10`$ and polynomial $G$, (6) and (7) still force $`j=\Omega_K(D\log\log n/\log n)`$ asymptotically. For $`h\asymp n^3`$ the displayed section allowance absorbs the leading trace count. The [pair-average control](control.md) attains that leading count in a single closure.
* In every polynomial budget there is separately a bound $`j=\Omega_A(D/\log n)`$ from the [supervisor’s separated locations](../../reports/2026-12-30-065327-separated-locations.md) at `31df2766e923f1da56f984eebdd359cd444ee1bf`. Repeat its base construction in $`C_{n-2}`$ here. Its selector, list and marked auxiliary exposures extend by height zero on the two endpoints, and its final menu bound is zero on the base or lower. A listed representative winning any further refinement exists by the closure argument above. Its two-point test therefore supplies the same $`2^{\Omega(D)}`$ distinct base locations on our list. Distinct listed projections require different full records, so apply the upper side of (7). This last rate uses the additional location argument as an author premise.

The [antipodal argument](antipodes.md) uses different prices and a shifted rank input to avoid this loss. All bounds are per edge. No comparison counts from different pairs, edges or restrictions were added.
