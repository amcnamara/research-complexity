# The exact direction cost of losing every triangle

Use the notation of [the integral walk](loops.md) at `40d12e06629791bd3d170fb2f43b9eeea364ee46`. A compatible triple means three vertices of $`P=C_n+2Q`$, one over each of the three distinct words, pairwise adjacent in $P$. This is exactly a simultaneous choice on those three walls. Indeed an edge with different word labels exposes the edge between the labels on the target, and its relative normal interior contains generic patches. The three witnesses need not come from one local walk.

**Sharp bound for arbitrary $Q$.** For $`n\ge2`$ and $`N=2^n`$, if no triple is compatible then the union of the internal edge lines over all words has size at least

```math
                    \binom N2-\frac{N^2}{4}=\frac{N(N-2)}4.             \qquad (10)
```

Here an internal edge has both endpoints over the same word. Count parallel directions just once. The same minimum works even if one requires the whole graph of $P$ to be bipartite.

**Proof.** On a generic loop at every triple there must be an internal jump. Otherwise the three visited slopes realize that triple. By the three-point support argument in [equation (2)](loops.md#sharp-cost-of-disjoint-endpoint-sets), each line that occurs on such loops has a unique support of two or three words. Mark one arbitrary pair from each such support, using the same mark wherever the line occurs. Every triple contains a mark. The unmarked pairs form a triangle-free graph.

For completeness, take a vertex of maximum degree $d$ in that graph. The $d$ neighbors form an independent set, so every edge meets its complement, of size $N-d$. Hence there are at most $`d(N-d)\le N^2/4`$ unmarked edges. This is Mantel's argument. It proves (10). A set of three compatible endpoints is much weaker than having all $N$ simultaneously, so even a proof forcing many compatible triples would still need to assemble large cliques.

## Exact test for an added zonotope

Let $Q$ be a translation of a sum of nontrivial segments, combining parallel ones. A triple is compatible **if and only if** its difference plane contains no generator line.

* If there is no such line, a generic price exposing the triangle on $`C_n`$ selects a single vertex of $Q$. This gives a translated triangular face in $P$.
* If a generator has direction $`\alpha a_x+\beta a_y+\gamma a_z`$ with the coefficients summing to zero, choose two coefficients of opposite sign, say $`\beta,\gamma`$. At prices exposing the sides $xy,xz$ respectively, its evaluations have signs opposite to $`\gamma,\beta`$ respectively. This forces opposite segment choices and a conflict at $x$. The argument also works if the remaining coefficient is zero. No choice of patch repairs it, even with further summands.

A triangle of the graph of $P$ in this zonotope case must itself use three different word labels. On a graph edge, any generator that switches is parallel to the edge. On a triangle the three directions are pairwise nonparallel and each segment must return to its initial endpoint. Thus none switches. Every edge comes from changing the word.

**Faces and projections.** If every triple is blocked by such a generator, this absence of graph triangles persists under any sequence of exposed faces and linear images of the sum. Keep the target and all segments as separate summands. Under an image retain the nonzero projected segments. For any three distinct target vertices in the image choose preimage vertices. They are affinely independent even after projection, so the generator in their original difference plane has a nonzero image still in the required plane. Under a face restriction all three surviving vertices tie, so the generator in their plane survives uncut. The preceding triangle argument applies at every stage. It uses only that three pairwise adjacent distinct target vertices are noncollinear. It needs no assumption about other triples after projection.

**Bipartiteness.** Mark now just the actual pairs whose direction occurs as a generator. The graph of $P$ is bipartite exactly when the marks are all the pairs *within* two classes of a partition, permitting one empty class. This does not constrain the remaining generator lines.

For necessity, a transverse loop at a generic triangle visits a face which is a triangle plus all the parallel-to-plane segments. If $s$ of the three side directions are marked and $m$ other lines are in that plane, the polygon has $`3+s+2m`$ edges. Each marked direction contributes one extra opposite edge. Each other line contributes both orientations. A bipartite graph requires odd $s$ on every triple. Fix a reference word. Color each other word like it precisely when the connecting pair is marked. The odd condition on triples through the reference says that any other pair is marked exactly when its colors agree.

For sufficiency, color a vertex by the sum modulo two of its word color and the number of generators choosing a designated end. An internal edge switches one generator. A word-changing edge switches one on marked pairs, and none on unmarked pairs. The color therefore changes on every edge.

Two equal classes, with a segment $`[a_x,a_y]`$ for every within-class pair and no other generators, attain (10). Every mark produces an internal change at a third word. The resulting graph has no triangles even after face restrictions and projections. Bipartiteness of the projections is unnecessary here. If all odd lengths must be one **and** the addition must be a zonotope, no side line is allowed. Then the minimum for loss of all compatible triples is instead $`\binom N3`$, one mixed line per triple, attained by one segment $`[a_x+a_y,2a_z]`$ per triple. This differs from the stronger demand in [the conflict test](loops.md#sharp-cost-of-disjoint-endpoint-sets), where all three apices have to split.

These counts price directions. No polynomial cost of implementing either of the large zonotopes has been assumed or proved.

## A matching control with exponential splitting at every word

The next control concerns even the **minimum** number of representatives when one may choose the crossing on every wall. It uses a different target with a specified matching graph. All required prices for that target are retained.

Use the [published join of matching cubes](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/paired-columns/blocks.md#a-family-of-matching-faces) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. Take $r\ge2$ branches with $k\ge2$ binary choices each. Between a source and sink give each branch its own entrance and exit and $k$ consecutive diamonds, each with two length-two paths. Include the return arc and all internal loops. The allowed edges go from left copies of arc tails to right copies of arc heads. A perfect matching is a permutation. Its only possible nonloop cycle uses the return and one full branch, since removing the return and loops gives an acyclic graph. All unused nodes take loops. Denote the incidence vectors by $`v_{i,u}`$ with branch $i$ and word $`u\in\{0,1\}^k`$, and their hull by $M$.

As in the cited proof, entrance indicators and chosen option arcs give the join coordinates. All other incidences follow affinely, including the loops by complementing usage. Hence every vertex has $`(r-1)2^k+k`$ neighbors. All pairs on different branches are edges. Within a branch just the one-bit changes are edges. Giving zero on the union of either specified edge's two matchings and negative one elsewhere exposes exactly that edge. Every triple on three different branches is exposed by the analogous union. On every cross pair the endpoint difference modulo two identifies both branches by the entrance indicators and both words by their choice arcs. Thus the fraction of **all pairs** with this guarantee exceeds $1-1/r$.

Take the addition

```math
           Q_2(M)=\mathrm{conv}\{v+v':v,v'\text{ distinct vertices of } M\}.
```

At a price selecting exactly two matchings $v,v'$ the unique maximizing pair sum is $v+v'$. Every odd wall in $`M+2Q_2(M)`$ has unit length. The required endpoint over $v$ is $`3v+2v'`$, distinct for every neighbor $v'$. Every word therefore needs exponentially many representatives in $k$, whatever patches are chosen. On a triangle from three branches, the local face of the added term consists of the three pair sums and their hull. Each sector has an internal jump twice the difference of the other two vertices. The three internal jumps sum to zero.

**Physical cost of this control.** In branch $i$ let $`b_i`$ denote the price sum on the return, its entrance, exit and all other branches' loops. Let $`c_{ij}^t`$ be the price sum on option $t$ of diamond $j$ and the unused alternative's loop. Put $`H_{ij}=\max(c_{ij}^0,c_{ij}^1)`$ and $`U_i=b_i+\sum_j H_{ij}`$. All $`b_i`$ share prefix and suffix sums of branch loop totals. The support of $M$ is the maximum of the $`U_i`$. For $`Q_2(M)`$ the candidates are

```math
 \begin{aligned} &U_i+\max_{h\lt i}U_h &&(2\le i\le r),\\[0pt]
 &2b_i+c_{ij}^0+c_{ij}^1+2\sum_{\ell\ne j}H_{i\ell} &&(1\le i\le r,\ 1\le j\le k). \end{aligned}
```

The first line covers distinct branches by prefix maxima. On the same branch the two words must differ somewhere. At a prescribed differing position $j$ the two local contributions are fixed in sum and at every other position the two choices are free. This proves the second line including ties. All sums omitting one position use shared prefix and suffix sums. Empty sums are zero and all doublings use addition. The maximum of these candidates, doubled and added to the original support, has $`O(rk)`$ physical gates in total for all signed prices. The calculation uses no matching compiler.

For polynomial $r$ growing with $k$, this defeats a charge for forced splitting even with unique residues on a fraction tending to one and actual triangle loops on every triple of distinct branches. Within a matching cube many pairs are nonedges and may repeat differences. The correlation argument in (10) needs every triple exposed and uniqueness of supports of size at most three. In this control a single base direction can recur on many translated faces. The contrast leaves the full correlation requirement open.
