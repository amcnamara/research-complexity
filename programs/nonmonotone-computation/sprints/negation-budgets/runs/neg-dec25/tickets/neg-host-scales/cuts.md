# When overlap still costs new edges

**Limit of the shared-product method.** Even arbitrarily overlapping coordinate slices cannot have constant density at *all* dyadic sizes on a single product, provided the active routes stay in their slices. The following cut test also handles paths, congestion, and a class of overlapping partitions beyond products. Expansion of the individual copies alone does not imply the cut hypothesis. An explicit counterexample follows below.

## The cost of a cut in one seed

Take a graph with $v$ vertices in total, maximum degree $`\Delta`$ fixed. Suppose its PM or EVEN predicate has exact monotone test size at least $`2^{cv}`$ for fixed $`c\gt0`$. Edge labels may be input bits or constants, even with repeated bits. For some fixed $`\alpha\gt0`$ and all large $v$, any partition into pieces of size at most $`\alpha v`$ cuts at least $`\alpha v`$ edges.

To prove this, let $b$ be the number of cut edges and $a$ the maximum piece size. For PM ask for a subset of selected edges with degree exactly one at every vertex. For EVEN ask for odd degree at every vertex. This second characterization follows by summing degrees in each component for necessity. For sufficiency pair vertices in each even component and take the symmetric difference of paths between the pairs.

Use a monotone OR over at most $`2^b`$ possible witness subsets on the cut. For each choice require those cut edges high. Ignore all other cut edges. Within each piece use a monotone OR over subsets of internal edges that give the required degrees after including the chosen cut incidences. Each term requires only that its own edges are selected. Conjoin the piece answers. All enumerations are over fixed sets in the circuit description. The resulting binary monotone size is at most

```math
\mathrm{poly}(v)\,2^{b+\Delta a}.
```

Taking $`\alpha=\min(1/4,c/(4+4\Delta))`$ suffices. This proves the cut test from the actual predicate lower bound without assuming that every seed is a connected expander. It applies also to subgraphs with a linear number of isolated padding pairs. Alternatively an edge expander of constant $h$ directly gives at least $hv/2$ cut edges whenever $`a\le v/2`$, by summing boundaries.

## Charging routes in a common physical graph

Suppose there are $N$ physical edges. At each selected scale use vertex-disjoint terminal sets representing copies of the stated hard graphs, with at least $`\rho N`$ logical vertices in total. Place distinct logical vertices at distinct physical vertices. Route each logical edge by a path between its terminals. Count every physical edge of that path. Allow at most $`\gamma`$ paths through any physical edge within a scale. No cross-scale disjointness is imposed. The theorem is a necessary condition on this routing model. It does not assert that arbitrary such paths simulate PM or EVEN.

Order the chosen scales by increasing minimum copy order $`v_i`$. Let $`U_i`$ be the union of their physical routes strictly before stage $i$. Suppose that removing a set $`Z_i`$ of edges from $`U_i`$ leaves components of size at most $`\alpha v_i`$. Include unused vertices as singletons. Partition the terminals according to these components. At least $`\alpha\rho N`$ logical edges at stage $i$ cross the partition by the cut test. For each such edge choose a physical edge where its route crosses. This edge lies in $`Z_i`$ or is used for the first time. Since first uses at different stages are disjoint, for $k$ stages we get

```math
k\alpha\rho N\le\gamma\left(N+\sum_{i=1}^k |Z_i|\right). \qquad (3)
```

More generally use any partition meeting each current copy in at most an $`\alpha`$ fraction per part, charging its old crossing edges to $`Z_i`$. Only the number of terminals in each piece matters. Long paths cannot evade the charge. A path of length $d$ already occupies $d$ physical edges before applying the congestion allowance. Optional padding counts in $N$. For example $`|Z_i|\le\alpha\rho N/(2\gamma)`$ implies $`k\le2\gamma/(\alpha\rho)`$.

