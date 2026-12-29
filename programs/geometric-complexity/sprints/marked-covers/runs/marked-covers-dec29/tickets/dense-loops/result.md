# All pair readings on short disjoint curves

**Author result for the complete graph.** For each $n\ge1$ use the [period-60 hyperbolic integral homology sphere](../based-plat/result.md#one-expanded-plat) from the chain of $n+1$ torus knots. It admits a triangulation with $\Theta(n^2)$ tetrahedra, bounded vertex stars and $n+\binom n2$ pairwise disjoint simple edge loops. The lengths in this construction are $2112$ for singles and $54824$ for pairs. All these choices depend on $n$ alone.

For a connected five-sheeted cover over this fixed base put $d=(5-\mathrm{tr})/4$ on each loop, with trace counting fixed sheets. Denote the single readings by $x_i$ and the others by $d_{ij}$. Then

```math
      \left(x,\left(\frac{x_i+x_j-d_{ij}}{2}\right)_{1\le i\lt j\le n}\right)
      \quad\text{ranges exactly over}\quad
      \left\{ \left(a,(a_i a_j)_{1\le i\lt j\le n}\right) : a\in\{0,1\}^n \right\}.
```

There are exactly $8^{w-1}$ isomorphism classes over the base per vector, with $w$ the least odd integer at least $\sum_i x_i$. This includes one class for the zero vector. The joint hull in these coordinates is the correlation polytope. Every score linear in these coordinates has the same maximizing vectors, with every tie preserved. The observation is exact on each cover and involves no random choices or approximation.

## Construction and proof

1. [Local readings on the expanded diagram](network.md) split each shared cap between two moving four-strand blocks. A reversal makes every pair adjacent once. Each interchange conjugates a block as a whole, with different conjugators allowed. A local word works for every relative position of the two triples. The inverse braid then restores the original diagram. No new generator values are chosen. This gives the exact based action dictionary at the original cuts and the required individual traces at the new windows.
2. [Triangulation and costs](grid.md) place a simple polygon for each word in its own straight window, cut a thick grid into prisms, double the exterior box and attach the preferred filling. The proof counts all grid steps, miter cuts, local face fans, filling pieces, collar subdivisions and final flags. It also gives a matching order lower bound from disjointness alone. The output lists use $O(n^2\log(n+2))$ bits with explicit indices. The constants are large.
3. [Replays and coverage](checks.md) include [the level and mark printer](layout.py), [action and geometry tests](verify.py), [local tetrahedra](mesh.py) and [the Lean proof of the schedule](Meet.lean). The full mesh is specified constructively. Only its local templates are materialized in the mesh tests.

## Comparison and dependencies

The source substitutions, classification, compact formulas, period and geometry enter as indicated in [the proof](network.md#which-family-and-which-action), at `b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1`. [The earlier endpoint words](../based-plat/short.md) control letter count. In the complete list each triple participates in $n$ readings and a common front point may be arbitrarily far from the participating ports. Here the braid moves all four strands together and the repeated uses are separated in height. It is essential that the pair word can use the first block's **current** anchor with the second block in any frame. The pair values need only be individually conjugate to the original values. The ordered list of actual permutations need not agree up to one relabeling.

[The graph surgery construction](../local-loops/routing.md) assumes the desired graph occurs as a subgraph of a bounded-degree host with a short ordered system of bypasses. The degree condition alone requires at least $n-1$ at a host vertex for the complete graph. Its proof uses a common circle direction and routes through a simply connected replacement region. Copying a vertex of that graph into many independent caps would require a new equality and fiber argument. The present construction just subdivides travel along physical strands and cancels the inserted braid. The cost remains quadratic if many pairs are discarded.

We use [the rotating disk lemma](../hyperbolic-loops/cap.md) at the same revision with $q=15$, independently of any general hyperbolization by drilling. Hyperbolicity here is inherited by isotopy from [one-filling](../one-filling/proof.md). The [linear diagram construction](../linear-diagram/proof.md) addresses the cost of an unmarked replacement. Even reducing that cost to linear cannot reduce the order of the number of tetrahedra supporting this complete set of disjoint loops.

## What is checked and what remains

[The historical fiber review](../check-fibers/review.md), [geometry review](../check-filling/review.md) and [period review](../check-period/review.md) confirm their own pinned claims. The composite basis change, short words in moving frames, disjoint embedding and bounded triangulation here require a separate review. The arithmetic and implementation checks are author checks. [Literature comparison](prior.md) records the earlier ingredients and open priority question.

A useful independent test would start with the geometric meridians of one eight-strand window, reconstruct their conjugators from the physical underpasses, and recompute a both-active reading and the padding-only fiber. On the geometry side, check the cap miter and the signed shear at a seam containing an upward underpass, including the two collar triangulations. An actual dependence on a common frame, an extra extension of a fixed top tuple, or unbounded cuts at a rim would reopen the claim. The result concerns representation of the marked responses and gives no lower bound for unrestricted algorithms.
