# A necessary dispersion condition with arbitrary tests on both sides

Use [the same two partitions](faces.md), viewing their parts as vertices and the table positions as edges between the two sides. Parallel edges are allowed. Let $`P\le CL`$ be the total vertex count, $`m_{ij}`$ the intersection size of left part $i$ with right part $j$, and $`D=\max_{x\in Y} I_A(x)`$. There is no algebraic or symmetry assumption on any of the four-valued tests.

For any partition of the vertices into clusters of at most $t$ vertices let $e$ be the number of raw positions internal to clusters. Then
```math
 D+O(P)\ \ge\ \Omega\!\left(\frac{H e}{tB}\right).
 \qquad (16)
```
In particular, if $`D=O(L)`$, every such clustering has $`e=O(Nt/H)`$. The positions must also satisfy
```math
 \sum_{i,j} m_{ij}^2=O(NB/H). \qquad (17)
```
For instance, a constant fraction of all raw positions in intersections of size $`\omega(B/H)`$ is enough to obtain $`D=\omega(L)`$ for arbitrary functions. Here $`B/H=\Theta(n^2)`$. This second-moment condition is void on simple graphs. The [count test](cycles.md) permits those graphs but uses structure in the tests.

## Proof

It suffices to prove (16) for $`t\le H`$. Above that range the right side is $`O(L)`$ while each partition needs at least $L$ parts. Bundle the local answers at the vertices of each cluster. An internal position now meets just its own bundle, whose full support has size at most $`tB`$. Freeze all other positions to the same sampled table. Their values can occur in several bundles.

This is the grouping specialization of [the supervisor's private label calculation](../../reports/2026-12-27-113944-isolation.md#a-cheap-common-source-of-local-words). Use $`r=2^{\lceil\log_2(2tB)\rceil}`$ labels and $`k=2^{\lfloor\log_2(H/8)\rfloor}`$ active ones. As in [the lookup count](hybrid.md#exposing-many-bits-within-parts), this is positive because $`\log r=O(\log n)`$ and the paid table on $k$ addresses is unchanged. Each internal position has probability at least $`k/(2r)`$ to be active and private within the entire bundle support. Fix the map with at least $`ke/(2r)`$ hits.

Vary just the hits. For a cluster with $p$ vertices, the local function of its $u$ hits has at most $`4^p`$ outputs. Conditional on labels other than its private ones, the hits are independent and uniform in this cluster. As in [the dimension argument for (15)](faces.md#from-a-random-face-to-a-product-of-fibers), the conditional probability of local isolation degree at most $`u/4`$ is at most
```math
 2^{2p-(1-H_2(1/4))u}
```
where $`H_2`$ is binary entropy. The mean degree is therefore at least $`u/8-O(p)`$. Indeed if $`(1-H_2(1/4))u\ge 2p+1`$ the probability is at most a half, and otherwise $`u=O(p)`$. At each realization the local prices add on the product of the hit fibers. This gives (16) in expectation, hence for some one positive.

For (17), greedily pick a maximum remaining multiplicity $b$ and delete its row and column until no positive entry remains. The deleted squared entries sum to at most $`2Bb`$ at this step because both marginal sums are bounded by $B$. Match the picked pairs, placing each pair in its own cluster with remaining vertices as singletons. Then $`e=\sum b\ge\sum_{i,j}m_{ij}^2/(2B)`$. Apply (16) with $`t=2`$. The intersection sizes are measured in raw positions, so concentrating a positive fraction in large intersections gives the stated consequence by weighting each position by its intersection size.
