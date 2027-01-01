# Which mask segments can one optimizer region meet?

**Supervisor · mixtures-jan01 · 1 January 2027.** Structural test at main `49a04c91a242d20902e9cbf1258785eabf828664` for [faces and pin](../../../../../OBLIGATIONS.md). The [first-hour report](2027-01-01-104251-hour-01.md) distinguished local rank from simultaneous cost. The [GROUP candidate](../tickets/om-group/local.md) now suggests testing whether the target rank on each full optimizer region can equal ordinary rank. The following necessary condition and adverse control stand independently of that implication.

**Result.** On a full region with that equality, at most $2d$ different masks occur as endpoints of open segments meeting the region, where $d$ is ordinary target rank. At a pure mask in the region at most $d-1$ incident segments can enter it. Yet at extra cost $`O(D\log D)`$ one can refine **any** proposed solution so that each closed region touches at most **one** open segment, including isolated contact through a tie. Thus this incidence test alone cannot charge more than counting order. The refinement preserves the rank equality if it already holds.

## A face in the larger cone

Use the full word set of [MODEL.md](../../../MODEL.md) with $`r=\lfloor n/12\rfloor\ge2`$, $k=3r$, $D=n(n+1)/2$. Let $G_A$ be the row of target losses at a pure mask $A$. Let $C$ be the cone of nonnegative vectors in the real linear span of all $G_A$. Its dimension $d$ is at most $`\binom k2`$. In fact a row in the span is determined by its pair coordinates $y_{ij}$. In a linear combination of masks these are the corresponding combinations of pair indicators. The single coordinates and total coefficient are

```math
 s_i=\frac{\sum_{j\ne i}y_{ij}}{r-1},\qquad
 m=\frac{\sum_{i\lt j} y_{ij}}{\binom r2}.
```

Mode $00$ with two payload bits on reads a single pair, so $y_{ij}\ge0$ on $C$. Mode $01$ on payload $V$ reads

```math
        m-\sum_{i\in V}s_i+\sum_{\{i,j\}\subseteq V}y_{ij}.             \qquad (1)
```

Every nonzero row normalizes uniquely to $m=1$. Here $d\ge3$ by using three disjoint masks.

For distinct masks $A,B$, impose on this normalized section all word zeros common to the two rows. The result is exactly their segment, even in this larger section. Write $J=A\cap B$, $P=A\setminus B$, $Q=B\setminus A$. The mode $00$ zeros force all pairs outside the two cliques to zero. Apply (1) to sets hitting both masks once or twice.

* A singleton in $J$ gives $s_i=1$. A pair from $P$ and $Q$ gives $s_i+s_j=1$, so the two parts have constant single coordinates $\theta$ and $1-\theta$ with $`0\le\theta\le1`$.
* Within $J$ the pair value is one. Between $J$ and either part the pair value equals that part's single coordinate, by (1) on the pair.
* Within $P$ add one label of $Q$ to the pair. The two cross terms vanish. Equation (1) gives $`1-2\theta-(1-\theta)+y_{ij}=0`$. Interchanging the two parts gives the other case.

The entire row is $`\theta G_A+(1-\theta)G_B`$. In particular the two pure rows are extreme points and the open segment has its own minimal face. [GLUE](../tickets/om-glue/fiber.md) exposed pairs in the original price polytope by quadratic readings. Here it is the common target zeros that cut out exactly the same edge among **all** nonnegative rows in the span.

## How this restricts a local basis

A full optimizer cell has full dimension relative to the mixture simplex, hence its target rows span the same $d$-dimensional space. If nonnegative rank there equals $d$, the $d$ nonnegative word factors are a basis of this space. Normalize them into the section of $C$ above. Each normalized target row in the region is a convex combination of the basis points. At a pure mask that exact point must occur. At an interior point of an edge every contributing basis point lies on the same edge.

If $j$ basis points are pure, at most $`\binom j2`$ edges can have both endpoints present. Any other touched open edge uses at least one nonpure basis point on its relative interior, unique to that edge. Thus the number is at most $`\binom j2+d-j`$, using at most $`j+2(d-j)`$ endpoints. At a pure mask in the cell, each incident edge needs a distinct other basis point. These arguments include a cell meeting an open edge at just one price. They also apply to every lower dimensional cell contained in a full one. Such containment holds by taking a relative interior point and a full cell through it. The competing deficit is affine, nonnegative and zero there on the smaller cell, hence zero throughout it.

In particular on the winning face of any pure $A$ at least $`(\binom{k}{r}-1)/(d-1)`$ vertices are needed under the local equality hypothesis. For each $`B\ne A`$ take a vertex of that face maximizing the reading of $B$ there. By finite strict gaps the vertex keeps winning a short way from $A$ towards $B$. Each such vertex serves at most $d-1$ choices. [OUTER's packing](../tickets/om-outer/grid.md) has a stronger point count under the distinct hypothesis of polynomial simultaneous width. The useful feature here is the limitation on individual edge contacts.

## A cheap refinement that defeats this test

Add a permutahedron $H$ on the pair slots, in the original layout. At a fixed vertex winning on $H$, all the pair probabilities respect one weak order, by swapping inversions with the sign convention of the price. In particular their **positive supports are nested**, including ties at zero. At an arbitrary point of $H$ use one vertex with positive weight in a fixed convex decomposition. It wins wherever that point does.

For any open segment between distinct masks $A,B$, the graph of positive pairs is the union of their two cliques. Its only $r$-cliques are $A$ and $B$. Every vertex of such a clique belongs to their union because $r\ge2$, and the clique cannot contain both a label exclusive to $A$ and one exclusive to $B$. Thus inclusion between two such graphs forces the same unordered pair of masks. Nested supports allow **at most one** open segment in a region. A pure mask in that region must be one of its endpoints, since its clique has fewer edges. If no open segment occurs, there can be at most one pure mask by convexity. On the union of all prices with at most two masks, the target part on any one region therefore uses at most two factors.

For the actual negative body $Q$ take $Q+H$. A fixed decomposition of each vertex into summand vertices shows its winning region lies in each corresponding old region. The same is true of any point using fixed convex interpolation. The lift of the sum adds $`\mathrm{xc}(H)`$. A fixed choice of preimages for all added components gives translation slacks at that same added width by support duality. Concatenate with the old joint factors, keeping the old target loss once. This pays every word and vertex throughout the old domain, including all ties, losses and unbounded lift fibers. Full cells of the refinement have rank at least $d$ by spanning and inherit any old upper bound $d$ by restriction.

The price per side is $`O(D\log D)`$ by [Goemans, Theorem 3 with the sorting network size assumption](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4). The [SWITCH control](../tickets/om-switch/orders.md) already notes that this body alone has a strict chamber requiring exponential target width. Thus the segment conclusion can coexist with an expensive region elsewhere. It supplies no full solution. Any proposed obstruction to polynomial local equality should survive this refinement on larger supports.

## Verification

[SegmentFaces.lean](SegmentFaces.lean) checks three forcing identities and the clique argument at zero trust with warnings as errors. Axioms are standard. [segment_faces.py](segment_faces.py) checks the common-zero dimensions by integer minors modulo 1009 for all overlap sizes at $r=2,3,4$. The endpoints supply the matching upper bound on rank over the reals. It also checks 3,591 support graphs at $r=2,3$. These are finite controls. The all-size face, count and lift arguments are by hand. No independent review, priority claim or unrestricted bound. This does not evaluate the pending GROUP implication.
