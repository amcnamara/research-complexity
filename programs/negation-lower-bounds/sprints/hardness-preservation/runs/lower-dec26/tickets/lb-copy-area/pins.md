# What arbitrary pins force inside a bipartite graph

The following argument uses only Boolean existence of a perfect matching. It assumes one distinct physical edge per surviving variable. No paths, prescribed witnesses, independent switch settings or disjointness of the pinned region are assumed.

## A necessary minor model

Let $G$ be a bipartite graph. Pin some edges present and some absent, and identify the remaining edge **names bijectively** with $`E(D)`$ for a disjoint union $`D=\coprod_{i=1}^t D_i`$ of simple 3-vertex-connected bipartite graphs. Suppose every edge of $D$ occurs in a perfect matching, and for every subset of free edges

```math
G\text{ has a perfect matching with the pins}
\quad\Longleftrightarrow\quad
D\text{ has a perfect matching using the subset}.
\qquad (1)
```

**Lemma.** Inside $G$ there are pairwise vertex-disjoint minor models of $`D_i-u_i`$, with at most one vertex $`u_i`$ deleted from each copy. Each model uses disjoint connected sets of original vertices as its vertices. Its edges between sets are the corresponding free edges. No bound on the diameter of those sets is required.

### The minimum number of free edges

Delete absent edges. Give each free edge cost one and the other edges cost zero. Write $`k=|V(D)|/2`$. For **any** physical perfect matching, declaring only its used free edges available makes the left side of (1) true. Thus it uses at least $k$ free edges. Conversely, if the available edges are a logical perfect matching, (1) gives a physical matching using all $k$ and no others among the free edges. The optimum is $k$. The free parts of optimum matchings are precisely the logical perfect matchings, including every combination across components. This step uses the full cube.

Let $T$ consist of the union of the optimum physical matchings, retaining all vertices. Every free edge is present in $T$ by the hypothesis on $D$. Contract each connected component of **only the pinned edges in** $T$, including isolated vertices, to form a multigraph $H$ on the free edges. Keep the directions from the original left shore to the right, including for a possible loop. Write $`\partial`$ for the real oriented incidence matrix, with a loop column zero.

### The kernel is determined on the same edge names

We claim

```math
\ker\partial_H
=\left.(\ker\partial_T)\right|_{E(D)}
=\ker\partial_D .
\qquad (2)
```

The first equality concerns projection of a vector space. Sum the conservation equations over each contracted component. Conversely a vector on the free edges satisfying those sums has residual divergences of sum zero on each component. These can be canceled along a spanning tree of its pinned edges by successively balancing leaves. Real coefficients of either sign are allowed.

For the second equality, the average of all optimum incidence vectors is positive on every edge of $T$. For any $`z\in\ker\partial_T`$, a sufficiently small perturbation in **both** directions by $z$ is still nonnegative and has degree one at every vertex. Each perturbed vector is a convex combination of perfect matchings. Indeed the support of any nonnegative unit-degree vector on a bipartite graph satisfies Hall's inequalities by summing over one shore. Subtract the minimum weight on a supported perfect matching and renormalize the remainder if nonzero. Each iteration removes an edge. Since no combination costs below $k$, the two perturbed vectors averaging to an optimum are both optimal and use only optimum matchings in their decompositions. Their free projections satisfy the logical degree equations, giving the inclusion into $`\ker\partial_D`$.

Conversely apply the same perturbation and decomposition to the positive average on $D$ in any direction of $`\ker\partial_D`$. Lift each logical matching in the two combinations to an optimum physical matching by (1). Taking their difference and rescaling gives the required extension in $`\ker\partial_T`$. This proves (2). In particular no conclusion about a chosen physical implementation of a logical toggle is needed.

### Recovering the vertices

Here are the elementary graphical details of the rigidity step related to [Whitney's 2-isomorphism theorem](https://doi.org/10.2307/2371127). Minimal nonempty supports in the kernel are simple cycles, including loops and parallel pairs. A signed traversal gives a kernel vector, and any nonzero circulation has a cycle in its support by deleting leaves. Thus $H$ and $D$ have the same cycle edge sets. In particular $H$ is simple. Minimal nonempty supports in the orthogonal row space are bonds, the inclusion-minimal nonempty cuts. A potential difference has in its support the cut given by an intermediate level between two different adjacent potentials. Conversely a cut is the support of a two-valued potential difference.

For each $i$ take $`H_i`$ on just $`E(D_i)`$ with their incident vertices. Both cycle and bond tests apply to $`H_i,D_i`$, since their incidence kernels are the vectors of (2) supported on these edges with the other coordinates suppressed. In a 2-vertex-connected simple graph all edges are linked by chains of cycles sharing edges. Two distinct edges at a vertex lie on one cycle by connecting their other ends after deleting the vertex, and connectivity then suffices. It follows that $`H_i`$ is connected.

For any $`u\in V(D_i)`$ its star is a bond, since the graph minus $u$ stays connected. All remaining edges are linked by chains of cycles **avoiding the star**, since $`D_i-u`$ stays 2-vertex-connected. In $`H_i`$ the same bond separates two connected sides. If both sides contained edges, no such chain could link them after deleting the bond. So one side is a single vertex. The star in $`D_i`$ is therefore a star in $`H_i`$. Distinct logical stars are distinct sets, so the corresponding vertices are distinct. Each edge now has both ends prescribed, proving that $`H_i`$ is a copy of $`D_i`$ with its edge labels preserved.

### Shared contracted vertices

Form the incidence graph with vertices the copies and the nonisolated vertices of $H$, joining a copy to each vertex in that copy. It is a forest. To see this, let $n$ be the number of nonisolated vertices of $H$ and $c$ the number of components after dropping isolates. By (2), using the fact that the only potentials constant across every edge are componentwise constant,

```math
n-c=\mathop{\mathrm{rank}}\nolimits\partial_H
=\mathop{\mathrm{rank}}\nolimits\partial_D
=\sum_i (|V(D_i)|-1).
\qquad (3)
```

The incidence graph has $`n+t`$ vertices, $c$ components by connectivity of each $`H_i`$, and exactly $`n+t-c`$ edges. Root each tree at a copy. Keep all vertices of each root copy, deleting from each other copy its unique parent vertex. A vertex incident to several copies survives only at its parent copy. Replacing every retained vertex by its original pinned component proves the lemma.

This argument allows arbitrary interlacing of pinned edges and arbitrary sharing among the matching witnesses. For a projection repeating the same input on several edges, the number of used edges need not equal the number of used input names. The very first cost step may then fail.

For example replace an edge of $`K_{3,3}`$ by a path of length three. Put its input $x$ on both outer edges and pin the middle edge high. A matching uses the middle edge or both outer edges, so the Boolean function is unchanged. All six logical matchings lift. The two using $x$ now cost four, while the other four cost three. The minimum face misses the input $x$ entirely. This [control](pins.py) limits the proof for repeated variables. It gives no placement at a better density.
