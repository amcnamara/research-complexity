# What the visible degree forces on the original inequalities

**Decision.** A nonzero visible degree over exterior windows is equivalent to a nonzero map on the selected union of negative faces alone. Every maximal flag of the visible negative body then has a nested certificate using the same physical rows, adding at most the allowed sublist length at each step. This gives a bound for every pair, but the certificate lengths are uncontrolled under redesign and the bound alone cannot improve the unrestricted floor.

Use [the attachment notation](attachment.md) and [the width test](blocks.md#an-exact-scaling-law-for-the-visible-degree). The bounded lifts $A,B$ have $b,a$ inequalities and $`U(A)=R=C+Q`$, $`W(B)=Q`$, $`q=\dim Q\gt0`$. Take any union $`Y=\bigcup_i B_{I_i}`$ mapping into $`\partial Q`$ with $`|I_i|\le h`$. Work with reduced homology over the same field throughout. All boundaries are relative. We can drop empty members of a cover.

## A single family of windows suffices

There exists a finite family of exterior windows in a single $q$-flat, depending only on $C,Q$, for which the two arrows below have the **same image** in degree $`q-1`$ for every such $Y$. The first space is the bar construction over these windows ordered by inclusion.

```math
 \mathop{\mathrm{Bar}}\nolimits_P X_P(Y)\longrightarrow Y
 \xrightarrow{W} \partial Q,\qquad
 X_P(Y)=\{(a',u)\in A\times Y:U(a')-W(u)\in P\}.
```

Here the comparison is between the composite and the last arrow. The first arrow, forgetting the window and positive coordinate, is split surjective on homology. For **any** family the composite factors through the last arrow, so no other exterior family can enlarge the image. In particular the least successful width in [the split test](blocks.md) is a statistic of the negative lift alone.

**Proof.** Let $`L=\mathrm{span}(Q-Q)`$. Choose $`c_0\in C`$, $`u_0\in\mathrm{relint}(Q)`$, and a small closed ball $E$ about zero in $L$ with $`u_0+E\subset Q`$. The convex body $`K=((C-c_0)\cap L)+E`$ has zero in its interior in $L$. For $`y\in\partial Q`$, put $`p=u_0-y\ne0`$ and let $`r(p)`$ be the boundary point of $K$ on the positive ray of $p$. It depends continuously on $p$ by radial projection. Then

```math
 x(y)=c_0+r(p)+p\notin C,\qquad x(y)+y=c_0+r(p)+u_0\in C+Q.
```

For the first claim the ray has passed $K$ in the slice. For the second use the ball margin at $`u_0`$. This handles $C$ of smaller affine dimension as well. The continuous image of $`\partial Q`$ under $x$ is compact and has positive distance from $C$.

Take a fine finite triangulation of $`\partial Q`$ so the oscillation of $x$ on each simplex is smaller than this distance. For each nonempty simplex $`\sigma`$, let $`P_\sigma`$ be the convex hull of $x$ at its vertices. These polytopes miss $C$, lie in $`c_0+L`$ and meet $`R-Q`$. They are nested under face inclusion. At each vertex $y$ choose a point of $A$ over $`x(y)+y`$ and extend affinely on simplices to $`a(y)`$. Convexity gives $`U(a(y))-y\in P_\sigma`$ for $`y\in\sigma`$. These choices are for a homotopy comparison only. No size or computational guarantee for a triangulation or a section is used.

Triangulate $Y$ compatibly with the inverse images of the boundary simplices, by finite polyhedral refinement. Each nonempty simplex $`\tau`$ has a smallest $`\sigma(\tau)`$ containing $`W(\tau)`$, by intersection. The assignment $`\tau\mapsto P_{\sigma(\tau)}`$ preserves inclusions, allowing coincidences. The compatible maps

```math
 \tau\longrightarrow X_{P_{\sigma(\tau)}}(Y),\qquad
 u\longmapsto (a(W(u)),u)
```

give a bar map whose composite into $Y$ is evaluation on the bar construction of the simplices of $Y$. Evaluation is a homotopy equivalence, by the barycentric subdivision comparison in [the shell proof](attachment.md#geometry-of-a-witnessing-flat). This proves the assertion, simultaneously for each union with the **same** windows. The empty union is immediate.

## Lifting a flag through selected intersections

Suppose now that $`W|_Y`$ induces a nonzero map in reduced degree $`q-1`$ into $`\partial Q`$. Let $N$ be the nerve of the selected faces $`B_{I_i}`$. For each nonempty simplex $`\sigma`$ put

```math
 J_\sigma=\bigcup_{i\in\sigma} I_i,\qquad
 G_\sigma=\text{least face of }Q\text{ containing }W(B_{J_\sigma}).
```

This face is nonempty and proper. The convex image lies on the boundary and in a supporting facet at any relative interior point of the image. Increasing $`\sigma`$ can only decrease $`G_\sigma`$. Thus the assignment defines a simplicial map from the barycentric subdivision of $N$ into the order complex of nonempty proper faces of $Q$, realized by their barycenters.

The map is nonzero on top target homology. Indeed, on the subdivided nerve choose one point of each nonempty common face of the cover of $Y$ and interpolate affinely on chains. The result maps into $Y$ and is the homotopy equivalence of [Bauer et al., Theorem 3.1](https://arxiv.org/pdf/2203.03571v6#page=18). For each chain, its image after $W$ and the barycentric map just defined lie in the face associated with the **smallest** simplex in the chain. Straight interpolation gives a homotopy in $`\partial Q`$.

Restrict first to the subdivision of the $`(q-1)`$-skeleton of $N$. Inclusion is surjective on $`\widetilde H_{q-1}`$ by simplicial chains, so the restricted map is still nonzero. It must hit an interior point of every maximal simplex of the target subdivision, since missing any point of a sphere kills the map. Each such point therefore lies in the image of a nondegenerate $`(q-1)`$-simplex on the source side. This argument includes $`q=1`$ with the two points of $`S^0`$.

Consequently for **each** maximal flag $`G_1\supsetneq\cdots\supsetneq G_q`$ of nonempty proper faces of $Q$, in increasing codimension, there are selected indices $`i_1,\ldots,i_q`$ with

```math
 J_0=\varnothing,\qquad J_s=\bigcup_{j=1}^s I_{i_j},\qquad
 1\le |J_s\setminus J_{s-1}|\le h,\qquad
 G_s=\text{least face containing }W(B_{J_s}).
```

Indeed the chain uses simplices of cardinalities $`1,\ldots,q`$, and each strict change of visible face must add at least one previously unused row. For $`s=q`$ the common face maps onto the specified vertex. Intermediate images need only have the claimed **least containing face**. No simplicity, distinct normals, unique preimages or preservation of the entire face is assumed.

## Pricing reused rows

Let $`m_s=|J_s\setminus J_{s-1}|`$ for one chosen certificate per flag and write $`m=\sum_s m_s`$, all dependent on the flag. Consider the set of permutations of the original $a$ negative rows in which every $`J_s`$ is a prefix set, with arbitrary order within each increment. Two distinct flags cannot have a common permutation. At a differing codimension their prefix sets would be comparable by inclusion. Their least containing faces would be comparable by reverse inclusion and would therefore agree by equality of dimension. Counting these disjoint sets gives

```math
 \sum_{\text{flags of }Q}
       \frac{(a-m)!\,\prod_{s=1}^q m_s!}{a!}\le1 .
```

This is the classical [Lubell permutation method](https://doi.org/10.1016/S0021-9800(66)80035-2) applied to nested certificates with possibly different prefix lengths. No randomness is charged. Every face of codimension $`1\le c\le q`$ lies in a flag. Choose one resulting label set per such face. They form an antichain for the same reason. Their sizes lie between $c$ and $`\min(ch,a)`$. The same permutation count on this one level gives

```math
 \#\{\text{codimension }c\text{ faces of }Q\}
 \le M(a,c,h):=\max_{c\le j\le\min(ch,a)} \binom aj .
```

In particular every bounded real exact pair for correlation with $`q\gt0`$ satisfies, for its least successful width $h$,

```math
 b\,M(a,q,h)\ \ge\ b\,|\mathrm{vert}(Q)|\ \ge\ (3/2)^n .
```

The last inequality uses the [vertex translate comparison and ordinary lower bound](attachment.md#row-price-and-loss-under-redesign). The degree witness for this $h$ exists by the inverse facets of $Q$. For $`q=0`$ one has the ordinary bound directly on $b$. These statements apply anew after full redesign. For unbounded virtual lifts use same-cost bounded representatives as justified there, measuring the label statistic of the chosen bounded lifts. The two real inequality counts remain priced. Neither a given $h$ nor previously chosen labels are required to survive a change of presentation.

## Controls and scope

* On a $q$-simplex with its own inequalities and the full boundary, $`a=q+1`$ and $`h=1`$. All increments are one. There are $`(q+1)!`$ flags, saturating the permutation count. Each rank saturates the binomial bound.
* Projected point coverage alone does not give the flag argument. Over a square take its product with an interval, project away the interval, and select the two horizontal edges at height zero and the two vertical edges at height one. Each is a common face of two original facets. Together they project onto the whole boundary, but the four components are disjoint and the degree is zero. No selected intersections give the vertex step.
* For the separate control $`C=Q=[0,1]^r`$, $`R=2Q`$, use the two identity descriptions at $`4r`$ rows total. The full boundary has $`h=1`$, with $`2^r r!`$ flags. The fraction of permutations used is $`2^r/\binom{2r}{r}\le1`$. Already the binomial factor for the vertices is at least $`2^r`$. At $`r=D=n(n+1)/2`$ this exceeds the numerical right side of the correlation test even before accounting for $b$. This is a check on the inequalities alone. It does not supply an exact pair for correlation. Nothing here forces the negative boundary to have a distribution of ranks giving a stronger price. The [split test](blocks.md) further shows why a short-sublist condition is unstable.

The [published flag comparison](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` already uses the incomparability of distinct image flags lifted through whole preimages. The extra hypothesis used here is nonzero degree on a **selected union**, and the cost tracked is the number of new marked rows per step. [Rörig and Sanyal, Definition 2.4](https://arxiv.org/pdf/0908.0845#page=3) require combinatorial isomorphism for a preserved face and the full preimage condition for strict preservation. Neither is presumed here. I searched published evidence for flag lifting and checked the latter paper's primary definition and the local citation links for arXiv 0908.0845 and DOI 10.1016/j.aim.2011.09.004. Those links lack an S2AG corpus ID. The [search limitations](maps.md#verification-and-prior-art) apply. Priority is open.

[Flags.lean](Flags.lean) verifies the disjoint-event count given comparable prefixes and separated traces, and the one-level capacity using Mathlib's LYM inequality given the certificates and length bounds. Use the [same pinned invocation](maps.md#verification-and-prior-art) with `Flags.lean`. The two results report `propext`, `Classical.choice` and `Quot.sound`. The topology, flag existence, factorial event sizes, translation bound and controls above are hand arguments. This is author evidence, with no independent review.
