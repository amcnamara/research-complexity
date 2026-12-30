# What can be shared around a cycle of ties?

GLUE · [Faces](../../../../../../OBLIGATIONS.md) · Candidate results and a failed transfer

**Decision.** One negative optimizer can serve a whole tied face. The incidences of all such responses carry the target face topology, even after subdivision. A discrete label that must return unchanged around several loops is an extra observation. On matching, changing a fixed readout can destroy every such choice while leaving both support functions unchanged. Counting how often a full optimizer can be reused also fails, even on the entire bounded integer box.

| Observation | Finding | What is priced |
|---|---|---|
| Same lifted negative point for both endpoints, positive marks reused at shared vertices | [Two, zero or six sections](pairs.md) on the same matching target. The two nontrivial systems have identical individual loop spectra. Allowing distributions restores a section. | A prescribed reading. Each pair costs $`O(s+1)`$ inequalities. |
| Direct edges between all endpoint fibers | [Exact partition minimum](edges.md) for permutation data. [The matching family](matching.md) forces $`4\cdot2^s`$ subdivided edges for either prescription even at equal projected vertex multiplicities. | A cost of keeping the prescription. The scalar takes exactly $`s+4`$ binary maxima. |
| One optimizer at two distinct price rays | [One planar addition](box.md) prevents reuse within seven of optimal for **every** pair of distinct rays in an integer box. A limited removal may occur after the addition. | Sharp order $`\Theta(D\log(M+1))`$ for minimum inequalities and separately for minimum physical binary maxima achieving this separation in dimension $`D\ge2`$ at height $`M\ge1`$. The scalar difference does not change. |
| Entire optimizer faces or full comparison records, permitting intermediate ties | The map to target faces preserves the homotopy type of every downward closed family, as shown below. | At most $`2^b`$ simultaneous blocks for $b$ positive inequalities, or $`3^G`$ homogeneous records for $G$ binary maxima. The proof supplies no polynomial enumeration. |

The tests are deterministic. All pairs and circuits are fixed before the prices. No tie-breaking oracle is assumed. Verification, earlier results and unresolved priority are [separate](comparison.md).

## What persists under arbitrary refinement

Write $`\mathcal F(P)`$ for the poset of nonempty faces, including $P$, ordered by inclusion. The order complex has one vertex per poset element and a simplex for each nonempty chain. Take any collection $I$ of faces closed under nonempty subfaces. A union of selected edges and their endpoints is one example.

**Claim.** In either model below the map sending a response to its scalar maximizing face induces a homotopy equivalence of the order complex over $I$ with the order complex of $I$. Over one face and all its subfaces the response complex is contractible. The same maps work for nested collections, so the homology maps commute with adding faces. This concerns the full inverse images. Discarding arbitrary records or affixing extra marks can change the conclusion.

### Two lifts

Let $`P+Q=R`$ with arbitrary real nonempty polytopes and affine surjections from polyhedra $`K,J`$ onto $`R,Q`$. For a price $u$ the response block is the product of the preimages of $`F_R(u)`$ and $`F_Q(u)`$. Optionally intersect **every** block with the condition $`r-q\in P`$ on its images. This enforces actual target optimizers. No cheap inequality description of this extra condition is presumed.

In both conventions the distinct blocks ordered by inclusion are exactly indexed by $`\mathcal F(R)`$. Indeed if $`F_R(u)\subseteq F_R(v)`$ then $`F_P(u)\subseteq F_P(v)`$ and $`F_Q(u)\subseteq F_Q(v)`$. Add any two winners at $u$. Their sum wins at $v$, so their two deficits there must each vanish. Conversely every point of $`F_R(u)`$ has a valid decomposition into winners at $u$, and every such decomposition lifts. Thus projection onto the positive output recovers the whole indexing face, even with validity imposed. The block label $`F_P(u)`$ is therefore well defined. The blocks are convex. Incident blocks meet in the block of the intersected positive faces whenever those faces intersect, by maximizing at $`u+v`$. Unbounded fibers cause no loss. Pullback to $K$ injects the positive faces into lifted faces with distinct active sets of defining inequalities, proving the count.

### Signed scalar computation

