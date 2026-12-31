# What is lost when a loop forgets its price?

**Area tests have an exact description by closed walks.** Requiring the same responses on the same walks is strong. For example, a lattice polytope matching every area test while missing every prescribed wall must have at least $`\sqrt{N(N-1)(N-2)}`$ vertices, where $`N=2^n`$. By contrast the entire **set** of walk responses, with locations forgotten, is identical for the target and a published invalid graph costing $`O(D)`$ gates. Two maximum gates in that graph suffice to introduce a basis of these responses. The count concerns edge colors. It is distinct from the rank of a table with projection columns.

## All locations

Write $`C=C_n`$ and $`D=n(n+1)/2`$, with $`n\ge4`$. Here $X$ is an arbitrary lattice polytope. The only agreement hypothesis in the counting result is equality of the normalized projected **areas modulo two** of exposed faces of $C$ and $X$ at every price and every pair of coordinates. This follows from full validity but does not assume $`X=C+2Q`$. By the [vanishing lemma](propagation.md#why-larger-faces-and-projections-add-no-missing-conditions) it is equivalent to even intrinsic area on every two-face of $`R=X+C`$, and to agreement on all dyadic orders from two upward, including arbitrary integral maps.

Color each edge by the difference of its endpoints modulo two in $`\mathbb F_2^D`$. A walk records the parity of the number of occurrences of **each nonzero color**. Each vertex of $R$ decomposes uniquely into vertices of the summands. Projecting an edge to a summand gives an edge or a point because the two contributing faces are parallel segments or points. If both projected colors are nonzero they are the same, both equal to the primitive direction modulo two. Thus the vector of counts on a walk in $R$ is the XOR of its two projected vectors, including when one projection is stationary.

In a two-face, read the boundary vertices in the saturated plane lattice as $`(x_i,y_i)`$, with cyclic indexing. The number of steps of color $11$ modulo two is

```math
 \sum_i(x_{i+1}-x_i)(y_{i+1}-y_i)
 \equiv\sum_i(x_i y_{i+1}-x_{i+1}y_i)\pmod 2 .
```

The two diagonal terms cancel in the sum. This is the intrinsic area parity by the shoelace formula. Counts of $10$ and $01$ have the same parity by closure. The three nonzero plane colors remain distinct in the ambient space by saturation. In any two-coordinate integral reading, the same product identity recovers the projected area bit from the count vector, including for a collapsed polygon.

The boundaries of the two-faces generate the binary cycle space of the graph of $R$. Indeed the face cells, including the whole polytope, form a contractible cell complex. Therefore the area hypothesis is equivalent to equality of the two count vectors **on every common closed walk**. Every closed walk of either summand lifts up to stationary steps. Cross a generic open patch of each required wall successively, and connect the crossing points inside the intervening vertex cones by paths in general position. Inside one cone the corresponding vertex stays fixed, and at the end close up there. This also works with lineality. Thus equality on common walks implies equality of the two images of the cycle spaces in color space.

## Counting edges forced by the boundary of a wall

Every triple of words gives an exposed triangle. This is classical three-neighborliness in cut coordinates, [Deza, Laurent and Poljak, 1992, Corollary 2.5](https://pure.uvt.nl/ws/portalfiles/portal/1216097/ConeIII.pdf#page=5). Directly, take the affine plane of the three binary words and two bit coordinates giving an injective projection on that plane. Penalize squared discrepancies from its affine equations and the product of the two bit literals for the missing corner. Negating gives an exposing price after reducing squares and discarding constants. See also [the earlier plane argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/wall-reversals/common.md) at `c691460ccd4b460f8770211cf61912e67aab2ca0`. All two-faces are triangles by completeness of the graph, and all have odd intrinsic area by independence modulo two.

Fix a target edge $e$ of nonzero color $d$. Put $`K=N_C(e)`$, its closed normal cone. Cover as much of $K$ as possible by the closed cones $`N_X(f)`$ over **all** edges $f$ of color $d$. Membership means that $f$ lies in the exposed face. We count edges of $X$, not appearances in a refinement. Different target edges require disjoint edge lists because their colors are distinct by [the pair reading](../../../../TRANSFER.md#3-which-physical-gates-can-contribute-an-odd-change).

1. **The whole boundary of $K$ is covered**, with boundary relative to the wall span. Each facet of $K$ is the cone of an incident triangle. At a generic price there, the common face is two-dimensional. The projected walk on $C$ traverses the triangle once with possible stationary steps, by refinement of its normal fan in the plane. Its three colors must each occur oddly in the walk on $X$. In particular some edge of $X$ of color $d$ is exposed. The finite union of closed cones covers the facet by density.
2. **If any price of $K$ is uncovered, at least $`D-1`$ edges of color $d$ are required.** Take a compact convex section of the pointed cone by a hyperplane of level one of a strictly positive functional. Its dimension is $`D-2`$. The missed ray gives an interior point of the section. Each nonempty intersection with a covering cone is compact convex and strictly separable from that point. If there were at most $`D-2`$ separating normals, some nonzero direction in the section would pair nonpositively with all of them (orient toward the patches). Use the common kernel if their span is deficient, or solve for all pairings equal to minus one if they form a basis. That ray from the missed point reaches an uncovered boundary point, a contradiction.
3. **If no relatively open piece of $K$ is covered, at least $`N-2`$ edges of color $d$ are required.** There are $`N-2`$ incident triangles. On each facet some patch has full relative dimension by the finite cover. One convex patch cannot do this on two distinct facets without having interior in $K$.

Write $M$ for the number of incompletely covered walls and $Z$ for the number among them with no relatively open coverage. With $V$ vertices and $E$ edges of $X$,

```math
 \binom V2\ge E\ge\binom N2+(D-2)M+(N-D-1)Z .
```

In particular $`V\ge N`$. If $`Z=\binom N2`$ this gives the stated square-root bound. This case is possible at the level of the hypothesis. Adding one segment per target direction [erases all generic odd walls](propagation.md) of the target while preserving every area response.

**Equality case.** If $V=N$, all walls are fully covered by their respective unique edges. No open vertex cone of $X$ can cross a wall of $C$, since the whole wall already exposes a segment. Thus the normal fan of $X$ refines that of $C$, and equal numbers of maximal cones force equality. Corresponding edge vectors are positive odd multiples of the target vectors by primitivity and color. In each triangle the three multipliers coincide by linear independence of two sides. All edges are joined by these triangles. Hence $`X=a+\ell C`$ for one lattice translation $a$ and one positive odd integer $`\ell`$.

**Physical consequence.** The [pivot bound](propagation.md#a-price-for-extraneous-walls-at-order-one) extends to mere all-price area agreement. Its prefix argument only needs the full output to have slope differences spanning at least $`D-1`$ dimensions modulo two. Here its edge colors already include all target colors, spanning all $D$ dimensions. This still does not charge $E$ distinct maxima. For a fully valid output all target walls are covered and the extra two counting terms vanish.

## Exact failure when only the image of the cycle space is retained

This is an audit of [the ESCAPE incidence example](../po-escape/incidence.md) as published at `6d6c5111c788ef75d30b127954a869a76b61ddce`. We use that **same invalid graph**, including its final pair conversion. The input theorem is the example's sign, guard, strict losing tie and slope description, with author status. Its claimed size is $`\Theta(D)`$. No global parity graph or efficient representation of $C$ is assumed.

The target graph is complete with one distinct nonzero color per edge. Its cycle space has a basis of triangles through word zero, indexed by unordered pairs of distinct **nonzero** words. The nonzero-to-nonzero edge distinguishes each basis vector. All vertex labels of the example are legal, so each of its cycles maps into that same binary cycle space, with repetitions and stationary steps allowed. We prove the converse inclusion even by looking at **one two-face per basis triangle**.

### Contact calculation

Use the notation of [the fixed price certificate](../po-escape/incidence.md#every-pair-has-a-primitive-edge). In the following calculation $M$ denotes the published scaling factor. For nonzero words $`x\lt y`$ in lexicographic order let $`h`$ be the first differing bit, $`d=p(y)-p(x)`$, and choose a bit $l$ with $`x_l=1`$. Then $`d_h=1`$, $`x_h=0`$ and $`l\ne h`$. At the prescribed price $`w^0`$ the two scores tie at $a$. The example gives

```math
 \begin{aligned}
 H&=4(n+1),\qquad S=4(n+1)H,\qquad M=2^{\lceil\log_2(32(n+1))\rceil},\\[0pt]
 6S&\le u\le MH,\qquad 8S\le MH,\qquad J\in\{0,S\},\\[0pt]
 -2S&\lt a\le J-2H,\qquad \lVert w^0\rVert_\infty\lt 3S .
 \end{aligned}
```

Keep the address prices fixed. Move by $`t(e_l-d_l e_h)`$ in the singles. Both scores rise by $t$. The designated competitor $`J=(1-x_q)w_q`$ stays fixed because $`q\ne h`$ and if $`q=l`$ then $`x_q=1`$.

At the new contact take

```math
 \epsilon=\begin{cases}-1&J=0,\\[0pt]1&J=S,\end{cases}
 \qquad r=\frac{8MJ-2u}{8M+\epsilon},\qquad t=r-a .
```

Then $`J-H\lt r\lt J`$, $`0\lt t\lt3S`$, $`0\lt|r|\le S`$ and $`2(4M(J-r)-u)=|r|`$. Indeed the numerator has sign $`\epsilon`$ and the denominator is positive. For $J=0$ the size of $r$ is at most $`2MH/(8M-1)\lt H`$. For $J=S$ the deficit $`J-r=(2u+S)/(8M+1)`$ is less than $H$ by $`8S\le MH`$. In particular the new price has sup norm less than $`6S\le u`$. This rational price can be scaled to an integer price.

### What the physical comparisons expose

All address comparisons are unchanged, and the masks are strict since the signed literals have magnitude at least $`2u`$. All coordinate guards exceed $u$. Both final competitor guards now tie at $`|r|/2`$, strictly between zero and $u$. In a neighborhood put $`L_x=w^\top p(x)`$, $`L_y=w^\top p(y)`$, $`R'=\max(L_x,L_y)`$. The signed value before the pair conversion is locally

```math
 \max(-B,\min(R',B)),\qquad
 B=8M(J-R')-2u\gt0 .
```

Here $J$ and $u$ are locally linear and independent of the two moving coordinates $`w_h,w_l`$. Write $`r(w)=(8MJ-2u)/(8M+\epsilon)`$ locally. The two linear forms $`L_x-r(w),L_y-r(w)`$ are independent by the minor on those singles. At the contact both vanish. On either sign of $r$, the unclipped region is $`R'\lt r(w)`$. This follows by comparing with the upper cap for positive $r$ and the lower cap for negative $r$. Inside, the two chambers have slope residues $`p(x),p(y)`$. Outside, both cap chambers have residue zero.

The positive pair rule adds twice the negative slot to the signed output, hence preserves these residues. It introduces no comparisons of its own apart from the signed comparisons. Ties between identical forms do not change faces. The only possible changes of slot slope here are across $`L_x=L_y`$ and $`R'=r(w)`$. Indeed the two competing final guards and the score hinge switch on the first equality. The one active clipping comparison switches on the second. The other clip is strict. These comparisons divide the plane of the two independent forms into at most four sectors, with the common lineality given by the kernel of those forms. The output's exposed face has dimension at most two. It has dimension at least two by the three distinct residues. Its circular list of labels is $`p(x),p(y),0,0`$ up to rotation, reversal and possible merging of the two zeros. The subdivision has at most four sectors irrespective of the size of individual lattice coordinates.

The resulting color vector is exactly that of the target triangle through $`0,x,y`$. Every integral projected area bit agrees with that triangle by the product identity. The nonzero labels lose at this nonzero price by the [published loss bound](../po-escape/incidence.md#why-no-other-vertex-labels-appear). In particular this is not the location of that target triangle.

Before the active clipping comparison, the only nonpoint changes are parallel to $d$ since the only effective break is $`L_x=L_y`$. All two-dimensional bits there vanish. Sums and the remaining strict clip cannot introduce a new bit. More explicitly, in the exposed plane the boundary counts of a Minkowski sum are the XOR of the individual counts. Refine both normal fans and add edge steps in cyclic order, inserting stationary steps as necessary. Parallel nonzero colors coincide and cancel in pairs, and a segment traversed both ways contributes zero. The nonzero output count therefore forces an odd number of copies of the active clipping face and the same count on that physical maximum. Thus the same **two** possible physical clipping maxima, one for each sign, suffice over the entire family. One of them carries at least half of the $`\binom{N-1}{2}`$ independent color vectors. This is independence in color space. With only coordinate pairs as columns, a projected area table has at most $`\binom D2`$ columns.

### Where the imitation stops

At each nonzero price the exposed vertices of the example have at most three distinct residues. In an open address region the only possibilities are zero and the two fixed words. If the address margin is nonpositive then a coordinate guard is strictly negative at a nonzero price, and the signed value stays zero locally. Vertices of the exposed face are seen by arbitrarily small generic perturbations. Every proper face therefore has at most three residues. Since all target labels occur, the example is full-dimensional. Every three-face has even intrinsic volume by triangulating with its vertices. Each tetrahedron repeats a residue, which also repeats in the saturated face lattice modulo two. The pyramid and projection implications of [the vanishing lemma](propagation.md) for a single polytope require no dyadic assumption. Thus every volume test from dimension three upward vanishes, even at price zero. The target has odd four-face tests by [the simplex calculation](volume.md). Equality of the unlocated images has lost the higher-order constraints and the matching of cycles at the same prices.

## Verification and provenance

[Exact replay](contacts.py) reads the comparison's `incidence.py` with `git show` at the pin above and verifies the saved source digest before using the published invalid graph and certificates. It checks each activated contact with exact integers, propagates tied terms, verifies rank two, orders the projected polygon, checks all coordinate-pair determinants, counts colors and checks independence. It also checks parallelism at all earlier wires, reachability of the first nonparallel face and strictness of later maxima. At $n=4$ all $105$ faces were quadrilaterals, split $`45+60`$ between two maxima among $1109$ total gates. At $n=5$ all $465$ were quadrilaterals, split $`217+248`$ among $1523$ gates.

[Lean loop identities](LoopArea.lean) cover the parity calculation for a successor permutation. [Lean contact arithmetic](Contact.lean) covers the rational contact bounds given the published margins. Axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The fan, edge counts, loop lifting, graph interpretation and general exposure are paper arguments. Compare [the integral loop in GLUE](../po-glue/loops.md#the-integral-loop) at the same pin, which concerns actual $`C+2Q`$ and internal even changes of representative. Here the counting result assumes only area agreement and the counterexample assumes neither form of agreement. These are author deductions. No priority or independent confirmation is claimed.

```sh
d=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-lattice
python3 -B "$d/contacts.py"
for f in Contact LoopArea; do
  (cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$f.lean")
done
node graph/github_math.cjs "$d/area.md"
```
