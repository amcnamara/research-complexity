# What happens for other bounded-degree graphs?

The [linear bound for the sprint family](family.md) uses the particular deterministic construction in S1. Here are two stress tests and a sharp worst-case bound for the [ordered paths hypothesis](routing.md).

## 1. A cycle, a tree bottleneck and a repair

A path through the vertices of a cycle makes the closing edge expensive. There is a linear repair. For a path with endpoints $`v_0,v_r`$ retain the endpoint pair as a requested chord. Move the left endpoint one step right and request the smaller interval, then move the right endpoint one step left and continue alternately until the endpoints are consecutive. Insert the requested chords in **reverse** order. Each uses the next smaller interval and one path edge. At most two requested chords meet any vertex. This construction alone gives the cycle with at most $n-2$ added edges, maximum degree four and $L=2$. Use this rule below.

Contrast this with routes restricted to a bounded-degree tree $T$ with distinct terminals for the $n$ vertices of an edge expander of expansion $`h\gt0`$. A tree edge cutting off a smaller terminal side of size $a$ must carry at least $ha$ requested paths. Root at a weighted centroid, so every branch has at most $n/2$ terminals. Such a vertex is obtained by moving toward any side of weight greater than half until no such side remains. Thus the sum of the smaller-side sizes is the sum of terminal depths. It is $`\Omega(n\log n)`$ because a ball of radius $r$ contains at most $`(2+\Delta(T))^{r+1}`$ vertices. Already one root edge carries at least $`h(n-1)/\Delta(T)`$ paths. Charging disjoint copies by the number of tree edges they traverse forces superlinear total length. This obstruction concerns explicitly routed tree paths. The short external arcs in the surgery proof only become tree paths in a homotopy calculation.

## 2. Every bounded-degree graph with a logarithmic overhead

Fix a degree bound $d$. The following gives every simple graph on $`n\ge2`$ vertices a host of $`O_d(n\log n)`$ vertices with fixed $D$ and $L=3$ as in [the routing claim](routing.md). The resulting tetrahedron count has the same upper bound, with constant incidences and mark lengths. For $n=1$ use a single host vertex.

Set $`h=\lceil\log_2 n\rceil`$. Make levels $`t=0,\ldots,h`$. At level $t$ use one vertex $(s,x)$ for each stage $`0\le s\le 2h`$ and each $t$-bit string $x$. The stage transitions, in order, have bit numbers

```math
1,2,\ldots,h,h,\ldots,2,1.
```

