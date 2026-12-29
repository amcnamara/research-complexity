# A fixed-capacity test for the simultaneous lower bound

The outstanding case in [the tensor comparison](destinations.md) concerns sharing between many separate tests. In the proof for fields with ports, one possible way to remove the restriction on the number of tests would be to shrink the volume using only **bounded** local tables, without a later global permutation to collect variable-width wires. Such tables could be evaluated in parallel by the common table of [the projection test](restriction.md). Here is a local calculation for that approach. It both permits a strict saving on a class of stars and exhibits an obstruction to iteration. It is not a lower bound on general projections.

We use the six parties of [OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors*, 24 November 2026, two layouts and the packing step](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L134-L225) with several neighbours attached to the same moving site. The original estimate bounds the **sum** of squared widths and allows a subsequent rearrangement. We ask for an advance reservation on each edge after placement. All widths in the calculation are real normalized rates. All distances, including prices, can be pseudometrics.

## The local question

Fix $`r\gt 0`$ and positive weights $`w_j`$ for $`1\le j\le d`$, with sum $W$. The demands are $AB$ of width $r$ and $`CD_j`$ of width $`w_j`$. Each $j$ has its own auxiliary parties $`M_j,N_j`$. The first supply group is

```math
 U=\{AC\}\cup\bigcup_j\{AM_j,CM_j,D_jN_j\}.
```

Group $V$ interchanges $A,B$ and $`M_j,N_j`$. Keep $`A,B,D_j`$ in their respective fixed places. There are two placements. Choose **one** placement for the entire star.

* In placement $U$, move $C$ to $B$, put $`N_j`$ at $B$ and $`M_j`$ at $`D_j`$. Only group $U$ survives.
* In placement $V$, move $C$ to $A$, put $`M_j`$ at $A$ and $`N_j`$ at $`D_j`$. Only $V$ survives.

Let $P$ be a triangle price list $`X=AB,\ Y_j=AD_j,\ Z_j=BD_j`$ on the remaining sites. The entries are nonnegative, $`|Y_j-Z_j|\le X\le Y_j+Z_j`$ for every $j$. This is sufficient for extension to a pseudometric by shortest paths in the triangles. For a vector $c$ of nonnegative supply widths, write

```math
 U_P(c)=Xc_{AC}+\sum_j\big(Y_j c_{AM_j}+Z_j(c_{CM_j}+c_{D_jN_j})\big).
```

Use the reflected formula for $`V_P`$, reflecting the names and interchanging $Y,Z$. Write $`K(P)=aX+\sum_j(b_j Y_j+b'_j Z_j)`$ for nonnegative reserved capacities on the triangles. Test for a compact convex nonempty supply set $L$ satisfying both conditions below.

1. For every placement of the original parties in a $`\mathrm{CAT}(0)`$ space, with supply distance list $D$ and all other distances denoted by the two site names, require
```math
                    r AB+\sum_j w_j CD_j\le \max_{c\in L} D\cdot c .
```
2. For every $`c\in L`$ and every $P$, require
```math
                    \min(U_P(c),V_P(c))\le K(P).
```

The first condition uses ordinary distances. The second allows fractional placement of many copies. In fact, normalize prices by $`X+\sum_j w_j(Y_j+Z_j)=1`$. For fixed $c$, minimax on the interval of placement fractions and this compact convex price set gives a **single** fraction whose mixed cost is at most $K(P)$ for every price. By the path-flow linear program this is exactly fractional routability within the reservations. To see this, an edge toll on the triangles prices each demand at shortest-path distance, and its capacity cost can only decrease when replaced by these distances. Separation from the convex set of feasible edge loads plus the nonnegative orthant yields a nonnegative toll witnessing any failure. Conversely at fixed $P$, minimax over $L$ gives one fraction working simultaneously for all $c$ at that price.

**Claim.** Capacities of total $`a+\sum_j(b_j+b'_j)\lt r+W`$ are possible for the test if and only if **no subset of the $`w_j`$ has sum $W/2$**. In the possible case the first comparison can be made strict at every configuration of positive diameter.

## Why a balanced subset blocks this test

For any cut on the remaining sites take the zero-one cut distances as prices. The second condition gives a common fraction $p$ of placement $U$ at that price. Map each original party to the real line by averaging its two placed cut indicators with probabilities $p,1-p$. Each supply distance is at most the corresponding averaged price by the triangle inequality. The fixed parties have their original indicators, and $C$ lies between the indicators of $A$ and $B$. The first condition therefore bounds the demand of this line placement by $K(P)$.

