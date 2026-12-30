# The same labels in every minimum graph

Consider a minimum exact graph for the [matching image](construction.md). The label names may depend on the graph. For **each** polygon block, there is a fixed set of $b$ physical labels, disjoint between blocks. Tying that block with the front strict and the other blocks at vertices ties exactly those labels. This holds for all the front intervals at $z=1$. Consequently the **same** $R$ labels, specified by the first $`k/2`$ blocks before seeing the [list](escape.md), work for every allowed list. Each also produces a genuine scalar jump by itself on a nearby wall. These are claims about every size minimizer, with no architectural constraints.

## Masks in an optimum

There are $G$ maxima and $`2^G`$ distinct vertex forms. Since every vertex wins on an open set, every form occurs among the $`2^G`$ formally frozen affine outputs. Thus these are bijective with the vertices, even with biases allowed. At any price the masks compatible with actual signs (either bit allowed at a tie) form a coordinate subcube. Every such mask gives a winning vertex by direct evaluation. Conversely, approach the price through prices where a given winning vertex wins uniquely. Its single mask must be used there, hence is compatible by continuity. So the subcube consists of **all** winning vertices. In particular a face with $`2^a`$ vertices ties exactly $a$ comparisons in every optimum. This identifies a mask set with a geometric face, independently of which graph exposes it.

We use a fact about coordinate subcubes. When two nonempty disjoint subcubes form a subcube by union, the two have the same free coordinates. Indeed if one coordinate is free on the first, flipping it preserves both that subcube and the union. The involution therefore preserves the second one too. Reverse the roles. See [Facets.lean](Facets.lean).

Fix a front tuple of intervals. Fix all but one polygon at vertices and let the remaining block $j$ be completely tied. The resulting $`2^b`$ winners give a subcube with $b$ free labels. Change a fixed vertex in a different block to an adjacent one. The two subcubes are disjoint and their union is itself a subcube, exposed by using the edge in that other block. All these prices exist by surjectivity and scaling inside the front tuple. The $b$ free labels therefore agree. Connectivity around each polygon proves independence of all other vertex choices. Distinct blocks have disjoint free labels. With all other choices consistent the two corresponding faces intersect in just one vertex, whereas a shared free bit would give a second common vertex by flipping.

## Moving through a front turn

Change the interval on a single coordinate $i$ to its neighbor. At their shared endpoint $`F_i=\sigma\in\{-1,1\}`$ there is just one tied front label in the displayed graph. We claim we can set the other $`F_l`$ strictly inside $`(-1,1)`$ to keep block $j$ completely tied while all other blocks stay strict.

For the two columns of this block, the row at index $l$ is

```math
v_l=\rho_l^{2j-2}(1,\rho_l).
```

Choose eight disjoint pairs of indices avoiding $i$, each with one member in the first nine and one in the last nine. Their index separation is at least $`m/2`$ for $`m\ge40`$. In each pair, express $`(1,\rho_i)`$ by affine interpolation or extrapolation on the two corresponding points. Each coefficient has magnitude at most two by the separation. The ratios of prefactors are at most $`(1+1/m)^m\lt3`$. Average the eight representations of $`v_i`$ and multiply by $`-\sigma`$. The resulting coefficients, zero elsewhere, have magnitude below $`6/8`$ and give the required remaining $`F_l`$.

Perturb in the two equations, still holding the endpoint fixed. Any other block's two coordinates can vary freely. Indeed after deleting row $i$, any four columns are independent. Otherwise a polynomial with at most four terms of degree at most $`m-1`$ has $`m-1`$ distinct positive roots. In the equality case for the degree its factorization has all $m$ coefficients nonzero, a contradiction. Thus finitely many proper hyperplanes can be avoided, giving strictness in all other blocks.

At this endpoint the displayed graph has exactly $`b+1`$ ties. Scale the vector of front values toward zero by a factor just below one, keeping $z=1$, and take the preimages on either side of the turn. This preserves every polygon winner set and resolves only the front tie. The two disjoint $b$-dimensional mask subcubes partition the endpoint cube **also in the competing optimum**, since the three sets of vertices are intrinsic. The flip argument identifies the same $b$ free labels across the turn. The product of the interval adjacency paths is connected, proving the assertion for all tuples.

When several blocks tie, each individual block face with the others fixed lies inside that face. Its free labels remain free. Disjointness and the exact count give precisely the union of their label sets.

## From free labels to scalar jumps

At the price selected in [the escape proof](escape.md), let $E$ be the exposed product face and $A$ its difference span. All ties, in every optimum, are the prescribed $R$ labels. Every assignment to these bits is realized by a vertex, hence strictly on a full-dimensional cell incident to this price. This gives even one common all-positive cell and one common all-negative cell.

Any tied gap form on a strict incident cell has gradient in $A$. Its full mask corresponds to a vertex of $E$ and is compatible throughout the relatively open exposing cone in $`A^\perp`$. With that mask frozen the gap therefore vanishes on this whole cone. A nonzero strict sign implies a nonzero slope, so the slope escapes every listed space. No additional price selection depending on the optimum is needed.

For any designated tied bit choose two vertices with opposite bits. Walk between them along edges of $E$ (the product of connected polygon graphs). Some edge changes the bit. Tilt the selected price infinitesimally to expose just that edge. There are two winning vertices and hence **exactly one** tie, at that very label. In a neighborhood all other comparisons are strict. The slot gap is a single affine form and the output is affine plus a constant times its positive part. The two gradients differ by the edge vector up to sign, so the constant and gap slope are both nonzero. The two strict sides have the same earlier slope, proportional to the edge, outside all the spaces. By taking arbitrarily small tilts the cells are incident to the original price. Equivalently the two masks of the edge differ only at this bit. Resolving the label permanently to either slot near this wall loses one of the scalar continuations. All signed paths have already been summed here.

Thus in any optimum the entire prescribed set witnesses actual scalar jumps, with a possibly different nearby edge per label. All $R$ comparisons tie together at the original price. We make no decomposition of one high-codimension jump into $R$ independent jumps.
