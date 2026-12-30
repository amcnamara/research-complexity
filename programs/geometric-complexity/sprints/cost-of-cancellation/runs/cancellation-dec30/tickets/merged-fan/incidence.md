# Local incidence forces a cost or many wall pieces

Fix **any** edge $e$ of the correlation polytope $`C_n`$ of dimension $`D=n(n+1)/2`$. Write $`K_e`$ for the closed cone of prices making both endpoints optimal. It is pointed since the singles and pairs span all dimensions by the zero, singleton and doubleton words. All logs below are binary.

**Result.** Suppose $`C_n+Q=R`$. For each edge $f$ of $R$ with summand $e$ consider one and the same real lift of $R$ with $b$ inequalities. In the affine hull of the lift take the inequalities tight throughout the preimage of $f$. Write $`a_f`$ for their number and $`c_f`$ for the rank of their normals. Then

```math
 \log_2\left(\sum_{f\mapsto e}\binom{a_f}{c_f}\right)
 +\frac D2\log_2(b/D)
 \ \ge\ \frac D4\log_2 D-O(D).                                   \qquad (4)
```

In particular **$`b=\Omega(D^{3/2})`$** if even one edge has both of these properties with uniform constants along the family.

1. At most $`2^{O(D)}`$ projected negative vertices win uniquely somewhere on its open wall. This holds, for example, if $Q$ has a lift with $`O(D)`$ inequalities, since each projected vertex pulls back to a distinct face determined by tight rows.
2. The positive lift has independent tight rows over each witnessing edge after discarding redundant inequalities. This holds for an ordinary simple polytope extension. More generally $`\log_2\binom{a_f}{c_f}=O(D)`$ throughout this one family of preimages suffices. For example, if $`b\le D^{3/2}`$, excess $`a_f-c_f=O(D/\log D)`$ suffices by $`\binom{a_f}{c_f}\le b^{a_f-c_f}`$.