[Routing.lean](Routing.lean) checks the underlying sum inequality for arbitrary finite sets of demands and choices of crossing wires, given membership, the rule on earlier uses and the congestion cap. `Routing.sum_crossings` printed only `propext`, `Classical.choice` and `Quot.sound`. Replay in the [same scratch environment](slices.md#verification-and-prior-comparison) with `Routing.lean`. The monotone circuit construction and graph-to-cut implications are hand proofs.

## Which families fail the test?

Suppose $`v_i`$ can be chosen at any dyadic size from $`\Theta(\log N)`$ to a fixed fraction of $N$, with the actual orders within fixed factors. Suppose for every selected subcollection the connected components of the routing union have size at most

```math
\left(\prod_i C_0 v_i\right)^A
```

for fixed $`C_0,A\ge1`$. Take an empty union to have singleton components. The same argument works for this bound on the number of current terminals per component. Starting at a large multiple of $`\log N`$, choose each next size just large enough that $`\alpha v_i`$ dominates the bound on all preceding scales. A fixed number of choices reaches only a fixed power of $`\log N`$. Quantitatively the logarithm of the product increases by at most a factor $A+2$ each step for large $N$, including rounding and the fixed size comparability. We can take $`k=\Omega(\log\log N)`$ such steps. Now (3) with no deletions gives

```math
\rho=O\!\left(\frac{\gamma}{\log\log N}\right).
```

In particular constant congestion and constant density cannot coexist over this range.

* **Product coordinates.** At scale $i$ suppose every route stays in a slice obtained by fixing all coordinates outside a set $`S_i`$. Suppose the product of the sizes of coordinates in $`S_i`$ is at most $`C_0 v_i`$, counting auxiliary coordinates too. The union can vary only the coordinates in $`\bigcup_i S_i`$, which proves the product bound with $A=1$. This allows incomparable, crossing partitions. It applies to the single product of [the positive test](slices.md), with the label and constant clone fields included. It does not require every slice in the ambient product to be used.
* **Commuting partitions.** More generally let each scale have a partition of the physical vertices into parts of size at most $`C_0 v_i`$, containing all its routes within parts. Suppose the equivalence relations commute under relational composition. Any sequence of within-part moves can then be reordered and repeated occurrences collapsed by idempotence. From a given vertex the set reached by the whole union has size at most the product of the part bounds. This covers crossing coset partitions for commuting subgroups.
* **Approximate form.** If these containment conditions hold after discarding a small set of old edges at each stage, (3) prices those deletions explicitly. Regardless of containment, a constant-density construction for all sizes and bounded congestion must have a bounded subcollection of small scales whose union costs a linear number of deletions to split at the much larger next scale. This follows by taking more than $`2\gamma/(\alpha\rho)`$ successive choices above, without assuming the component bound.

## Two interlaced packings can already expand globally

Here is a failure of the tempting inference from individual small copy sizes to a cheap cut for their union. Use three square tori $X,S,T$ with $`a=|S|`$ and $`b=|T|`$ large, $a$ even and $8$ dividing $b$. Take $`|X|`$ arbitrarily large compared with $a,b$. Write $`S=S_0\sqcup S_1`$ in equal halves. Assign to each $`t\in T`$ one of the eight directed unit-shear moves $`g_t`$ on $X$ with equal frequencies.

On $`X\times S\times T`$ put two partitions.

* Fix $(x,t)$ and vary $s$. Within each part use the torus edges on $S$.
* Fix $(y,s)$ and vary $t$, where $y=x$ for $`s\in S_0`$ and $`y=g_t x`$ for $`s\in S_1`$. Within each part use the torus edges on $T$ in these new coordinates.

These are genuine partitions since every $`g_t`$ is a permutation. Their sizes are $a$ and $b$, which may themselves be far apart. The union of the two edge sets has constant expansion independent of all three sizes. Here is a variance proof.

Use uniform measure on triples. For a real function $f$ let $p(x,t)$ and $q(y,s)$ be its respective conditional means. Put $`D_P=\mathbb E(f-p)^2`$, $`D_Q=\mathbb E(f-q)^2`$, $`D=D_P+D_Q`$. Write $`q_i(y)`$ for the average of $q(y,s)$ over $`S_i`$. Then

```math
\mathbb E_{x,t}\!\left[(p(x,t)-q_0(x))^2+
(p(x,t)-q_1(g_t x))^2\right]
\le2\mathbb E(p-q)^2\le4D.
```

Thus $`\mathbb E_{x,t}(q_0(x)-q_1(g_t x))^2\le8D`$. Centering the two functions about their separate means and applying the [absolute spectral bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Foundations/Combinatorics/Expander/GabberGalil.lean#L358-L385) on $X$, the same expectation is at least

```math
(1-23/24)\big(\mathrm{Var}(q_0)+\mathrm{Var}(q_1)\big).
```

Indeed the cross term after centering is bounded in magnitude by $2(23/24)$ times the product of their standard deviations. The squared difference of the means is nonnegative. Consequently $`\mathrm{Var}(q_0)\le192D`$ and $`\mathrm{Var}(f)\le 3(D_P+4D+192D)\le591D`$ by comparison to the constant mean of $`q_0`$. Each conditional variance is bounded by 24 times its own average torus Dirichlet energy, by the same gap in each part. This proves the claimed expansion by taking indicators. Discarding loops and merging parallel edges affects the estimate by at most a constant since the degree is bounded.

The example also works with the **hard matching graphs** as the small copies. In each of the two partitions take all length-17 words in the eight internal moves plus identity. Their support contains the one-step edges and all 17-move words, so [CF's torus expansion](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph/Expander.lean#L124-L155) suffices. Use the same blow-up constant for the two equal alphabets and take the union of the two blown-up graphs. At either scale keep exactly its own edges. These are spanning disjoint identical copies with the required separation for all sufficiently large $a,b$, sharing the physical vertices across scales.

Each data point has a constant-size connected fiber in the bipartite graph, by the twin and identity-word edges. Each edge of the expanding data union has a physical edge between its endpoint fibers. Consequently deleting a sublinear number of physical edges leaves a component of linear size. To see this, mark a fiber if an internal edge is deleted, discarding its bounded number of incident data edges. Discard also each data edge whose representative is deleted. If all remaining data components had at most half the original data points, summing the expansion inequality over them would require linearly many discarded edges. The surviving large component lifts via intact fibers. This disproves even the cheap-deletion version of the product bound in general. Two interlaced scales alone can have this effect. The example supplies no intermediate scales between them.

**Boundary.** The route argument needs simultaneous paths between placed vertices of distinct logical copies. A general monotone projection, or an encoding where a single large connected graph computes an AND without such paths, need not provide them. Even in the path model a negative result for unrestricted overlaps would need a different invariant or another reason that a suitable sequence of cheap cuts exists.
