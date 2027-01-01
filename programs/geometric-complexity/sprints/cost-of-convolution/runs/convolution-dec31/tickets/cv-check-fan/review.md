# Independent check of Boolean labels on a polytopal refinement

**Confirmed.** For each full-dimensional compact real polytope $P$ of dimension $`d\ge1`$ with $F$ complete flags of nonempty faces, the pinned argument gives a full-dimensional polytope in the same space whose normal fan $`\Delta`$ refines that of $P$. A single map on all its closed cones, including zero, satisfies

```math
 S\subseteq T\quad\Longleftrightarrow\quad L(S)\subseteq L(T),
 \qquad L(S)\subseteq[m],\qquad m\le A\bigl(d\log_2(d+1)+\log_2 F\bigr)
```

for an absolute $A$. The bound counts Boolean coordinates only. It places no bound on the number of new cones or the cost of realizing labels by tight inequalities.

This CHECK concerns [cv-fan-order](https://github.com/amcnamara/research-complexity/blob/ea797bce1c1bb363a442d403aa1788f7aaf92a90/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/results/cv-fan-order.json) at `ea797bce1c1bb363a442d403aa1788f7aaf92a90` only. My statement-only freeze discloses both earlier reviews, including prior exposure to flags and incidence counting. I had not seen this proof or a verdict on it.

## First adverse test

Consider the $`(d-2)`$-fold pyramid over an $N$-gon, $`d\ge2`$. Including the empty face, a face is specified by a polygon face and a subset of the apices. Interleaving the three polygon steps with the ordered apex insertions gives

```math
 F=2N\binom{d+1}{3}(d-2)!=N(d+1)!/3.
```

At each of $`d-1`$ ranks, a polygon vertex together with a fixed number of apices already gives at least $N$ choices. Separate name blocks for these ranks would cost at least $`(d-1)\log_2 N`$ bits. At $`N=2^{d^2}`$ this cost grows cubically in $d$ while the claimed budget grows quadratically.

The saving in [the height argument](https://github.com/amcnamara/research-complexity/blob/ea797bce1c1bb363a442d403aa1788f7aaf92a90/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/order.md#L48-L76) can be checked directly here. A fixed polygon vertex with $s$ fixed apices lies on $`(s+1)!(d-s)!`$ flags. Below it one orders the first polygon step and these apices. Above it one chooses an incident edge and interleaves the two remaining polygon steps with all remaining apices. Once this face appears, the remaining flag count is independent of $N$. The proof must account for the drop once, even when a shorter subflag omits the first occurrence of that choice.

## The refinement is polytopal

I checked [the perturbations](https://github.com/amcnamara/research-complexity/blob/ea797bce1c1bb363a442d403aa1788f7aaf92a90/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/order.md#L78-L102) with outward normals and maximization. Start with the convex support function of $P$. Choose a nonzero vector $v$ in the relative interior of a nonzero old cone. Use zero correction on maximal cones missing $v$. On each containing maximal cone $C$ the stellar correction is

```math
 -\max\{\lambda\ge0:u-\lambda v\in C\}
 =\max_{b(v)\gt0}\frac{-b(u)}{b(v)}
```

using inward facet forms $`b\ge0`$ for $C$. Pointedness guarantees a positive denominator somewhere. The active facet is reached at the largest feasible subtraction, so its linear region is the cone from $v$ over that facet. The distinct normalized forms give strict bends along their internal walls.

For a common face $G$ and $`u\in G`$, a positive feasible subtraction writes $u$ as the sum of two elements of $C$. Both must lie in $G$. Thus subtraction is intrinsic to $G$ when $`v\in G`$ and impossible otherwise. This proves agreement with the adjoining correction, including a zero correction. In particular, at the apex of a square pyramid the four-sided normal cone is first coned over its four boundary facets without changing their neighbors. The subsequent subdivisions of its two-dimensional faces split the shared faces identically on both sides.

Old wall bends stay positive for a sufficiently small positive multiple of the correction since there are finitely many wall pieces. Processing the original cones in decreasing dimension leaves each proper face intact until its own subdivision. Recursing on those boundaries gives the simplicial flag fan $K$. Reversing the face flags of $P$ and omitting the zero normal cone gives its $F$ chambers. Each ray is colored by the dimension of its original cone, with each color appearing once per chamber.

Choose one generator per ray. On common faces the color coefficients agree, with absent colors set to zero. In each chamber sort the coefficients as $`t_1\ge\cdots\ge t_d\ge0`$ and put $`t_{d+1}=0`$. For the integer $M$ below, cut on $`t_{i+1}=2^{-j}t_i`$ for $`1\le i\lt d`$ and $`1\le j\le M`$. These are homogeneous cuts even when both entries vanish. The sorted values agree on every tie and shared face. Hence the cuts give the same subdivision there. Intersections across chambers are faces because the common old face restricts to faces of both subdivisions.

Inside a chamber the decreasing weighted sum $`\sum_i(d+1-i)t_i`$ is the maximum over permutations, bending strictly across order walls. Inside each fixed order, the sum of absolute values of $`t_{i+1}-2^{-j}t_i`$ bends strictly at the new cuts. First scale the latter to preserve all order bends. Then scale the combined perturbation to preserve the old bends of $K$. Continuity and positive bends on transverse segments give global convexity. The resulting homogeneous function is the support of the hull of its gradients. A larger linearity domain would cross a strict wall, so the maximal cones and all their faces are exactly those prescribed. The hull is full dimensional since otherwise its normal cones would contain a common line, whereas the refined cones are pointed.

## One choice of letters for all faces

For a face $B$ of $K$ viewed as a set of rays let $`f(B)`$ count chambers containing it. Put

```math
 q=8(d+1+\lceil\log_2 F\rceil),\quad
 h(B)=|B|+\left\lceil\log_q(F/f(B))\right\rceil,\quad
 H=d+\lceil\log_q F\rceil,\quad M=2dH+1.
```

The empty face has height zero. Height increases by at least the number of added rays and reaches $H$ on chambers. In particular $`2H+1\le q`$. The height increments telescope even along a subchain missing many ranks.

The separation test compares two weakly increasing sequences of faces between a common prefix $B$ and respective endpoints $X,Y$ of equal height $`h(B)+\ell`$. They must differ at each of the $`2\ell`$ positions immediately after $`2h(B)`$. The claim needs strictly more than $`\ell`$ letter disagreements. I checked the probability and the dependence count together.

* Independent uniform letters indexed by face and position, from $`q^{16}`$ possibilities, give failure probability at most $`4^\ell q^{-16\ell}\le q^{-15\ell}`$. Repeated faces still use different position variables.
* At most $`\ell`$ rays are added. The ceilings give $`f(X)\ge f(B)q^{-\ell-1}`$. Counting endpoint incidences within chambers through $B$ thus gives at most $`(d+1)^\ell q^{\ell+1}\le q^{3\ell}`$ possible endpoints on either side. For a fixed endpoint the first appearances of the added rays, including absence, give at most $`(2\ell+1)^\ell\le q^\ell`$ sequences.
* For a fixed letter variable choose its side and recover $B$ by deleting at most $`\ell`$ rays in at most $`(d+1)^\ell`$ ways. The height of $B$ fixes the position window. Both endpoint and sequence counts then give at most $`2q^{9\ell}\le q^{10\ell}`$ events of this length using the variable.
* With event weights $`q^{-12\ell}`$, the incident weight per variable is at most $`1/(q^2-1)`$. There are at most $`4\ell`$ variables per event. The product of the complementary neighbor weights is at least $`\exp(-8\ell/(q^2-1))\ge q^{-\ell}`$. Multiplying by the event weight still dominates the failure probability. For the conditioning argument, the variables of a given event are disjoint from the entire union of its nonneighbors' variables, even when those nonneighbors depend on one another.

Thus one fixed assignment works for every comparison. It requires no per-cone randomness.

## Order, ratios and heights

**External premise.** I used the [sorting input stated in the pin](https://github.com/amcnamara/research-complexity/blob/ea797bce1c1bb363a442d403aa1788f7aaf92a90/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/verification.md#L42) for $`d+1`$ items, namely the AKS bound of $`O(d\log_2(d+1))`$ comparators. I did not independently audit that external theorem. The Goemans implication used here can be checked by counting two inequalities per comparator. For a comparator with ascending outputs $`u,v`$ and inputs $`x,y`$ the sum is preserved and the two inequalities are $`u\le x`$ and $`u\le y`$. With the final output fixed to the sorted permutation, each predecessor pair is a convex combination of its successor pair and the swap. Hence every feasible input lies in the permutation hull. Actual sorts admit every permutation, giving equality by convexity.

For each normal cone of this permutahedron, mark the rows tight throughout the preimage of its maximizing face. They recover that preimage. At a point simultaneously slack in all other rows, obtained by averaging, a short displacement away from any feasible point satisfying the marked equalities remains feasible. A strictly worse point would improve the maximum by such a displacement. Therefore row inclusion reverses face inclusion and agrees with normal cone inclusion. By rearrangement these cones are the weak orders. Subtracting the dummy coordinate when it is minimal removes the common translation direction and retains all ties with zero.

Read weak order, adjacent ratio cells and strict gaps at a relative interior point. For each adjacent rank, name the endpoints of the subdivided ratio interval using alternating disjoint blocks, with incomparable nonempty names within each block. A closed elementary interval contains one endpoint of each parity, so its union label contains exactly those two endpoint names. On passage to a face, an interval can specialize to an endpoint. A zero denominator gives the empty label, contained in every cell label. Thus inclusion of the order and ratio blocks is equivalent to inclusion of the color-coordinate patterns. In the reverse direction multiply the cell constraints by $`t_i`$. At a zero denominator both entries vanish and all the homogeneous constraints hold.

For every strict gap after rank $i$, including $d$, the block for $i$ records the height of the first $i$ rays by an incomparable nonempty name. With no gap that block is empty. The gap is a nonnegative linear function on the cone in a fixed order. If positive anywhere on it, the gap is positive throughout the relative interior. Its prefix is fixed wherever the gap is positive. Thus this block also preserves inclusion, including when a subcone has fewer positive colors.

## Checking reflection by a missing ray

For a point of positive support $X$ in $K$, write $`A_i`$ for the first $i$ rays in decreasing order. At $`1\le k\le 2h(X)`$ the point uses the letter at position $k$ of the face

```math
 Z_k=\{v_i:t_i\ge 2^{-dk}t_{j(k)}\},\qquad
 j(k)=\min\{i:2h(A_i)\ge k\}.
```

Here $`v_i`$ is the ray of sorted rank $i$. Later positions are blank, as are all positions at zero. The first tied group reaching the height determines the anchor value independently of tie breaking. The threshold decreases as $k$ increases, so the selected faces are nested. Use incomparable nonempty names in disjoint position blocks. Taking the union over all points of a cone, with blanks contributing nothing, preserves inclusion. The danger is that several names in a union can cover a missing name.

If $`S\not\subseteq T`$, some extreme ray of $S$ is outside $T$ since $S$ is pointed and generated by its rays. By monotonicity it suffices to exclude inclusion of that ray's label in the label of $T$. Take a nonzero point $x$ on the missing ray. Suppose its ray label is included. Then the pattern blocks supply a point $`y\in T`$ with the same color coefficients. The points have $r$ positive colors, ordered consistently with one closed order chamber containing $T$. They use different supports $X,Y$ since the coordinates would otherwise identify them. The strict gap after $r$ at $y$ and the gap label give $`h(X)=h(Y)=h`$, even if other points of $T$ use additional colors.

Let $a$ be the length of their common initial ray list $B$. Write $`p=h(B)`$ and $`\ell=h-p\ge r-a`$. For $`2p\lt k\le2h`$ both anchors are past $a$. Each selected face therefore contains its own ray at rank $`a+1`$. These rays have the same color and are different, so neither occurs in the other support. Separation gives more than $`\ell`$ different letters across this window.

I checked [the possible masking by other points of the larger cone](https://github.com/amcnamara/research-complexity/blob/ea797bce1c1bb363a442d403aa1788f7aaf92a90/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/order.md#L126-L136) as follows.

1. Use the same full ordered chamber for all of $T$. At a given position every nonblank point has the same first qualifying rank $`j(k)`$, between $`a+1`$ and $r$. All ranks through $a$ are included. If $`r\lt d`$ then $y$ has ratio zero after $r$ with positive denominator. Throughout $T$, $`t_{r+1}\le2^{-M}t_r`$. Since $`M\gt dk`$, ranks beyond $r$ cannot enter at a nonblank point.
2. A varying rank $i$ must exceed $`j(k)`$. No ratio on this path can lie throughout in the cell touching zero, since that would exclude $i$ outright. Starting with a positive anchor, the other cells keep every denominator positive. Adjacent base-two log losses each lie in a fixed interval of width at most one. For their sum between anchor and $i$, variation requires bounds satisfying

```math
 L_k\le dk\lt U_k,\qquad U_k-L_k\le d-1,\qquad U_k\lt d(k+1).
```

3. The weak inequality on the left includes equality at the cutoff. A later varying position for the same rank would use a suffix of the same nonnegative losses. Its upper bound could only decrease, contradicting the next threshold. Each rank can therefore vary at most once. The union of all varying positions has size at most $`r-a`$.

At a disagreement outside those positions, all nonblank points of $T$ carry just the name from $y$. It cannot contain the different name from $x$. This contradicts the assumed inclusion. Zero is contained in all cones and a nonzero ray has a strict final positive gap absent at zero. In dimension one $F=2$ and the two rays have height two. The four positions distinguish them without any adjacent ratios.

## Cost and verification limits

Allocating two bits per binary digit and setting exactly one gives incomparable names for an alphabet of size $`q^{16}`$ within $`O(\log q)`$ bits. There are $`2H`$ position blocks. Each of the $d$ ranks costs $`O(\log q)`$ additional bits for heights and ratios since $`M=2dH+1`$ and $`2H+1\le q`$. Including weak orders gives

```math
 O((H+d)\log_2 q)=O(d\log_2 q+\log_2 F)
 =O(d\log_2(d+1)+\log_2 F).
```

The last step uses $`d\log_2(1+(\log_2 F)/d)\le(\log_2 F)/\ln 2`$. All constants are independent of the original polytope and the size of the refinement.

I verified all five pin hashes. Replaying [Variation.lean](https://github.com/amcnamara/research-complexity/blob/ea797bce1c1bb363a442d403aa1788f7aaf92a90/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/Variation.lean) on Lean 4.19.0 with `--stdin --trust=0 -DwarningAsError=true` passed. The axiom reports for `narrow`, `unique` and `masked` listed only `propext`, `Classical.choice` and `Quot.sound`. They check the suffix and masking counts given the crossing hypotheses. I checked those geometric hypotheses, polytopality, the probabilistic argument and the cost by hand.

The pinned [mesh.py](https://github.com/amcnamara/research-complexity/blob/ea797bce1c1bb363a442d403aa1788f7aaf92a90/programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-fan-order/mesh.py) replay checked all 113,569 triangle and 201,601 square ordered cone pairs and 8,752 small loss boxes. The polygon tests use distinct face names and direct comparisons. They do not test probabilistic separation or the asymptotic weak-order cost. No other claim of the parent is covered.
