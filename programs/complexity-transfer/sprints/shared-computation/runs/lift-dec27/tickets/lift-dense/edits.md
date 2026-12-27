# Weighted cycle bounds and the cost of changing the host

Let $`R(H)`$ be the largest binary matching deficit over all bipartite multigraph minors and $`f(H)`$ the fractional edge-disjoint cycle packing number as in [the exact comparison](packing.md). In the [full affine model](subspace.md), for **every** simple cubic host, without a lower bound on girth,

```math
n\log_2 M\le C_\rho\big(R(H)+f(H)\big). \qquad (1)
```

In particular suppose we change a cubic host $H$ to another simple cubic graph $`H'`$ on the same vertex set by deleting $k$ edges and adding $k$ edges, with no restrictions on the intermediate graphs. For every expanding source represented on $`H'`$,

```math
n\log_2 M\le C_\rho\big(R(H)+f(H)+2k\big). \qquad (2)
```

The new selectors, affine slots, charges and decoder may be redesigned in full. For the [uniform cubic host](probability.md), with all the same options for conditioning, except with probability at most $`2^{-\Omega(N)}`$ one has **simultaneously** for all $k$ and all such changes

```math
n\log_2 M=O_\rho(N/\log N+k). \qquad (3)
```

Here $k$ counts added physical edges. There is no bound on the number of cell coefficients.

At fixed $M$ and fixed $`g\ge3`$ the linear cost above the typical threshold is necessary and sufficient on typical expanding hosts of girth at least $g$, with expansion allowed to decrease to a smaller absolute constant. We give the construction below. This is a cost for modifying a host while preserving its order.

## Subdivision with nonuniform lengths

Take nonnegative edge lengths $`w_e`$ of sum $`f(H)`$ meeting every cycle with total length at least one, by the fractional packing dual. Let $`L=\lfloor\log_2 N\rfloor`$. For $`L\ge3`$ replace each edge by a path with $`1+\lfloor Lw_e\rfloor`$ edges, yielding a subcubic graph $J$ with

```math
N\le |E(J)|\le N+Lf(H),\qquad \mathrm{girth}(J)\ge L.
```

