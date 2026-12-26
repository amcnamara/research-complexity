# From many available positions to simultaneous paths

Consider $m$ disjoint groups of $l$ names each, with $`l\ge 2`$. Assume a bipartite graph with fixed pins realizes the AND of their ORs on the whole cube. There are at most two edges per name and otherwise no assumption on placement.

A word chooses one name per group. A clean word admits a perfect matching using only one occurrence of its selected name in each group and no other variable edges. The groups can be jointly tested on a subset of coordinates by setting all names in the other groups high.

**Path lemma for clean words.** For $`l=8`$ and all words clean, there are at least $`m/16`$ different groups for which one can simultaneously join an endpoint of one occurrence to an endpoint of an occurrence of a different name in that group by pairwise vertex-disjoint paths. In the degree-three host this gives paths between their left anchors with at most four visits per vertex. A path can be a single vertex.

## Retain one occurrence

For each word choose a clean witness. Retain independently one uniform occurrence of each name and delete the other, if present. The chance of retaining a prescribed witness is at least $`2^{-m}`$. Fix an outcome leaving at least $`4^m`$ distinct words alive. Every physical matching still needs at least one name from each group. No spurious assignment can start winning by deletion.

## Extract a product of pairs

A family of words on $m$ coordinates with alphabet size $l$ shatters a set of coordinates if two different symbols per coordinate can be specified so that all their combinations occur after projection to the set. If the largest such size is $d$, then

```math
|\mathcal W|\le \sum_{j=0}^d {m\choose j}{l\choose 2}^{j}.
\qquad (1)
```

This is the standard multiclass shattering count. For completeness project off the last coordinate. For each remaining word represented with $a$ different last symbols count it once plus $`\binom a2`$ times, which dominates $a$. The projection has dimension at most $d$, and each family with two specified last symbols available has dimension at most $`d-1`$. Induction and Pascal's identity give (1), starting with one empty word and using an empty family for dimension below zero.

For $`l=8`$ the right side is at most $`2^m 28^d`$. Thus $`d\ge m/16`$ since $`28\lt2^{16}`$. Take the shattered pairs, delete all other choices in those groups and set every name in the discarded groups high. There is now exactly one occurrence per surviving name. Each pair still needs at least one of its members in every matching. Every combination of one per pair has a witness using exactly those members among the surviving edges.

## A disjoint path for every shattered pair

Here is the parallel-edge version of [the minimum-face argument](https://github.com/amcnamara/research-complexity/blob/d27e2651e3d7db751f03dacee85a8d8081a2fddd/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-copy-area/pins.md), including how it works for pairs, where 3-connectivity is unavailable. Charge one per surviving edge. The minimum cost is $d$, and the free part of every optimum uses exactly one edge per pair. Keep the union $T$ of all optima. Every perfect matching in $T$ is optimal. Indeed the average of the optima is positive on $T$. Subtract a small positive multiple of any given matching there and normalize the remainder to have degree one. The remainder decomposes into matchings by the bipartite degree equations. To see this, take a matching of its positive support by Hall's inequality, subtract the minimum on it, and repeat after rescaling if necessary. A matching of cost greater than $d$ in the decomposition of the average would contradict minimality.

Contract each component of the high pins in $T$, including isolated vertices. Orient edges from original left to original right. Every real circulation after contraction extends to one on $T$, by canceling the residual divergences on a pinned spanning tree in each component. Perturbing the positive average by a sufficiently small multiple of that extension still gives a nonnegative unit-degree vector on $T$. Its decomposition consists of optima. Hence the two coordinates of every pair sum to zero in each circulation.

Conversely the difference between two optima realizing choices differing only at one pair projects to the signed difference of the two corresponding edges. This is a circulation after contraction. Its two columns in the incidence matrix must therefore be equal. Neither is zero, since a loop gives a circulation supported on just one edge, contradicting the preceding sum rule. Thus the two edges are parallel with the same orientation. On retaining just one edge per pair the resulting undirected multigraph is a forest, since a cycle traversal would also violate the sum rule.

Root every tree. For each pair use the pinned component corresponding to the child end of its forest edge. Within that component join the two incident endpoints by a simple path. Different pairs use disjoint components. To reach the left anchors one can append the two marked edges if the component is on their right. The appended edges can introduce shared vertices. We handle this endpoint issue explicitly below.

## Endpoint convention

The argument so far gives disjoint paths between **some** endpoints. After appending edges and erasing loops, in the degree-three physical graph at most four paths visit any vertex. Indeed at most one original path uses it and at most three distinct appended edges touch it. Moreover an appended endpoint can conflict with at most four paths at that vertex, but one long original path could have many such conflicts. Orient each conflict involving an append from a path making the append toward its partner. Each path has at most six outgoing conflicts, since there are at most two appended endpoints, each meeting at most three other paths. The conflict graph and each of its subgraphs consequently have average degree at most twelve. A greedy coloring in reverse order of deleting minimum-degree vertices uses at most thirteen colors.

Thus one may keep $`m/(16\cdot13)`$ groups with disjoint paths between **left** anchors, or all $`m/16`$ with congestion at most four. We will use the latter version.