These are restrictions on the pair. No conversion of arbitrary lifts to simple ones at low cost is assumed. The proof counts both terms at the same prices. It also gives the following unconditional **tradeoff** for exact signed scalar graphs. Remove biases by scaling along rays as in [the contraction argument](adjacency.md#what-is-being-merged) if needed. For $G$ physical binary maxima and $`M_e`$ refined facets witnessing $e$ in the resulting homogeneous graph,

```math
 \log_2 M_e+\frac D2\log_2(G/D)
 \ \ge\ \frac D4\log_2 D-O(D).                                  \qquad (5)
```

At $`G=O(D\log D)`$, **every** edge therefore has at least $`2^{(1/4-o(1))D\log_2 D}`$ witnesses in one graph. The bound counts different full-dimensional pieces of that one wall, even if the same gate supplies the jump each time. The averaging bound on the refined cells cannot discard this multiplicity.

## Many larger faces at a prescribed edge

By [the join construction](edge.md#an-exposed-join-at-any-two-words), every nonempty face of $`C_{n-2}`$ gives a different face of $`C_n`$ containing $e$. Use (2) there with $`L=1`$, $`\eta=0`$ and $B$ the exact support of the smaller polytope, nonnegative because it contains zero. The base winners are exactly the desired face's generators.

Apply the [ordered-prefix argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` on these $`n-2`$ bits. For clarity put $`t=\lfloor(n-2)/2\rfloor`$, $`m=n-2-t`$. Choose one independent permutation of the $m$ payload bits per selector. Give a word the square of its payload weight, minus the odd position costs of its selected payload bits summed over all active selectors, minus $`(m^2+1)`$ times the square of the selector weight minus one **inside** the square. Equivalently, with selector weight $u$ the last term is $`-(m^2+1)(u-1)^2`$. Ignore the additive constant when making a linear score. At $`u=1`$ precisely the prefixes attain zero because the first $k$ odd costs sum to $`k^2`$. Other selector counts lose strictly. The winners recover each permutation one new bit at a time.

Thus $`K_e`$ has at least $`(m!)^t`$ nonempty faces. Indeed a face of $`C_n`$ containing $e$ gives the subcone cut out by equating all its vertex scores to the score of an endpoint. These are supporting equalities on $`K_e`$, and prices exposing the face exactly distinguish the subcones. We have

```math
 t\log_2(m!)=\tfrac14 D\log_2 D-O(D).
```

The order idea is credited to the cited candidate, with the triangular-height precedent in [Castillo and Ferroni, v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6). The localization here uses the two freed selector positions for **any** endpoint pair.

## Counting the pieces of a cover

Consider a finite cover of $`K_e`$ by closed polyhedral cones, each contained in $`K_e`$. Every face of $`K_e`$ is represented by some face of a covering cone. Pick a point in its relative interior and a cone covering the point. The smallest face of that cone through the point lies in the original face since the latter is cut out by supporting equalities. Its relative interior stays in the relative interior of the original face, since all remaining inequalities are strict at the chosen point. This assigns different original faces to different cone faces even when the cover overlaps.

A pointed cone of dimension at most $`D-1`$ cut out by $s$ inequalities with free equations has at most

```math
 U_D(s)=1+2^{D}\sum_{j=0}^{\lfloor(D-2)/2\rfloor}\binom{s}{j}
```

nonempty faces. The zero cone is immediate. Otherwise take a bounded transverse section by a linear functional strictly positive away from zero. It has dimension $`d\le D-2`$ in its affine hull. The apex accounts for one extra face.

Here is the dimension dependence using [Seidel's upper-bound proof, pp. 115–116](https://graphics.stanford.edu/courses/cs268-16-fall/Notes/upper_bound_theorem.pdf#page=1) ([1995 publication](https://doi.org/10.1016/0925-7721(95)00013-Y)). In a simple section orient by a linear functional separating all vertices. At each vertex at least half of its $d$ incident edges point up or at least half point down. Those edges span an incident face on which this vertex is the unique minimum or maximum, by the simplicial tangent cone. That face is specified by at most $`\lfloor d/2\rfloor`$ retained tight facets. Count two extrema per such specification and at most $`2^d`$ faces through each vertex. This gives the displayed upper bound, also valid at dimension zero.

For a nonsimple section use small generic right-side perturbations in the section's affine hull, after removing redundancies. Interior and boundedness persist. For all sufficiently small perturbations, every simultaneously tight row set in the new section was tight somewhere in the old one. Otherwise use a fixed offending subset along a sequence tending to zero and take a limit. The sections are uniformly bounded since the system of recession directions is fixed and trivial, as is also seen by normalizing a putative unbounded sequence. Hence each new normal cone is contained in an old one, by the active-row description. The new fan refines the old fan, so there are at least as many faces. Indeed each old cone interior contains a point of a new cone interior of the same relative dimension, taking relative interiors and avoiding smaller cones. A new cone meeting that interior in its own relative interior is contained in the old cone by the supporting equalities. This perturbation is only a counting device for the section. It grants no simplification of the actual lift.

For $`s\ge D`$ the binomial estimate gives

```math
 \log_2 U_D(s)\le (D/2)\log_2(s/D)+O(D).
```

For instance bound the sum through $`k=\lfloor D/2\rfloor`$ by $`(s/k)^k(1+k/s)^s`$ using the binomial expansion. No constant raised to a growing power is dropped without accounting for it.

## The positive lift

The cones of the witnessing edges $f$ of $R$ cover $`K_e`$. They are contained in it by the face-of-a-sum rule. They cover a dense subset of the open wall by avoiding ties of distinct projected negative vertices as in [the witness bijection](edge.md#from-a-list-to-adjacencies). Take closures. Their number is the number in condition 1.

Work in the affine hull of the lift $Z$, translating its origin as needed. At a relative-interior point of the entire preimage of $f$, the active normals are exactly the $`a_f`$ rows in (4). The normal cone there is their nonnegative span by the polyhedral normal cone formula, valid with unbounded fibers. Its inverse image under the transpose of the linear part of the projection is the closed normal cone of $f$. Indeed a pulled objective maximizes at that interior point exactly when it maximizes throughout the preimage, whose image is $f$.

Cover the nonnegative span by cones on independent bases of $`c_f`$ of those rows. A conic combination of minimal support uses independent rows, since a dependence can be subtracted up to a first vanishing coefficient after orienting its sign. Complete this independent set to a basis with zero weights on the extra rows. There are at most $`\binom{a_f}{c_f}`$ bases, and in the span a basis cone needs just $`c_f`$ inequalities. After pulling back to prices it still needs at most $b$ inequalities with equations free, and lies in $`K_e`$. The number $b$ is at least $D$ since $R$ has full dimension and the normal cone over a vertex contains the injective pullback of a full-dimensional cone. The cover bound now gives

```math
 (m!)^t\le U_D(b)\sum_{f\mapsto e}\binom{a_f}{c_f},
```

proving (4). Counting actual independent bases instead of all subsets is valid. For simple bounded extensions use the definition of [Kaibel and Walter, v2](https://arxiv.org/pdf/1311.3470v2#page=2) ([journal edition](https://doi.org/10.1007/s10107-015-0885-2)). The active normals of any face form a subset of those at one of its vertices and are independent. Simplicity of $R$ itself is a separate sufficient condition for covering each witnessing edge cone by one piece with at most $D$ inequalities.

## The scalar graph

Apply the same closed-cover argument to the refined facets between the two labels. Each is contained in $`K_e`$ and the [adjacency proof](adjacency.md#what-is-being-merged) gives density in the open wall. Each is cut out by one full cell's at most $G$ inequalities and its facet equation. The homogeneous cells are cones. Also $`G\ge D`$ because the linear parts of the physical hinge comparisons after eliminating affine gates span every gradient difference, and the vertices affinely span the display. It follows that $`(m!)^t\le M_e U_D(G)`$, giving (5). For exact graphs with biases one can instead section their actual, possibly unbounded facets by a sufficiently large box so as to retain one witness in each original face. The main bound (5) only needs the homogeneous graph.

## Why the lift hypothesis matters

Consider the join of a segment and the permutahedron of permutations of $`(1,\ldots,k)`$ in independent affine layers. Its dimension is $`d=k+1`$. Take zero common summand. The segment has just one witness, but at least $`k!`$ larger faces contain it, one for each base vertex. Nevertheless the positive side admits $`O(k\log k)`$ inequalities by [Goemans, Theorem 3 and the sorting network bound](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). Scale that bounded lift by a nonnegative base weight and give the endpoint variables nonnegative weights summing with it to one. This adds at most three inequalities. Equations scale the output and impose the weight sum. The lift has $`O(k\log k)`$ variables, constant-size comparator coefficients and $`O(k\log^2 k)`$ sparse indexed bits. The scalar also uses $`O(k\log k)`$ maxima by sorting prices and comparing the base score with both endpoints. Each comparator takes one binary maximum, the sum minus that maximum for the minimum, and constant wires. The sorted pairing maximizes by swapping inversions. Depth is bounded even by the comparator count. This uses the established sorting network size theorem, with no uniform printing requirement.

Replacing the lift basis sum by the number of witnesses alone in the general cover estimate would allow only $`2^{O(d\log\log d)}`$ faces in this example. The count fails on this nonbinary but tractable family. On the scalar side the same example forces many refined pieces even though the target adjacency is unique. The missing implication for correlation is a simultaneous bound on the cover multiplicities in (4) or (5) after arbitrary redesign. A cheap lift for $Q$ costing $`O(D\log D)`$ can already describe more projected vertices than condition 1 permits. A low average number of refined facets gives no such bound.

These are author deductions. The cone and lift arguments have no formal or independent verdict here.
