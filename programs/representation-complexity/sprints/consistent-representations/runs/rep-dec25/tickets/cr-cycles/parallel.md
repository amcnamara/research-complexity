# Blocks with unbounded cycle rank

DEPEND · `cr-cycles`. Hand proof extending [the block estimates](blocks.md) at `c354c4eebda2b05c6b87cdcb204f75b469b747c3`. Use the same marks, reference, costs and error as in that note.

## Result

In each block start with a connected simple graph $S$ of cycle rank at most $k$. Replace **each** edge by any positive number of paths with the given endpoints, using fresh, disjoint interiors. Call one such collection a bundle and the vertices of $S$ hubs. The result should be a simple graph. All paths may have different lengths, marks and finite nonnegative couplings. Use a uniform bound $k$ over all blocks. The number of blocks, hubs, paths, marks and even the **cycle rank in a single block** may all grow without bound.

Then for the true Edwards–Sokal bond law $`\phi`$,

```math
 \mathrm{Var}_\phi F\le C_k R,\qquad W_\phi(M)\le C'_k R,\qquad R=\mathbb E_\phi F. \qquad (8)
```

Here $F$ counts odd marked clusters and $W$ is the minimum price of pairs and singletons with prescribed incidence parities. In particular [the cost and entropy formula (1)](blocks.md#claim) holds. This includes a ring of any size with arbitrarily many parallel routes at every step, and a block with any fixed bound on the number of vertices of degree above two. For the latter, suppress degree-two vertices and merge parallel edges. On a cycle retain two hubs.

Retain the parent vertex of each block as a hub. If interior to a path, split that path there and keep the old bundle only if another path remains. This raises the rank bound by at most one. Below write $`r=k+1`$ and work on a single block. Marks at its vertices are fixed, as in the two local arguments of [block accounting](blocks.md#bond-law-and-block-accounting).

## Factoring the true law

As in (3), let $`\pi`$ be the product law with probabilities $`t_e=\tanh J_e`$ and $`q_e=1-t_e`$. A path $P$ is intact when all its edges open. Write $`I_P`$ for this bit. Put $`D_g=\max_{P\in g} I_P`$ for each bundle $g$ and consider $D$ as an edge set in $S$. The open cycle rank is exactly

```math
 b_S(D)+\sum_g\left(\sum_{P\in g}I_P-D_g\right). \qquad (9)
```

Broken paths contribute only trees, and each additional intact path beyond the first in a bundle contributes one cycle. Take independent bundle laws $`\nu_g`$ proportional to $`\pi_g 2^{\sum_{P\in g} I_P-D_g}`$. The actual law is their product $`\nu`$ reweighted by $`2^{b_S(D)}`$. Within a bundle use independent path laws proportional to $`\pi_P 2^{I_P}`$, then reweight the bundle by $`2^{-D_g}`$. If the density oscillation (maximum divided by minimum) is at most $a$, an estimate $`\mathrm{Var}(X)\le c\mathbb E Z`$ with $`Z\ge0`$ transfers at cost $a$ by measuring variance around the old mean.

Given **all** edges outside $P$, its conditional law is $`\pi_P`$ if its endpoints are separated outside. Otherwise only the weight of the intact state doubles before normalization. Thus any event requiring a break has probability between half its product probability and its product probability.

## Variance within one block

Let $`U_P`$ count odd open segments strictly inside $P$, touching neither endpoint. Under $`\pi_P`$,

```math
 \mathrm{Var}(U_P)\le 8\mathbb E U_P.
```

Condition on the other edges and switch one edge. Opening it merges two segments and changes the count by at most two. A change requires at least one of the segments **before** merger to be odd and internal. If neither was, then the merged segment is either even or touches an endpoint. Charge the conditional variance to four times the probability of closure with such an incident odd segment. Each internal odd segment has only two boundary edges. Sum by Efron–Stein. Consequently for $`U_g=\sum_{P\in g}U_P`$, first changing each path law, then summing independent path variances, then reweighting within the bundle gives

```math
 \mathrm{Var}_{\nu_g} U_g\le 32\mathbb E_{\nu_g} U_g. \qquad (10)
```

Under $`\nu`$, condition on all other bundles. Apart from a fixed outside contribution, $`F=U_g+H_g`$ where $`H_g`$ counts odd components meeting the two endpoints. Let $d$ be the parity of all marks in the exterior endpoint components (count their union once) together with all marks internal to $g$. Let $`B_g`$ indicate that the endpoints are in distinct **odd** components after the draw. If $`U_g=0`$ then $`H_g=d`$ except possibly on $`B_g=1`$. In every case $`0\le H_g\le2`$. Hence

```math
 (H_g-d)^2\le 4(U_g+B_g),\qquad
 \mathrm{Var}_{\nu_g}(U_g+H_g)\le72\mathbb E_{\nu_g} U_g+8\mathbb E_{\nu_g} B_g. \qquad (11)
```

Use twice the sum of variances and measure the second around $d$. This avoids charging an odd hub repeatedly for a change that only moves it.

As the parent vertex is a hub, $`\sum_g U_g\le F_B^\circ`$, the odd count away from the parent. Contract the components of $D$ in the simple skeleton, retaining parallel edges between distinct contracted vertices with their multiplicities. Its rank is at most $r$. As in [the block proof](blocks.md#variance-despite-dependence), the number of edges between distinct odd hub components satisfies $`\sum_g B_g\le (r+1)F_B^\circ`$. Apply Efron–Stein over bundles, then change density once by (9). This bounds the local variance by $`2^r(72+8(r+1))\mathbb E_\phi F_B^\circ`$. Summing the conditional variances over independent blocks proves the first part of (8) with this constant.


## Buying one join

Take an even marking on the block. Use the actual ambient block distances throughout. For each path split its edges into two classes by the parity of **interior** marks strictly before the edge in a fixed traversal. Write $`s_0,s_1`$ for the sums of $`q_e`$ in those classes, $`s=s_0+s_1`$, and $`s_*=\min(s_0,s_1)`$. Set $`z_P=\mathbb E_\phi U_P`$. We first pay all interior incidences. Endpoint incidences may be arbitrary.

### Paths with large failure mass

Suppose $`s\ge1/2`$. Denote a class having larger mass by $b$ and the other by $a$. For a temporary marking on this path alone, retain the interior marks, mark the left endpoint with bit $b$ and the right with $b$ xor the total interior parity. The temporary total is even. Write $`F_P`$ for its odd count in the path alone, and $`E_j`$ for at least one closed edge of class $j$. Then

```math
 F_P\le U_P+2{\bf1}_{E_a},\qquad U_P\ge {\bf1}_{E_a\cap E_b}.
```

Indeed, if only class $b$ has closures, both end segments are even. With both classes present, some consecutive closed edges have opposite classes, isolating an odd internal segment. Under $`\pi_P`$ the events are independent and $`\Pr(E_b)\ge 1-e^{-1/4}`$. The [forest join (14)](../cr-reuse/forest.md#one-low-variance-integer-statistic) costs at most $`3\mathbb E_{\pi_P} F_P`$. Its edge prices can only fall in the ambient law since the conditional chance of each closure is at most the product chance. As $`\mathbb E_{\pi_P} U_P\le 2 z_P`$, the cost is at most $`6(1+2/(1-e^{-1/4}))z_P`$.

### Paths with small failure mass

For $`s\lt1/2`$ select all edges in a class of mass $`s_*`$. This always gives the prescribed incidence parities internally. Let $`u_P`$ be the probability in the actual law that the endpoints are separated using edges outside $P$ only. The argument of [equation (7)](blocks.md#every-path-has-small-failure-mass) with the conditional path law gives

```math
 \text{price on }P\le 2s_*(s+u_P),\qquad z_P\ge s_0s_1/4. \qquad (12)
```

A selected edge can have disconnected ends only if closed and either another path edge is closed or there is no outside connection. For the second bound require exactly two opposite-class closures. The other opening probabilities have product at least one half, and conditioning on the exterior loses at most another factor two.

Distinguish one minimum-$s$ path per bundle, breaking ties deterministically. For every other short path the outside separation probability is bounded by the failure probability of that distinguished path, at most $s$. So its price is at most $`4s_*s\le 8s_0s_1\le32 z_P`$. On each distinguished short path only the term $`2s_*u_P`$ still needs a bound, since $`2s_*s\le16 z_P`$.

### Assigning the remaining charges

For every **partition of hubs** by open connectivity contract each part in $S$ and discard loops. The resulting multigraph has rank at most $r$. Orient it by a deterministic rule of the partition alone with indegree at most $`r+1`$. For instance orient a fixed spanning tree away from its root and orient the at most $r$ extra edges arbitrarily. Each part is connected in $S$, as witnessed by $D$.

For a distinguished short path $P$ let $`A_P`$ be the event that its endpoints end in different components and the head component of the corresponding edge is odd. Then

```math
 \Pr_\phi(A_P)\ge s_*u_P/2,\qquad
 \sum_P {\bf1}_{A_P}\le(r+1)F. \qquad (13)
```

To prove the first inequality, fix the exterior of $P$ with endpoints separated. With exactly one closure, the hub partition and hence the chosen head stay fixed regardless of the position of that closure. Moving the closure across an odd number of interior marks toggles both endpoint parities. Thus if both classes have positive mass, one entire class makes the head odd. Its single-closure outcomes have conditional probability at least $`s_*/2`$ by the product law on this exterior. If a class is empty the bound is trivial. The second inequality holds pointwise because there is at most one distinguished path per edge and the indegree is bounded. This use of a random partition only proves an inequality for **fixed** incidences.

### Residual marks on hubs

Write $`R_B=\mathbb E_\phi F`$ on this local instance. The price so far is at most $`L_r R_B`$ where one may take $`L_r=6(1+2/(1-e^{-1/4}))+32+4(r+1)`$, since $`\sum_P z_P\le R_B`$. Toggle the incidences already bought. Each pair can change the odd count by at most two when separated, each singleton by at most one. The remaining marks lie on hubs and have expected odd count at most $`(1+L_r)R_B`$. Their total parity need not be even because singletons were allowed.

By (9) the hub connectivity is exactly that of a ferromagnetic bond law on $S$, with product parameters $`t'_g=\Pr_{\nu_g}(D_g=1)`$ before the final rank tilt. These are in $`[0,1)`$. Equivalently the bundle odds satisfy

```math
 \frac{2 t'_g}{1-t'_g}
 =\prod_{P\in g}\frac{1+\tau_P}{1-\tau_P}-1,\qquad
 \tau_P=\prod_{e\in P} t_e.
```

This follows by summing the independent intact-path weights and halving the weight of a nonempty intact set. Apply [the full bounded-rank join estimate (2)](blocks.md#two-sufficient-estimates) on $S$ for arbitrary hub markings. It uses exactly the desired hub distances. This finishes the local upper bound with a constant depending only on $r$. Combine across blocks by [equation (5)](blocks.md#combining-joins-without-paying-for-depth). This proves (8).

## Computing the expected count

Given this decomposition, $R$ still takes linear arithmetic work at fixed $k$. In [the path scan](blocks.md#computing-the-source-statistic), a path returns its connection bit, the parity contributed at each end and the weighted sum of finished odd counts for each state. When connected, store the combined parity at the left and zero at the right. Within a bundle multiply each intact weight and its weighted count by two. Fold paths in parallel using OR for connectivity and xor of the returned parities at the two ends, combining those parities when connected. Halve mass and weighted count on connected outcomes of the completed bundle. These are the unnormalized bundle tables in (9).

Scan each chain of degree-two hubs in the bounded-rank skeleton using these tables as edges. When joining two tables in series, include the shared hub bit once. A component finishes there just when both incident tables are disconnected. Add its parity to the finished count. In all combinations of independent states use $`(p,a),(q,b)\mapsto(pq,aq+pb+c p q)`$ for masses and weighted counts with new charge $c$. Enumerate the bounded core as before, apply the final open rank weight and normalize. Keep the parent hub in the core. A skeleton of a single edge needs only its bundle table. A skeleton with more vertices has no articulation because an articulation would also separate the original block. This covers all cases.

Growing rank in the **simple skeleton** is still open here. Both the final density comparison in the variance step and the residual join invoke a bound there. The estimates do not impose a restriction on the proposal graphs.