A cut isolating $`D_j`$ gives $`b_j+b'_j\ge w_j`$. Now separate $A$ and $B$ and split the $`D_j`$ between the two sides with weight $W/2$ on each. The demand is $r+W/2$ independently of $p$. The same holds if the two halves of the neighbours switch sides while $A,B$ stay put. Add those two cut inequalities to get $`2a+\sum_j(b_j+b'_j)\ge 2r+W`$. Combining with the isolating cuts proves the required bound. This argument permits extra auxiliary sites with any two placements, provided the two demands' endpoint placement rules and the triangular reservations are unchanged.

## A coupled reservation in the unbalanced case

For each normalized price write

```math
            h=\sum_j w_j(Y_j-Z_j),\qquad p=\tfrac12+\tfrac14 h .
```

Then $`1/4\le p\le3/4`$. Let $R(P)$ be the supply price vector for $`pU_P+(1-p)V_P`$. Use as $L$ the intersection of $`c\ge0`$ with **all** the half-spaces $`R(P)\cdot c\le K(P)`$. The second condition follows immediately, and this set is compact by taking an all-positive price. Take baseline capacities $`a=r,\ b_j=b'_j=w_j/2`$. We will alter them slightly.

For a fixed supply distance list $D$ the maximum of $`D\cdot c`$ over $L$ equals the least cost of a nonnegative combination of the $R(P)$ dominating $D$ entrywise, charging $K(P)$ per unit. Indeed the cone of pairs $(R(P),K(P))$ generated by these prices, enlarged by downward slack in the first coordinate and upward slack in the second, is closed. A bounded cost bounds the total coefficient since each positive-capacity normalized price costs at least a positive constant. Compactness of the convex hull then gives closure. Separation at a smaller cost gives a nonnegative separating width vector. The cost coefficient in the separator must be nonzero since an all-positive supply price occurs. Normalizing that coefficient gives precisely a point of $L$.

Consider such a combination of total coefficient one, treating it as an expectation. Any other positive total reduces to this case by scaling distances as well. Write $`x=\mathbb E X`$, $`y_j=\mathbb E Y_j`$, $`z_j=\mathbb E Z_j`$. For any configuration dominated on the supply edges by $`\mathbb E R(P)`$,

```math
\begin{aligned}
 AB &\le AC+CB\le x,\\[0pt]
 CD_j &\le CM_j+M_jD_j
       \le\mathbb E[pZ_j+(1-p)Y_j].
\end{aligned}
```

The path through $`N_j`$ gives the same bound. Consequently

```math
 r AB+\sum_j w_j CD_j
 \le r x+\tfrac12\sum_jw_j(y_j+z_j)-\tfrac14\mathbb E h^2 .
```

Equality at the baseline cost forces $h=0$ on the support and $p=1/2$. It also forces equality in all the displayed paths. Suppose $`x\gt 0`$. Set $q=x/2$. The site $C$ is the midpoint of $A,B$. For one $j$, write $`u=y_j/2,\ t=z_j/2`$. The sites $`M_j,N_j`$ lie on the segment from $C$ to $`D_j`$ at distances $t,u$ from $C$, respectively. Moreover $`AM_j\le u`$ and $`BN_j\le t`$.

We show $`q=|u-t|`$. Assume $`t\le u`$ by reflection. Here $`u\gt 0`$ by the price triangle. Squared-distance convexity in a $`\mathrm{CAT}(0)`$ space, first at the midpoint $C$ and then at $`M_j`$ on $`CN_j`$, gives

```math
 2q^2+2t^2\le AM_j^2+BM_j^2
 \le u^2+(1-t/u)q^2+(t/u)t^2-t(u-t).
```

Multiplication by $u$ and collection gives $`(u+t)q^2\le(u+t)(u-t)^2`$. The reverse inequality follows from $`|y_j-z_j|\le x`$. Thus every $`y_j-z_j`$ equals either $x$ or $-x$. Since $`\sum_j w_j(y_j-z_j)=0`$, this would exhibit a balanced subset.

