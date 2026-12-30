# Two bases on every closed walk

**Candidate.** Consider the [fixed sections](sections.md) of one strict triangular representation. A chamber is a full-dimensional cone of their common normal fan. In a closed walk from chamber to neighboring chamber, cross one common facet per step. Record the oriented section edge vectors at $`s=0`$, with repetitions, and let their rank be $r$. Then there are $r$ **distinct physical comparison indices** with two steps each, such that

* both steps have that index as their first changing comparison, with opposite changes,
* either choice from each pair gives a basis of all the crossed directions.

In particular there are at least $2r$ steps. Unless the walk is empty there are two parallel steps. More generally after quotienting by **any** subspace, either all steps vanish or two nonzero images are parallel. Equal fans by themselves would permit the three-edge walk around a triangle.

## Proof with ties

Use the row order of (1) in [the section calculation](sections.md#fixed-sections-and-signs), stopping before the final coordinate. On a chamber use its interior signs and put bit one for a strictly positive comparison, zero otherwise. This convention for the proof never removes a tied optimizer. An identically tied row contributes the zero linear form on the chamber.

On a step $e$ write $`a_e`$ for its nonzero section edge vector. The facet spans $`a_e^\perp`$. The first row whose **sign** differs exists by the full preimage characterization in the section proof. Its input form is identical on the two chambers, since all earlier hinges use the same branches. The form cannot be zero on either interior, so its sign changes strictly and it vanishes along the facet. Thus this row is also the first differing bit, with index $`j(e)`$. Its input gradient is a nonzero multiple of $`a_e`$ on both sides.

Write $`g_i(e)`$ for the gradient of comparison input $`z_i`$ in the starting chamber of step $e$. The following facts also hold for later rows and simultaneous flips.

1. On a step the two gradients of the same row differ by a multiple of $`a_e`$ by continuity. The difference is zero if $`i\le j(e)`$ by the common earlier bits.
2. Whenever bit $i$ changes, the input vanishes on the facet. Its starting gradient is a multiple of $`a_e`$, possibly zero if the starting chamber was tied.
3. For any subspace $U$ containing the directions of all steps with $`j(e)\lt i`$, the vectors $`g_i(e)`$ have one common image modulo $U$ along the walk. Sum the local changes in the first fact along the walk.

Take a step $e$ with smallest $`i=j(e)`$ among steps outside $U$. Its gradient at row $i$ is nonzero modulo $U$. Closure forces an opposite change of this bit somewhere, say at $f$. By facts 2 and 3 the direction of $f$ is outside $U$ and parallel to the direction of $e$ modulo $U$. As $`j(f)\le i`$, minimality gives $`j(f)=i`$. Moreover every outside step of this first index is parallel modulo $U$ to $`a_e`$. This proves the quotient assertion.

Start with $`U=\{0\}`$ and at each iteration enlarge it by the line of $`a_e`$. The opposite step enlarges it to the same space. The next index must be strictly larger, since this extension absorbs every remaining step of the current index. Each iteration gains one dimension until the whole span is reached. This proves the two bases claim, even for a walk revisiting chambers. Replacing zero by any fixed section parameter preserves each edge direction by (4).

## Actual scalar winners

Take any cycle of $L$ successive scalar winner changes through edges of $P$ exposed at **positive support**. A traversal uses the successive open winner regions and passes through the relative interiors of the prescribed edge cones. One can insist on a finite walk as above in every representation. Choose tie prices generically inside those relative interiors. A positive target wall is covered by section walls by (1), and the intersections of distinct wall hyperplanes have lower dimension there. Cross using adjacent chambers, keeping all incident comparisons that change together. Inside a winner region join the crossings by generic polygonal paths. The open region is convex, and lower-dimensional intersections can be avoided. This procedure also works in arbitrarily small open neighborhoods of a prescribed such traversal by subdividing the connecting paths. At a nongeneric tie the whole exposed face remains as in (3). The step counts apply to facet traversals, without assigning an order to simultaneous events at a higher-codimension tie.

Call a step **silent** if the scalar winner stays fixed. Its section edge has zero increment by (4). Every other step is parallel to its actual target change. Let $q$ be the rank of the $L$ target changes and $H$ the number of silent steps. Then

```math
 r\ge q,\qquad H\ge 2q-L,\qquad
 \#\{\text{distinct first indices on silent steps}\}
 \ge q-\lfloor L/2\rfloor .                                     \qquad (5)
```

Indeed at most $`\lfloor L/2\rfloor`$ of the $r$ disjoint pairs can have both steps changing the answer. The remaining pairs supply independent silent directions as well. Pairwise nonparallel target changes force $`H\ge1`$ even when (5) is vacuous. Equivalently, retaining one section edge per distinct unoriented direction leaves a forest. These are constraints on a common refinement. They persist after changing all real coefficients, the projection, the order and the graph. From an arbitrary signed graph use the extra last row of the review so the first indices count original physical maxima. In the bounded absolute error model over all real prices the conclusions apply to its homogeneous limit.

## A full rank cycle for correlation

Let $`n\ge3`$, $`D=n(n+1)/2`$ and take the $D$ correlation vertices belonging to singleton and two-element subsets, together with the all-ones vertex. The first $D$ vectors form a basis by the pair coordinates followed by the single coordinates. The sum of singles minus the sum of pairs equals one at these $D$ points and equals $`n-\binom n2\ne1`$ at the last. Thus the $`D+1`$ points are affinely independent.

Any two distinct nonzero binary words $x,y$ give a positive exposed edge. The negative product of the Hamming distances to $x$ and $y$ is zero exactly at them. It is quadratic on the cube and subtracting its value at the zero word makes it a linear price on correlation coordinates with strictly positive maximum. This exposure also appears in [the scalar adjacency calculation](../scalar-records/adjacent.md). Every cyclic order of the chosen points is admissible. Its differences span dimension $D$, since partial sums give all displacements from the first point. Consequently **every** representation has at least $`D-1`$ silent crossings with at least $`\lfloor D/2\rfloor`$ distinct first indices on such a traversal. The charged physical comparisons can also perform the visible changes. No addition to the known order $`D\log D`$ bound follows.

## A simultaneous sharp control on a binary matching projection

For $`m\ge3`$, use labels $`0,\ldots,m`$ on both shores with the diagonal edges and both directed off-diagonal entries between zero and each other label. The only perfect matchings are the identity and the $m$ swaps with zero. Reading entries $`(0,i)`$ for $`1\le i\le m`$ gives $`P=\mathrm{conv}\{0,e_1,\ldots,e_m\}`$. Every nonempty subset of the $m$ nonzero vertices is a positive tie at a price which is one on the subset and zero elsewhere.

Compute successive maxima of $`u_1,\ldots,u_m`$, finally comparing with zero. The $m$ maxima are optimal. For any real signed graph the gradients of its exact homogeneous answer lie in the direct linear readout plus the span of the raw rows entering the comparisons, by induction after writing each maximum as a hinge plus a linear combination of available signals. This span needs dimension $m$ since every vertex wins on an open set. The same argument covers the homogeneous limit of bounded error. There are linearly many wires, constant-size integer coefficients and depth $m$.

**One graph attains equality in the crossing bound for every cyclic order** of the nonzero winners. For $`j\ge2`$ the bit tests whether $`u_j`$ beats the previous maximum. The last successful index wins, with default one. All these sign patterns and single-bit adjacencies occur near the all-ones price. Start at $`u_1=1`$ and add the desired small positive, negative or zero gap to the preceding maximum to set each subsequent price. These are continuous invertible triangular coordinates. The final comparison with zero stays strict.

Use the all-off chamber for winner one, and only bit $j$ on for winner $`j\ge2`$. Between two nondefault winners first turn the destination on and then the starting bit off. The larger index wins between these steps. Exactly one step is silent and the other crosses their actual tie, with no third winner. Moving to or from one takes a single visible step. Each cycle therefore has $`L=m`$, $`q=m-1`$, $`H=m-2`$ and uses the same $`m-1`$ comparisons in all orders. No extra maximum is needed for the forced silent steps.

## Formal scope and comparison

[Walk.lean](Walk.lean) takes finite-dimensional geometric observations as hypotheses on an abstract cyclic sequence of edge vectors, sign bits and input slopes. `mate` proves the opposite step outside an arbitrary subspace at the first escaping index. `spans` proves each orientation of the first changing bit spans the entire walk. `twiceRank` proves the length bound. Lean 4.19.0 at trust zero reports only `propext`, `Classical.choice` and `Quot.sound` for these declarations. The local geometric hypotheses, successive basis selection, (5), realizability and examples are hand arguments.

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/cap-sections
(
  cd lean &&
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" &&
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Walk.lean"
)
```

[Masden, Theorem 14 and Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) treats signs and, under genericity and supertransversality for the dimension statement, their zeros. The [local facet argument](../merged-fan/adjacency.md) already charges an individual adjacency by its first change. The walk argument tracks the comparison gradient modulo the span of earlier steps and pairs opposite changes without assuming one flip per facet. A gate may serve many different pairs across walks. Priority is open.
