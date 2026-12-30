# Independent exposed faces can use the very same lift directions

WILD · [Recourse](../../../../../../OBLIGATIONS.md) · Author argument, 30 December 2026

**Claim.** There are matching faces with a linear size common addition, a positive lift of linear size and $L$ exposed products of faces in independent visible directions for which the **sum** of the least local mixed dimensions is of order $`D^{3/2}`$ in visible dimension $D$. This holds even after retaining arbitrary exponential size lists on each side of each block, choosing tied negative points and choosing preimages anew. Every inequality in the displayed lift is necessary for its projection. Replacing the lift by a smaller one defeats the test.

Use the [mixed differences](../joint-feature/span.md#the-observations) from `joint-feature` at `f0b628389aaa5d95232d1a7512f4f544e6dcdaf3`. For two lists take one point $q$ of the negative maximizing face per price, one common preimage of $x+q$ per cell, and the span of all alternating four-corner sums of these preimages. Denote its dimension by $g$. The preimages must serve **all** objectives. Minimize over the points and preimages in one supplied lift to get $`g_{\min}`$. Separate preprocessing, arbitrary dependence on the entire test, arbitrary joint scalar functions with fixed output vectors and unlimited real precision are allowed. No distribution or computational assumption enters.

## A family of matching faces

For $L,k\ge2$, take the join $P$ of $L$ disjoint $k$-cubes, written as

```math
\sum_s\lambda_s=1,\qquad 0\le x_{si}\le\lambda_s
\quad(s\in[L],\ i\in[k]).
```

The bounds imply $\lambda\ge0$. This is the convex hull of the points $(s,u)$ selecting $s$ with mass one and writing $`u\in\{0,1\}^k`$ there, by conditioning on $s$. These are precisely its vertices. Put $`X_i=\sum_s x_{si}`$, so $X=u$ at a vertex. Denote the second copy's variables by $\mu,y,Y$.

To realize $P$, take a directed acyclic source to sink graph with $L$ separate branches. Each has an entrance, $k$ consecutive binary choices and an exit. Subdivide the parallel choice arcs once with distinct new nodes. Add the return arc from sink to source and loops at all internal nodes. Use left and right copies of the nodes as rows and columns of an allowed-edge bipartite perfect matching graph. A permutation consists of the return cycle using one path and all unused loops, by acyclicity away from the return and loops. Each path gives one such matching. Its edge coordinates are the return one, entrance and exit masses $`\lambda_s`$, branch choice masses $`x_{si}`$ and $`\lambda_s-x_{si}`$ on the corresponding half arcs, and complements of node usage on the loops. These are affine in both directions since entrance and option-one arcs read back the displayed coordinates. Disallowing the other edges exposes a face even in the complete graph by giving them price $-1$ and the rest price zero. Independent factors use disjoint components. A segment uses a four-cycle.

Use disjoint visible coordinates, setting unused coordinates to zero in each summand,

```math
C=P,\qquad Q=P\times[0,1],\qquad R=C+Q=P\times P\times[0,1].
```

Write $t$ for the segment coordinate. Here $D=\dim R=2L(k+1)-1$ and $\dim C=L(k+1)-1$. The negative description uses $2kL+2$ inequalities. The product description of $R$ uses $4kL+2$. Affine coordinates on the faces suffice. A change back to the matching embedding only adds fixed translations and uses linear maps on directions.

For each $(r,v)$ in the second copy take a price with coefficient one on $`\mu_r`$, coefficients $`2v_j-1`$ on $`y_{rj}`$, zero elsewhere. Its negative face is exactly $(r,v)\times[0,1]$ and every vertex of $C$ ties. One can also expose block $s$ of $C$ by adding the price $`\lambda_s`$. Thus every diagonal product of blocks $s=r$ is exposed (use $`\lambda_s+\mu_s`$ with the segment free or subtract $t$ to expose its endpoint). The row prices selecting $v$ within that product can keep the entire first block tied. Alternatively one may add $`(2v_i-1)`$ on each $`x_{si}`$ to give a unique matching word $v$ in that block and force genuine losers. The same negative points work for either family. With the segment fixed the visible direction spaces of these products form a direct sum, since their variable bit coordinates have disjoint supports. The test works even with the extra segment tie on every row.

For arbitrary prices the support of a copy of $P$ with coefficients $`a_s,b_{si}`$ is

```math
\max_s\left(a_s+\sum_i\max(0,b_{si})\right).
```

Every maximizing branch contributes every maximizing word, including both choices at each zero, and their convex hull gives the whole maximizing face. The product uses all combinations of maximizers. One graph for the scalar difference can reuse the entire second term and cancel it, or omit it and use just $kL+L-1$ binary maxima for $C$. This counts each physical maximum once. It imposes no required internal tie decisions on other graphs.

## A lift with no inequality that can be dropped

Retain the two descriptions of $P$. For every $i,j\in[k]$ use eight nonnegative variables $`z_{ijabc}`$ indexed by $`a,b,c\in\{0,1\}`$, with the free equations

```math
\sum_{abc}z_{ijabc}=1,\qquad
\sum_{abc}a z_{ijabc}=X_i,\qquad
\sum_{abc}b z_{ijabc}=Y_j,\qquad
k^2t=\sum_{ijabc}c z_{ijabc}.
```

The last equation occurs once. Summing out $c$ gives the usual four-state form of the [McCormick bounds, equation (2)](https://arxiv.org/pdf/1702.04813v3#page=2). The [earlier matching control](../joint-feature/controls.md#a-sharp-control-using-independent-matching-components) used separate payloads. Here the same marginals serve many independent faces and a further visible coordinate makes each bound necessary. Give $t$ no other bounds. Nonnegativity implies $0\le t\le1$. Conversely independent binary variables with means $`X_i,Y_j,t`$ in each table supply all points, including fractional ones. The lift has $`m=4kL+8k^2`$ inequalities.

* If a bit bound is deleted, use equal branch masses and all bits halfway up their intervals other than the tested bit. Put it just outside its deleted bound. Since $L\ge2$, the aggregate still lies in the unit interval. Independent distributions lift this violation.
* If one nonnegativity constraint is deleted, in its table take mass $-\delta$ at its label and mass $1+\delta$ at the same $a,b$ and opposite $c$. Choose the two words consistent with these bits. In every other table use the forced bits and the same opposite $c$. For $\delta\gt0$ this violates exactly the corresponding visible segment bound.

Hence each inequality is indispensable even for projection. Each also occurs in an explicit nonnegative certificate of a visible bound. This is a deletion test, weaker than minimum possible size.

## The exact minimum after selection

For arbitrary nonempty lists of distinct first vertices and second labels let $U,V$ be their sets of aggregate words, ignoring repetitions. Then

```math
g_{\min}=(\dim\mathrm{aff}\,U)(\dim\mathrm{aff}\,V)
\ \ge\ \log_2|U|\log_2|V|. \qquad (1)
```

Indeed the two endpoint bits leave only one possible pair $a,b$ in each distribution. The fixed linear readout $`z_{ij110}+z_{ij111}`$ is always $`u_i v_j`$. Its mixed differences span exactly the tensor product of the two word difference spaces, even when the lift choices coordinate across every test. For the reverse choose $t=0$ throughout. Each surviving mass is then a product of a bit or its complement with the other bit or its complement. Its mixed difference is the same tensor entry up to sign. Visible coordinates have zero mixed difference. For the last inequality project a binary set of affine dimension $d$ onto $d$ coordinates injective on its affine hull, giving at most $`2^d`$ words.

A list of size $M$ has at least $M/L$ distinct words. For polynomial $L$ and fixed $\alpha\gt0$, lists of size at least $`2^{\alpha k}`$ on both sides, even chosen globally after seeing the pair and lift, force $`\Omega_\alpha(k^2)`$. Locally within any block there is no factor $L$ in the word count. For lists of size at most $`2^d`$ within one block the lower envelope in (1) can be approached by varying just $d$ coordinates. No qualification about large *arbitrary subsets of cells* follows from a rectangle test.

For one full diagonal product the attained span is the same $`k^2`$-dimensional space for every block. The choices attaining this are simultaneous on the **entire** table of $`L^2`$ block pairs. Even for arbitrary choices the global mixed space has dimension at most $`5k^2-1`$, since visible mixed differences vanish and the eight entries per table satisfy three independent homogeneous marginal equations and one further total equation across tables. Thus no choice can make the large local dimensions add with bounded overlap as $L$ grows.

* Taking $L=k$ gives $m=\Theta(D)$ and a sum of order $`D^{3/2}`$ on the $L$ diagonal products.
* Taking $`L=\lceil k/\log_2 k\rceil`$ gives $m=\Theta(D\log D)$ and **each** retained rectangle above needs $`\Omega_\alpha(D\log D)`$ directions.
* Taking $`L=\lceil k\log_2 k\rceil`$ gives a sum of order $`D^{3/2}/\sqrt{\log D}`$ even as $m/(4kL)\to1$. The lower bound $4kL$ follows by counting signed bit slacks, as detailed below.

For that count, on a uniform pair of vertices of the two joins take the $4kL$ visible slack rows $`x_{si},\lambda_s-x_{si},y_{rj},\mu_r-y_{rj}`$, fixing $t=0$. Their sum is $2k$. In any lift fix nonnegative dual multipliers for these tight inequalities and choose one preimage per vertex. The contribution of one lifted inequality is supported on a rectangle of ones. If it uses $h\ge1$ rows on one side only, these fix one selector and $h$ distinct bits or are inconsistent. Its expected total contribution across the rows is at most $`h/(L2^h)\le1/(2L)`$. If both sides occur with $h$ rows total, use $`h/(L^2 2^h)`$ instead. Empty contributions cost nothing in the sum. Thus at least $4kL$ inequalities are needed, including with free equations and unbounded fibers.

**Limit.** In the product description even the full table has an additive section, hence $`g_{\min}=0`$. The control refutes a bound inferred solely from size, endpoint richness, independent exposed directions and even indispensability of inequalities **in the supplied lift**. It leaves open a change of description, a test requiring nontrivial target slack within every block, or a proof using other features of correlation. The two visible summands here lie in complementary directions. A complete matching test on $k$ vertices has different graph order.
