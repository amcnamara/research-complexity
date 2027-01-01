# A first contact can occupy a box on every polar facet

**Decision on [transfer](../../../../../../OBLIGATIONS.md).** The proposed simplex volume charge per first contact is false, even with a factor exponential in the dimension. This is an author counterexample to the charge. The universal comparison $`\log T_*(P)=O(V(P))`$ remains open. The expensive part of the example occurs earlier in the same chart sequence.

Take $`D=d+1\ge5`$ and $`P=\mathrm{conv}\{\pm e_i:1\le i\le D\}`$. Its polar facets are copies of $`[-1,1]^d`$. There is **one admissible sequence** of [Benchoufi v3, Theorem 5.14](https://arxiv.org/pdf/2604.23872v3#page=23) in which, on each of the $`2D`$ facets, one counted signed simplex first reaches an open box of volume $`2^{-d}`$. A $d$-simplex contained in the facet has volume at most

```math
U_d=\frac{(d+1)^{(d+1)/2}}{d!},
\qquad
\log\frac{2^{-d}}{U_d}=\tfrac12 d\log d-O(d).
```

The determinant inequality follows by adjoining a column of ones to the vertex matrix. Each row has norm at most $`\sqrt{d+1}`$. The asymptotic follows from Stirling's formula. Thus even replacing the first-contact portion by a cover with $`\exp(O(d))`$ contained simplices per occurrence can fail.

## What is being tested

Use the [published definition and first-contact argument](../cv-invert/contact.md) at `8f37899088ab874d4bb24a32b3b6178bb14f7df0`. For each side of each chart, a maximal simplex counts if it contains a selected vertex with nonzero height. The count $T$ includes the whole closed stars, even beyond the patch. First contact at a ray means the first chart in which a counted signed cone contains it. Minimize over the allowed choices to get $`T_*`$. Write $`V(P)`$ for the minimum total number of inequalities in lifts of the two polytopes $R,Q$ with $`R=P+Q`$.

For a chart simplex contained as rays in a single original vertex cone, reslicing at its polar facet really gives a simplex. Normalize the generators individually by the positive facet coordinate. Their convex hull is the section. Chart overlaps are harmless for a volume lower bound by subadditivity. If this containment held on a cover of a facet, the count there would be at least $`2^d/U_d`$.

But first contact only gives agreement of the original and residual endpoint magnitudes in a neighborhood of the contact point. Even on the interior of a counted simplex it need not give that agreement over the entire simplex. We test this using the actual rule selecting vertices of simplices meeting a compact patch. On each side it subtracts the full current heights there times the vertex hats.

## Separate regions on the same projective space

Choose a polyhedral regularizing ball $`L=\lambda P`$ with any sufficiently large positive $`\lambda`$. Both endpoint magnitudes on the two signed sides initially equal $`c\lVert u\rVert_\infty`$, where $`c=1+\lambda`$. This follows from the [closed section calculation](../cv-invert/audit.md#2-where-support-data-enter). The example also works at $`\lambda=0`$. One permitted regularizer suffices to test a universal charge.

Index coordinates cyclically. For each axis $a$, choose signs $`s_i^a`$ all positive except at $`a+1`$. Let $`O_a`$ consist of the projective rays for which the $d$ numbers $`s_i^a u_i`$, $`i\ne a`$, are either all positive or all negative. There is no condition on $`u_a`$.

These regions are disjoint. For distinct $a,b$, outside the two omitted coordinates at least one sign differs, since their successors cannot both lie in the pair. At least one sign agrees since there are at least three remaining coordinates and at most two disagreements. A common rescaling cannot remove both comparisons. We give two successive patches for each axis. All their selected stars will lie inside $`O_a`$, so different axes do not interfere.

## First patch removes the transverse part

Fix $a$ and suppress the superscript on the signs. Use the section $`\sum_{i\ne a}s_i u_i=1`$, with

```math
t=u_a,\qquad z_i=s_i u_i\ (i\ne a),\qquad
\sum_i z_i=1,\qquad M(z)=\lVert z\rVert_\infty\ge 1/d .
```

Write $`A_j=\{z:\sum z_i=1,\ z_i\ge 1/(2^j 8d)\ \forall i\}`$ for $`0\le j\le3`$. Each lies in the relative interior of the next. Put $`\eta=1/(8d)`$. The compact patch is $`A_0\times[-2\eta,-\eta]`$ in coordinates $`(z,t)`$.

On $`A_2\times[-2,2]`$, triangulate the base respecting $`A_0,A_1`$ and the linearity cells of $M$. Between consecutive levels

```math
-2,\quad -M(z),\quad -3\eta,\quad 0,\quad M(z),\quad 2
```

use prism simplices with only bottom and top vertices. These exist compatibly. Over an ordered base simplex take the bottom prefix through a chosen vertex and the top suffix starting at that same vertex, once for each vertex. For fixed base barycentric weights, the intervals in the vertical fiber have successive lengths equal to those weights times the respective positive gaps. They partition the fiber, and deleting zero weights gives the same rule on faces. A common order suffices. Both endpoint magnitudes $`c\max(|t|,M(z))`$ are affine on each of these cells.

Every simplex meeting the patch has its vertices on the levels $`-3\eta,0`$, with base points in $`A_1`$. Their stars are in $`A_2`$ and reach no higher than $`M(z)`$. Indeed, a base simplex meeting the interior of a respected larger polytope cannot cross its boundary. Every zero-level vertex over $`A_0`$ is selected because its vertical edge down to $`-3\eta`$ meets the patch. No positive-level vertex is selected.

Over $`A_0`$ on $`0\le t\le M(z)`$, subtraction leaves height zero at the bottom vertices and $`cM(z)`$ at the top vertices. The residual is therefore $`ct`$ by affinity. Above this slab the same identity already held. In particular

```math
\text{both residual magnitudes equal }ct
\quad(z\in A_0,\ 0\le t\le 2),
```

and for $`t\gt M(z)`$ in this range even the **closed** selected stars miss the point. At $`t=M(z)`$ the residual is unchanged but a closed star can already touch. We use strict inequalities for all first-contact boxes.

## Second patch has one large simplex

Change section to $`u_a=1`$, with $`x_i=s_i u_i`$ for the other coordinates. Consider the simplex

```math
S=\{x:x_i\ge 1/2,\ \sum_i x_i\le 2d\}.
```

Let $`s=\sum x_i`$. On $S$ the old coordinates are $`t=1/s`$, $`z=x/s`$, with $`0\lt t\lt 2`$ and $`z_i\ge1/(4d)`$. The preceding calculation therefore holds on an open neighborhood of $S$. Homogeneity gives residual $`sct=c`$ on both sides in the new chart. Use $S$ as one maximal simplex, with the compact patch a smaller full-dimensional simplex inside $`(1/2,1)^d`$. All vertices of $S$ are selected at height $c$.

The open box $`(1/2,1)^d`$ is inside $S$ and satisfies $`t\gt M(z)`$. Hence it missed every prior closed star and now first meets just this simplex on its signed side. The opposite signed cone gives the antipodal box. Yet $S$ extends beyond the cube, for example in a coordinate with the other $`d-1`$ entries fixed at $`1/2`$. This establishes the claimed loss in volume on all facets simultaneously.

### Extension and completion

Here are details ensuring that the prescribed simplices need no further subdivision.

1. For the strip, the compact inner region $`A_2\times[-2,2]`$ is strictly inside $`A_3\times[-3,3]`$ in the chart. On this larger region the initial magnitudes still apply because other axes have disjoint regions. The cuts into cells of affinity extend to the larger region by the same base comparisons and graphs of the levels on each base cell. Use the same cuts on the inner model before its triangulation. All selected vertices are strictly inside the inner region.
2. For the second patch take two slightly larger homothetic copies of $S$ inside the open constant region and $`O_a`$. Triangulate the first shell leaving $S$ intact, for instance by cutting it into frusta over the faces and triangulating compatibly. Every selected vertex lies in the interior of the first enlarged copy. The outer shell provides the same buffer as in the strip.
3. In either case, take a finite polyhedral subdivision of the buffer between inner and outer regions into cells of affinity. Its inner boundary must be coarser than or equal to the prescribed boundary triangulation. This is possible in step 1 by respecting the nested base sets and levels, and in step 2 by the homothetic shells. Outside the outer region, refine by both residuals, the buffer boundary planes and a locally finite cubical grid to make cells bounded. Triangulate there, refining the outer boundary. Keep the prescribed inner triangulation. Fill the buffer by coning triangulated boundaries from relative interior points, in order of increasing face dimension, skipping already fixed faces. This matches both boundaries and preserves the selected stars.

All residuals here are piecewise affine in each section. Each removed hat has compact support in its own section and extends homogeneously on the signed cones, linearly piece by piece and by zero elsewhere. There are finitely many such pieces at each step. Complete the projective cover with finitely many more compact patches, possible by compactness. They may even be chosen to miss a fixed interior point in each earlier patch by covering the compact remainder with small neighborhoods. Later subtractions cannot change earlier first contacts.

## The earlier charge and the actual minimum

**Cost of the very first strip.** Fix an index $`i\ne a`$ and slice instead at $`s_i u_i=1`$, writing $`y_j=s_j u_j`$ for $`j\ne a`$. Here $`y_i=1`$. Let all the other $`y_j`$ and $`u_a`$ range in $`(1/2,1)`$. Put $`r=\sum_{j\ne a}y_j`$. Then $`z=y/r`$ lies inside $`A_0`$ and $`0\lt t=u_a/r\lt M(z)=1/r`$. The strip strictly reduces both magnitudes on this adjacent facet box.

In this very first chart the original magnitude is affine on each adapted simplex. Any counted cone meeting the open box is wholly in the original $i$-th signed vertex cone. Indeed the corresponding linear form is the unique active one at that point, so it agrees with the affine piece nearby inside the simplex, hence on the whole simplex. Thus the actual section simplices are contained in the adjacent facet. The starting chart alone needs at least $`2^{-d}/U_d`$ occurrences. This is the same superexponential scale as the failure of the later charge. In particular the failure of the later charge is compatible with a large total cost.

**Cost after redesign.** The simplex of $`2D`$ nonnegative weights summing to one maps affinely to $P$ by its listed vertices. Use the origin for the negative image with zero paid rows. This one pair works on all signed real objectives and every tie, including zero. Conversely $P$ has $`3^D`$ nonempty faces including itself. A proper nonempty face selects one sign or neither on each axis, excluding the empty selection. Equal nonzero signed magnitudes on the selected axes and zero elsewhere expose it. Every proper face is of this form.

For any common addition $Q$, the exposed face of $`R=P+Q`$ determines that of $P$ by testing which translates $`p+Q`$ meet it. Pullback to any positive lift is injective on these faces. Each pullback is determined by its always-tight subset of the paid rows, as in [the reviewed face count, section 2](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79`. The argument allows real coefficients, arbitrary unbounded fibers and free equations. Charging both lifts and allowing complete redesign gives

```math
D\log_2 3\le V(P)\le 2D .
```

**Missing implication.** To refute $`\log T_*=O(V)`$ by volume here would require a superlinear logarithmic charge for **every** sequence. One would have to account for prior changes across many first contacts without charging the same earlier simplices repeatedly. Our example rules out a direct comparison of each first-contact portion with a contained simplex even after choosing a favorable coordinate facet. It leaves the aggregate estimate open and does not change the unrestricted $`\Omega(D\log D)`$ row result for $`C_n`$. No separately reviewed transfer or exclusion of every polynomial follows. This stops the assigned volume test.

## Attribution and verification boundaries

* [Hudelson, Klee and Larman (1996)](https://www.sciencedirect.com/science/article/pii/0024379595005412) relate largest full-dimensional cube simplices to maximal determinants. The publisher's abstract and introduction were checked. [Bliss and Su (2005)](https://doi.org/10.1007/s00454-004-1128-0), [preprint pp. 1–5, Theorem 1 and (2)](https://arxiv.org/pdf/math/0310142#page=5), allow overlaps in their vertex covers. They transfer their covering lower bound to triangulations with additional vertices. They also give the determinant bound for a unit cube. The direct row-norm argument here uses side length two and allows any **contained** vertices. First-contact portions may be clipped polytopes outside the hypotheses of both results.
* [Benchoufi v3, pp. 21–23](https://arxiv.org/pdf/2604.23872v3#page=21) supplies the interpolation and patch rule being tested. The [role comparison](../../../../LITERATURE.md), [search coverage](../../../../SEARCH.md) and [program literature, especially C4](../../../../../../LITERATURE.md) match `6527f80100f7308fd40ec3933f33b8b91f21dba1`. Classification of units and results on chosen complexes supply no first-contact volume bound. The estimate above uses only the chart rule, elementary geometry and the displayed support of the cross-polytope.
* On 1 January 2027 UTC, program and historical semantic searches used simplex volume, cube triangulations, simplicial covers and Hadamard. The historical index flagged staleness. Scholar views covered arXiv through 29 December 2026, S2AG CS on 10 November with citing years from 2020, and Crossref links from July 2026. Both Bliss–Su identifiers led to two S2AG citing records and no S2AG references. The other primary DOI and Benchoufi's preprint lacked usable S2AG links. Live edition and correction searches found no applicable revision. Citation coverage is incomplete and priority for the chart example is open.

[Strip.lean](Strip.lean) proves the sign incompatibility given two witness coordinates, bottom-hat subtraction on a prism given the two allowed levels, the normalized interior margin and the strict threshold comparison. Each `#print axioms` returned only `propext`, `Classical.choice` and `Quot.sound`. Sector selection, triangulation, coverage, the geometry of the price model and volume arguments are hand proofs. There is no independent review.

[Integer checks](checks.py) tested 5,446 axis pairs, 18,336 weighted layer patterns and 1,008 paired box samples. The squared volume ratio has floor zero at $`d=16,28`$, one at $`d=29`$ and 29 at $`d=32`$. A preliminary test expecting it already above one at 16 failed. These checks concern fixed examples only.

Replay from the repository root with the pinned Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/geometric-complexity/sprints/cost-of-convolution/runs/convolution-dec31/tickets/cv-cross
python3 -B "$d/checks.py"
file="$PWD/$d/Strip.lean"
test "$(cat lean/lean-toolchain)" = "$(cat ../math/lean-toolchain)" &&
  (cd ../math && "$HOME/.elan/bin/lake" env lean -j 2 --trust=0 -DwarningAsError=true "$file")
```