The same exclusion holds in the closure of the distance data. Indeed all relevant distances are bounded since the supply graph is connected and prices are normalized. In a converging sequence approaching equality one can take a convergent subsequence of the price averages, including $`\mathbb E h^2`$ and all the products in $R$. They belong to a compact finite-dimensional convex hull. On the metric side a point $B'$ almost attaining the triangle equality between $A',C'$ with limiting distances $`l_1,l_2`$ is arbitrarily close to the point of fraction $`l_1/(l_1+l_2)`$ on the segment from $A'$ to $C'$ when the sum is positive. This follows by applying squared-distance convexity to $B'$ at that fraction. When the sum is zero all three points coalesce in distance. Hence the midpoint and interpolation inequalities above pass to the limit.

Change the capacities to

```math
             a=r-\delta,\qquad b_j=b'_j=(1+\eta\delta)w_j/2,
             \qquad 0<\eta W<1 .
```

To cover small $x$ choose a cutoff $`\tau`$ with $`0\lt \tau\le1/4`$ and $`\tau\lt \eta(1-\tau)/2`$. The same compactness argument gives uniform slack on $`x\ge\tau`$. Take $`\delta\gt 0`$ sufficiently small. On $`x\le\tau`$ the new cost exceeds the baseline by $`\delta(\eta(1-x)/2-x)\gt 0`$. Thus every dominating combination has strictly greater cost than the demand for positive diameter. The total capacity is $`r+W-\delta(1-\eta W)`$. This proves the claim.

## What a single saving buys

Here is how the distance test enters [the fixed arity question](arity.md). This step is conditional on the spectral results of the cited preprint. Take positive rational demands in the unbalanced case, over the two-element field. Use the paper's result that spectral wire distances are realized in $`\mathrm{CAT}(0)`$ spaces and its [strict comparison argument for a fixed motif](https://github.com/openai/math/blob/main/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/compressor.tex#L60-L91). A wire of width $l$ is the tensor equating two $l$-bit strings.

By compactness select a finite list of **rational** supply vectors that preserves strict comparison on the spectrum. Indeed at each point choose a maximizing vector in $L$, approximate it coordinatewise from below, then take a finite subcover. Positive diameter follows from a spanning tree supplying a two-copy diagonal as in the cited argument. Write $B$ for any sufficiently divisible common denominator. For each spectral point the demand wire product scaled by $B$ is strictly below the direct sum of these scaled supply products. By the cited strict comparison lemma, for every $`l\ge1`$ the demand product scaled by $lB$ is a local restriction of a direct sum of a fixed number $`K_B`$ of copies of the $l$-th tensor power of that direct sum. Here $`K_B`$ can depend on $B$.

Expand as an ordinary sum. Every term uses local maps and a supply vector scaled by $lB$ whose normalized version lies in $L$ by convexity. With $f$ vectors, choosing the term takes at most $`\lceil\log_2 K_B+l\log_2 f\rceil`$ bits. By increasing $B$ and then $l$, this is as small a fraction of $lB$ as desired. Copying a term index to all participating sites costs only a fixed multiple of its bit length at fixed $d$.

Choose a rational placement fraction and rational flows for each such term, increasing the reservations slightly if necessary. Leave strict slack in the total. Take $R$ replicas of this local identity. For each term use its placement fraction on the occurrences of that term among the replicas, rounding the count down and choosing the first such occurrences in replica order. At most $`K_B f^l`$ roundings occur, a constant before choosing $R$. All supply lengths and all numbers of simple routes per term are fixed. Rounding the amount assigned to each route to integral bits, with the total for each demand preserved and bits kept in order, also costs only bounded additive capacity per term. Taking $R$ sufficiently large absorbs both costs. Each placed supply bit follows a path of ordinary equality constraints, with a unique internal completion. Unused capacities are pinned to zero. For each selector list, the assignments and local maps are now fixed, so one table at each site can implement that site's local contraction conditional on its copy of the selectors. All arities here are constants once the star and multiplicities are fixed. This explains the relevance of the coefficient independent of arity in the projection consequence.

This calculation charges the **local wires for these demands**. It allows the full factor at $C$ to move only when all its incidences, including replica alignment, respect that placement. An exterior or additional incident wire at a moving site would require separate accounting. It does not permit moving the same factor in two independent ways. For example, three equal incident weights pass the test, but replacing every spoke by two equal legs can leave the next site with a balanced subset. Even an unbalanced star of increasing degree has no uniform saving in the proof. Neither a global packing nor an iteration giving arbitrary constant savings has been obtained here.