Copy selectors and slots along paths and give the new vertices charge zero. Every new vertex has defect identically zero, so extend the decoder arbitrarily there. At original vertices the defects have not changed. By [subdivision invariance](packing.md#deleting-a-vertex), $`b(J)=R(J)=R(H)`$.

Use [the proof counting all row bits](alphabet.md) on $J$ at scale $L$. To check the degree hypotheses, the triple bound and $`M\le N`$ hold on the original graph. In the nontrivial case $`|E(J)|\lt nL\log_2 M`$ we have $`n\gt 2^L/(L\log_2 N)`$, sufficient for the walk estimate. The two-row cancellation on forests and the anchor construction need only maximum degree three. At an internal point of the projected shortest path the retained degree is still exactly two, as a positive even degree at most three. A missing forward edge in the tape proof can be treated as permanently disabled. The mark accounting also uses only the upper degree bound. Thus degree-two subdivision vertices cost no extra term, and we obtain

```math
n\log_2 M=O_\rho\big(N/L+f(H)+R(H)\big).
```

Every cubic host has $`R(H)=\Omega(N/\log N)`$ by the [disjoint cycle estimate](minor.md#scale-and-a-nonlinear-consequence). This absorbs the first term. Bounded $N$ uses the triple bound and existence of a cycle. This proves (1).

Both quantities in (1) are nonincreasing on edge deletion. Adding one edge can increase $f$ by at most one since the weight on cycles through that edge is at most one. It can increase $R$ by at most one by the [typed product formulation](packing.md#a-description-on-the-original-graph). Quotient the first space by the span of that edge's first factor, killing the product and losing at most one marked dimension, exactly as for vertex deletion. This proves (2). Finally $`f(H)\le N/l+t_l(H)`$ for every $`l\ge3`$ by using length one on a set meeting all shorter cycles and adding $`1/l`$ on all edges. Take $`l=\lfloor(\log_2 N)/2\rfloor`$ in the [two tail estimates](probability.md#combining-the-exceptions) to get (3).

## Changing any expanding host locally

Suppose $H$ has $v$ vertices, expansion at least $`0\lt h\le1`$, and girth at least $`g\ge3`$. For every simple connected cubic source with $n$ edges and $`M\ge3`$ there is an absolute $c\gt0$ such that

```math
n M^3 g+g2^g\le c h^2 v
```

suffices to obtain a new host on the **same** vertices, of girth exactly $g$ and expansion at least $`h^2/50`$, admitting a literal reduction from the source. The number of replaced edges satisfies

```math
k=O\left((nM^3g+g2^g)/h^2\right). \qquad (4)
```

We include details because adding a separate disconnected copy would lose expansion. The source expansion assumption is unnecessary for this direction.

### The part to insert

Use [the cubic router](https://github.com/amcnamara/research-complexity/blob/bc2b95e7119189ad007626894671eda163fd2f95/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-literal/sharp.md#a-cubic-router-for-any-source) and replace each edge by a path of length $g$, making one path longer by $`g+8`$ to insert the permanent chord from [the port construction](expansion.md#preparing-the-graph). The resulting graph has $`s=O(nM^3g)`$ vertices, $p$ ports of degree two and other vertices of degree three. Its girth is exactly $g$. Each degree-three vertex has a private adjacent port. Every port needs one external edge. The sole task inside this graph is realized by copying along paths and using the value zero on the chord.

### An expanding remainder

Take a connected set of $`d=\lceil100(s+g2^g)/h\rceil`$ vertices of the original host, possible by growing a spanning tree. The size assumption with small enough $c$ gives $`d\le hv/100`$. Remove the set and repeatedly prune any nonempty shore of at most half the current order with boundary below $`h/4`$ times its order in the remaining graph. Let $W$ be everything removed, $`w=|W|`$ and $U$ its complement. At every step the original boundary of the removed set is at most $`3d+hw/4`$. If first reaching half the original order then $`w\le3v/4`$ and this upper bound is below $`hv/4`$, contrary to expansion. Thus $`w\lt v/2`$ and $`w\le4d/h`$. The retained graph on $U$ is connected with expansion at least $`h/4`$.

Keep all edges inside $U$. The number $B$ of free incidences there satisfies

```math
hw\le B\le3w-2(d-1),
```

by expansion and the initial connected set. Delete all edges touching $W$, costing at most $`3w`$ deletions. Use $s$ vertices of $W$ for the inserted router with chord. We must fill the other $`r=w-s`$ vertices with a graph contributing exactly $`a=B-p`$ free incidences. We have

```math
hw/2\le a\le3r,\qquad a\equiv r\pmod 2,\qquad r\ge 32g2^g.
```

Indeed $`hw\ge100(s+g2^g)`$, $`2(d-1)\ge3s`$, and $`3w-B`$ and $`3s-p`$ are even.

### Filling the remaining vertices

If $`a\ge r`$, use $`(3r-a)/2`$ edges of a cycle on the $r$ vertices. Each vertex has at least one free incidence. Otherwise take the whole cycle and choose $a$ vertices on it with one free incidence each. The other $`r-a`$ vertices must receive an internal matching.

* When $`r-a\ge32\cdot2^g`$, space the $a$ free vertices with successive distances at most $`\lceil r/a\rceil`$. Pair the others greedily at distance at least $g$. If stuck, fewer than $`3\cdot 2^g`$ unmatched vertices remain in a single ball. There are more than $`6\cdot2^g`$ matched edges. For two unmatched vertices choose a matched edge with both ends outside their radius-$`g-1`$ balls and switch, as in [the matching completion](networks.md#cubic-completion).
* When $`r-a\lt32\cdot 2^g`$, put those $`r-a`$ vertices at mutual cyclic distances at least $g$, possible by the bound on $r$. Pair them arbitrarily. A cycle using a matching edge must use a segment of the original cycle between two distinct matched vertices, already of length at least $g$.

Thus the filler has girth at least $g$. It can be partitioned into connected sets of size at most $`D=\lceil2/h\rceil`$, each with a free incidence. Use singletons in the first case. In the cycle constructions use intervals from one free vertex up to but excluding the next, since $`r/a\le2/h`$ and the second spacing rule gives intervals of length at most two. The inserted router also has such a partition by its private ports.

### Joining and checking expansion

Pair the $B$ free incidences in $U$ to the $B$ in $W$, choosing only pairs whose vertices are currently at distance at least $g$. At a stall, fixing one available vertex on either side puts all available vertices on the other side in its ball of radius $`g-1`$. At most $`9\cdot2^g`$ pairs remain to be made. For an available $`x\in U`$ and $`y\in W`$, select an existing cross edge $`ab`$, $`a\in U`$, with both ends outside the two balls about $x,y$. At most $`18\cdot2^g`$ cross edges meet those balls and $`B\ge100g2^g`$. Delete that edge and insert $`xb,ay`$. A short cycle using one new edge would violate the distance condition. One using both requires crossed short paths or a short alternate path between $a,b$, impossible since that edge was present before deletion. This increases the number of cross edges by one, preserving simplicity and girth.

The resulting graph is simple cubic, with the permanent cycle of length $g$. Map every group of the partition of $W$ to the endpoint in $U$ of one of its attachments, and every vertex in $U$ to itself. Each fiber has size at most $`1+3D`$. Take paths inside each group to its designated attachment and across that edge. An edge is used by at most $D$ such paths. For a cut of size $z$, at most $`Dz`$ vertices lie on a different side from their images. The smaller side within $U$ has size at most $`4z/h`$ by the retained expansion. The smaller side in the entire graph therefore has size at most

```math
Dz+(1+3D)4z/h\le 50z/h^2.
```

This proves expansion. Assign zero to every edge outside the router, including the retained edges, and zero charge to every vertex outside it. Adjust to any given odd host charges by fixed public flips of both slots along paths. All defects and the fixed decoding guarantee are preserved. The number of added edges equals the number deleted because the two graphs are cubic on the same vertices. This proves (4).

## Scope of the edit threshold

For example, fix $`M,g,\rho,h`$ with $`h=10^{-5}`$. Take the uniform simple labeled cubic host conditioned on expansion at least $h$ and girth at least $g$. Outside the exception in (3), every expanding source with $`C_\rho N/\log N\le n\le c_{M,g,h}N`$ requires $`\Omega_\rho(n\log M)`$ replacements to admit a dense affine reduction. Choose the first constant large enough and the second small enough. The construction uses $`O_{M,g,h}(n)`$ replacements and retains expansion at least $`h^2/50`$ and exact girth $g$. These are bounds on the minimum number of edges changed to allow a reduction. They neither require nor assert that an original protocol continues to work after the changes. The proofs here are hand arguments. The dependence on growing $M$ or $g$ in the construction need not be optimal.