Between consecutive stages include all edges passing a string unchanged or flipping the specified bit if it exists. Join each final-stage output to the input of the same label. The top level before these return edges is a Beneš permutation network with the middle step repeated. Compare [Kannan, Sec. I, pp. 1–2](https://arxiv.org/pdf/cs/0309006v4#page=1) on the classical recursive routing. We give the proof for this variant.

* Join each positive-level vertex to the vertex one level below at the same stage with the last bit dropped. At level zero keep the ordinary path through the stages. These edges form a spanning tree. Add bounded-degree chords for the level-zero return edge by the nested interval rule above. At successive levels order all within-level edges, returns included, after the preceding level. Their parents are adjacent there, so each edge closes an earlier path of length three. No original horizontal step at a positive level traverses a path in a lower level when used later. The total vertex count is $`(2h+1)(2^{h+1}-1)`$. Each vertex has at most three vertical neighbors and at most four within-level neighbors before the chords.
* Any permutation of the $`2^h`$ labels can be routed from the first to last stage at the top by pairwise vertex-disjoint paths. Pair inputs by deleting the first bit and pair outputs the same way. Draw the bipartite multigraph on input and output pairs with the permutation requests as edges. Every vertex has degree two. Each even cycle, including a parallel pair, admits alternating colors zero and one. Set the first bit to that color on the first transition and restore the required output bit on the last. Between those transitions, each color gives a permutation on the remaining bits. Induct, the zero-bit network being a single vertex.
* Use $n$ distinct top-level inputs for $G$. Greedy edge coloring uses at most $2d-1$ matchings for $`d\ge1`$. For each matching orient its edges and extend the partial permutation from sources to targets arbitrarily to a full permutation. Use just its requested paths and append the return edge at each target. These paths are disjoint within the matching, including both endpoints, because no target is a source. Add the endpoint chords by the nested interval rule on each path, reusing any already present edge. This adds at most two incidences per vertex per matching. All requested graph edges are now **actual edges**. Their marks use the final short routes, never the long paths that justified the chords. The maximum degree is at most $9+4d$, allowing the base chords too.

All steps are deterministic polynomial time with fixed tie choices. An arbitrary permutation of the terminals is thus possible at logarithmic overhead. For the S1 family the cloud projection avoids that overhead.

## 3. A worst-case obstruction to linear size in this class

For fixed host degree $D$, the number of **unlabeled** graphs $G$ realizable as subgraphs of hosts with the earlier-path data and

```math
s+\sum_{i=1}^b |P_i| \le B
```

is at most $`\exp(O_D(B))`$. Here path length counts edges and $s$ counts host vertices. Encode a rooted ordered spanning tree by parentheses, assigning local ports from $1$ to $D$ at both ends of each tree edge. Also choose ports for every extra edge. At one end of each extra edge store an instruction on its port giving a sequence of outgoing port numbers for its earlier path and the destination port number for the edge. Delimit sequences and retain a bit per vertex and edge marking the chosen subgraph. This is a fixed-alphabet description of length $`O_D(B)`$. No global order need be written.

To decode, start with the tree and repeatedly realize any unused instruction whose entire walk can be followed in the current graph. In valid data all currently realized ports agree with the final graph, so the destination is uniquely determined and adding that edge preserves the invariant. If any instruction remains, the first remaining edge in the original order is ready. Thus the subgraph is determined up to isomorphism. Vertex names supplied by a user add no new isomorphism types.

For $n=6k$ split each side of a labeled bipartite graph into three fixed groups of $k$ vertices. Between every opposite pair of groups use an independent bijection. This gives $`(k!)^9`$ distinct labeled simple cubic graphs. Forgetting labels leaves at least $`(k!)^9/(6k)!=\exp(3k\log k-O(k))`$ types. Padding with up to five isolates handles intervening orders. Thus some subcubic graphs require $`B=\Omega_D(n\log n)`$. For fixed $L$ this forces $`s=\Omega_{D,L}(n\log n)`$ since there are at most $Ds/2$ extra edges. The logarithmic overhead in Section 2 is sharp for the class with bounded $D,L$. The block construction spends at least one cell per host vertex. Varying local knots, framings or the order of parallel strands cannot compress the required host while it still has to contain $G$.

## 4. A necessary condition beyond this class

Suppose one had the [same exact response hull](routing.md) on *every* subcubic graph with uniform linear tetrahedron count, bounded incidences and bounded-length disjoint marks, without requiring any particular routing proof. Then there would have to be $`\exp(\Omega(n\log n))`$ distinct unmarked triangulations of integral homology 3-spheres with $O(n)$ tetrahedra. Indeed, a fixed such triangulation has only $O(n)$ possible short simple edge cycles by bounded degree. The subsets designated as singles and as pair marks have only exponentially many choices. Even ordering the pair marks arbitrarily cannot avoid the count. Once the sets are given, the hull determines the graph on the singleton marks. For each singleton take its unit-vector fiber in the singleton projection. It is a single response because that singleton vector is extreme in the cube. A pair coordinate is one on exactly its two endpoint fibers. Reading these unordered pairs reconstructs the graph. Apply the cubic count above.

The actual growth rate of the triangulation count is left open. See [Adiprasito et al., Problems 1 and 3 and Theorem 4](https://arxiv.org/pdf/2509.06275v1#page=1) for related enumeration over fields and [Durhuus and Pavelka, pp. 1–2](https://arxiv.org/pdf/2611.16518v1#page=1) for sphere counting. To reopen the universal linear claim one needs a class capable of this many unmarked triangulations and a way to force transport in its routing pieces, or one must change a hypothesis such as local mark length or the given coordinate dictionary. The obstruction does not exclude the specific bounded-degree family requested in the sprint.
