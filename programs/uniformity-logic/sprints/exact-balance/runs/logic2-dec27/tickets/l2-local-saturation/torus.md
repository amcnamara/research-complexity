# A sharp obstruction to cancelling the selected walks

LOCAL · [realization](../../../../../../OBLIGATIONS.md) · [replay](torus.py) · [joint replacement on one of the two families](regular.md)

**Result.** It is enough to protect one entire fourth-layer witness at each successful mark. There are graphs of girth eight where **any** such choice forces every face of an arbitrarily large hexagonal patch. No projection with bounded fibres, degree and edge image lengths can cancel these comparisons by retracing. The obstruction persists if only votes at marks with a leaf at distance two must be protected. Yet both explicit families have joint replacements with bounded components. The obstruction applies to a method, not to arbitrary replacements.

## One witness, including overlaps

Use the [port comparison](https://github.com/amcnamara/research-complexity/blob/d95a128cded307ea514d76882476d589064c1058/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local-five/replacement.md) with the same degrees and departure and arrival numbers along walks through length eight, no new returns through eight, and old returns through five retained. For example these are the walk hypotheses of the [reviewed rank-four restoration](https://github.com/amcnamara/research-complexity/blob/7f5d9ba96ac45f5bcff195d31a95ff7aee554ac7/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md) extended to eight steps for the negative tests. Preserve the earlier necessary rank-four comparisons as well when using this as a joint criterion.

A positive mark in the new graph was positive before. For the new fourth-layer endpoint, take one shortest walk ending through each of its neighbours and project the walks by the same ports to the old graph. All have a common endpoint there by the no-new-return test comparing pairs of walks. Their distinct arrival ports exhaust its degree. Each three-step prefix still ends at old distance three. A shorter old route would give an old comparison of length at most five and hence a shorter new route. Thus all old neighbours are at distance three. The old endpoint itself must be at distance four. Distance zero is impossible since it has a neighbour, and at distances one through three a predecessor would be too close.

Conversely for each successful old mark pick one endpoint, and one shortest walk through each neighbour of that endpoint. Require those walks to end together after the change. A shorter route in the new graph would imply a shorter one in the old by the ban on new returns. The distinct terminal ports still exhaust the degree. This proves sufficiency even when paths share initial pieces or later meet again. There is no requirement that the mark use all its own edges.

* A leaf needs no comparison. For example either end works at the middle of a nine-vertex path.
* A degree-two endpoint needs one comparison, a cubic endpoint at most two. One can cancel a common initial segment and start the comparison there.
* An alternative endpoint that keeps all its arrivals suffices independently of losses at other endpoints. Conversely a vote is lost when no old endpoint retains **any** complete choice of paths. This follows by projecting any proposed new witness as in the first paragraph.

For concrete tests take two copies and switch one edge between sheets. The two-lift has no new returns and preserves those through five in the following examples. In the [three-midpoint graph](blocks.py) at the short midpoint there are two degree-two witnesses. Switching one edge next to one long midpoint leaves one, while switching an edge next to the short midpoint loses both. At site zero of the cubic order-30 graph in the same file there are eight cubic witnesses. Switching edge $`(1,2)`$ leaves four, while switching $`(0,1)`$ leaves none. At girth eight, shortest paths with different penultimate points have distinct first edges and disjoint interiors, since any repetition would make a shorter cycle. Thus every cubic witness in that case uses all three first edges. The [script](torus.py) compares actual endpoint sets and ordinary rank-four supports at the fixed marks.

## Subdivision pattern

Tile the plane by regular hexagons. Index the faces by $`u\in\mathbb Z^2`$ with basis $a,b$ at angle 120 degrees. Number the six sides from zero in cyclic order, with the neighbouring face offsets

```math
 a,\quad a+b,\quad b,\quad -a,\quad -a-b,\quad -b .
```

Write $`v_i(u)`$ for the corner between sides $`i-1`$ and $i$, with indices taken modulo six. Take periods $`ma,mb`$ for any even $`m\ge10`$. At an even face, meaning even coordinate sum, subdivide sides zero and two once. At an odd face subdivide sides three and five once. Each side receives the same instruction on both faces. Call the midpoints on sides zero and three $X$ and those on sides two and five $Y$.

There are $`2m^2`$ cubic corners and $`m^2`$ midpoints. For explicit coordinates let $`U_u=v_0(u)`$ and $`V_u=v_3(u)`$. The six successive corners of face $u$ are

```math
 U_u,\quad V_{u+a},\quad U_{u+b},\quad V_u,\quad U_{u-a},\quad V_{u-b}.
```

Every simple cycle of length at most eight is a subdivided face. Suppress the midpoints and lift the walk to the plane. Each coordinate changes by at most one per step so the walk closes, and the lifted cycle is simple. For the finite set of faces inside, count boundary sides in each of the three lattice directions of the dual. Each occupied line contributes at least two. If two or more faces lie inside, at least two directions have at least two occupied lines, giving at least ten sides already before subdivision. Each individual face now has length eight, as claimed.

A cubic witness would require three disjoint paths of length four, making two distinct eight-cycles with a common four-edge path. Two faces share at most a single old side, now of length at most two. So every witness is a midpoint opposite the mark in one face. In each face the two midpoints are opposite $`U_u,V_u`$ in some order. Thus **each cubic corner is successful with exactly one witness**, and every midpoint fails. The two paths for any witness are forced since there is no other cycle through the same antipodal pair. Each face is required twice.

Now give each $X$ a single new leaf. In each face keep the requirement only at the corner opposite $Y$. On an even face this is $`U_u`$, on an odd face $`V_u`$. This corner is adjacent to an $X$, so the new leaf at distance two is visible at rank four. Specifically test for a point at distance two with all neighbours at distance one. It is important that no leaf now supplies a witness at distance four. In the graph before attaching leaves the midpoints at distance three from this corner are **both** of kind $Y$. From the displayed coordinates, for even $u$ they are on side five of $`u-a,u-b`$, respectively, and for odd $u$ on side two of $`u+a,u+b`$. Adding leaves does not change shortest paths between old points. Nor can any $X$ serve via the added leaf, since a leaf beyond a fourth-layer vertex is at distance five. The designated $Y$ is still the unique witness for that corner. This proves the claim with one required comparison per face.

## Why bounded projections fail

Consider any map of the vertices to a multigraph of degree at most $`\Delta`$, with at most $B$ old vertices over each image. Give every oriented edge a walk of length at most $L$ between the images, reversing it in the other direction. Suppose every chosen comparison reduces to empty by deletion of consecutive inverse steps. In either family **every face** then reduces to empty.

Take a square array of $`k\times k`$ faces with $`k=m/2`$. It is a plane patch, with no identifications from the torus. The walks on this patch lift consistently to a tree. For detail, start at a corner image and take the tree of reduced walks from it in the multigraph, extending by an edge or deleting the last step when reversing. Lift the first face by following its boundary. It closes by the hypothesis. Add faces in increasing second coordinate and within rows by increasing first coordinate. Each shares a connected arc with the previous union, one side on the borders or sides three, four and five in the interior. Every meeting at a vertex also involves a side, since all three incident faces are pairwise adjacent there. A new face closes on its lift and agrees along the shared arc by determinism. This constructs the claimed map to the tree throughout the patch.

In the tree each union of a row and a column of lifted face boundaries is connected. Any two of these crosses intersect. Finite pairwise intersecting subtrees have a common vertex. Root the tree and take a deepest one of the subtrees' nearest points to the root. Paths to pairwise intersections show this point lies in every subtree. Hence one tree vertex is on at least $k$ lifted faces. Otherwise a row and column both missing these faces give a disjoint cross.

But any face through that tree vertex uses an old vertex projecting within distance $L$ of its image. At most three faces use each old vertex. Thus

```math
 k\le 3B\sum_{j=0}^{L}\max(1,\Delta)^j .
```

Taking the period large contradicts uniform bounds. More quantitatively, for fixed bounds choose $k$ just above the right-hand side. In a sufficiently large torus every disjoint array of that side contains a noncancelling face. Hence at least $`\lfloor m/k\rfloor^2`$ faces fail to cancel, regardless of the choices.

This rules out even a proof relying on **arbitrary** lifts of such a projection preserving the indicated comparisons. For a nonempty reduced face word of length $h$, take copies of each image vertex numbered zero through $h$. Prescribe for its successive oriented edges the transitions from sheet $`i-1`$ to sheet $i$. For each edge in one fixed orientation these prescriptions are a partial bijection. A clash at the common sheet of consecutive steps would be an immediate reversal of the same edge, and nonconsecutive steps use disjoint sheets. Complete to permutations independently. The resulting covering of the multigraph takes this word from zero to $h$. Copy every old vertex over its image and lift every old edge by its assigned walk. This gives a covering of the old graph by the inverse rule, and the face fails to close on a suitable sheet. A cyclic change of base point only conjugates the permutation. The mark with that unique witness loses its vote there. Compare with the same number of unchanged copies. All protected words reducing to empty stay closed in this test. The conclusion does not preclude using **special** permutations.

## Actual small replacements and checks

In both families, split each period length into even summands between ten and eighteen by subtracting tens until in range. Take one rectangular torus for every pair of summands, using the identical subdivision and, when applicable, leaf rule. By translation, for each corner kind, midpoint kind and leaf, with incident face parity specified, the counts are proportional to the product of the two period lengths. The total counts therefore match. Walks through four steps from a given kind agree, including degree data, and their endpoint comparisons through eight are the same as in the plane by the coordinate bound. In particular the three-ball and all tests for saturation at four agree. The rank-four vote argument uses the common populations and these balls. Relabel by kind. The component bound is $`7\cdot18^2/2=1134`$ even with the leaves. These replacements do not require the given projection.

Run `python3 -B torus.py` beside [blocks.py](blocks.py). For periods 10, 12, 18, 30 and 42 it verifies the girth bound and the exact witness lists in the first family. Switching one edge between two copies breaks two faces per copy and loses eight successes in total. The leaf variant checks the singleton witness on each of the $`m^2`$ designated marks, up to order 6,174.