Take any acyclic circuit of signed real affine gates and $G$ physical binary maxima computing $`h_P`$ to bounded absolute error on **all** real directions. Evaluate at $tu$, divide by $t$ and let $t$ go to positive infinity. Induction on gates removes all biases with the same graph and yields $`h_P`$ exactly. The claim is about these homogeneous comparison records. It need not hold for the biased records of an approximation on a finite grid.

The three signs of each slot difference give a complete polyhedral fan. Start with the whole space and process maxima in dependency order. Each new slot difference is continuous and linear on each previous cone, so its two closed half-cones give compatible cuts on common faces. Retain all faces and identify duplicates. A relative interior with the previous record splits into at most three nonempty relative interiors, one per sign, including the case of an identically zero comparison. Indeed the sign regions there are relatively open convex sets in their respective spans. Thus the bound counts a shared gate once. On a final cone $`h_P`$ is linear. Each target vertex has nonnegative linear deficit there, so this deficit is either strictly positive throughout the relative interior or zero on the entire cone. The record therefore labels a whole target face. Order the record cones by **reverse inclusion** so labels are order preserving. The lift model gives the same setup using the normal fan of $R$.

### Principal inverse images

For either fan, quotient by its common lineality. This leaves the labels unchanged. Each direction in the lineality and its negative belong to every cone, forcing zero width of $P$ there. For $`F=P`$ the full inverse image has a greatest element, the minimal cone. Otherwise consider

```math
U_F=\{u:F_P(u)\subseteq F\}.
```

This excludes zero and is star-shaped about any direction exposing exactly $F$. Along the open segment to that direction the winners are the intersection of the endpoint faces, hence exactly the starting winners. Positive rescaling preserves membership. On the quotient unit sphere the normalized segment gives a contraction.

Intersect the pointed fan with that sphere and subdivide by chains of nonzero cones, choosing an interior ray in each and coning off the subdivided boundary. In this subdivision the largest cone by ordinary inclusion with positive barycentric weight contains the point in its relative interior. A point belongs to $`U_F`$ exactly when that cone has label contained in $F$. This property passes to larger cones. Delete all weights at cones lacking the property and renormalize the rest. At least the largest active cone survives. Linear interpolation of weights to this retraction stays in $`U_F`$ and agrees on simplex boundaries. Its image is the order complex over the subfaces of $F$. This proves contractibility.

For any $I$ as above the principal inverse images are unchanged at its elements. Now apply the finite poset theorem [Barmak, Theorem 1.2](https://arxiv.org/pdf/1005.0538v1#page=2), which even gives a simple homotopy equivalence. The ordinary homotopy conclusion also follows directly. Map each face vertex to a chosen point of its principal inverse image. Extend over each chain inside the contractible inverse image of its largest face, in increasing dimension. The two composites are homotopic to identity by the same extension over simplex prisms, using the corresponding principal ideals below and their inverse images above. On a response chain take the largest label as the bound. All boundary choices lie in the prescribed contractible set by nesting. Restriction of the original order map commutes with inclusions of ideals, as claimed.

### Meaning on a loop

Choose any one valid lifted pair at a price exposing each target vertex, reusing that choice on all incident edges. At a vertex these pairs exist and have the specified difference. Inside the inverse image of an edge and its endpoints the two chosen blocks connect by a chain of incident blocks. One can use at most $`2^b`$ blocks by taking a simple path. At each inclusion choose a common point and interpolate linearly inside each intervening convex block. This gives actual valid paired paths with the prescribed endpoint choices. A chosen price exposing exactly the edge can be visited too, by joining two such paths there. Intermediate prices are allowed. The proof does not keep one optimizer fixed for the entire walk. For records it gives incidence paths, without any optimizer output requirement. Contractibility over each principal ideal does **not** make a loop bounding an omitted face contractible in the smaller ideal.

The [direct-edge obstruction](edges.md) disappears at this level. A new cost argument needs an operation to which the scalar is committed, for example a lower bound on the size of one common refinement **generated by physical comparisons** beyond counting target faces. For optimizer reuse, the first distinct test is to require a removal with controlled lift size that still exposes a large mandatory family after the [planar summand](box.md) can be discarded. Shallow scalar removals and unrestricted lift removals have different guarantees.
