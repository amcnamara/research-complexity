# Every local flag can occur before the boundary class

**No.** Already over a square, two disjoint paths can realize all maximal flags while projecting onto the entire boundary. The paths can account for **every** eligible intersection up to an arbitrarily late appearance of nonzero degree. The paths join up in projection because opposite layers have some of the same visible edges.

## Thresholds for one description

Let $B$ be a bounded polyhedral lift with $a$ negative inequalities, $`W(B)=Q`$, $`q=\dim Q\ge2`$, and $`d=\dim B`$. Mark all rows except those tight throughout. Boundaries are relative. For a set $I$ of marked indices let $`B_I`$ be their common tight face. At width $h$ use the entire indexed family

```math
 \mathcal A_h=\{ I: |I|\le h,\ B_I\ne\varnothing,\ W(B_I)\subseteq\partial Q\},
 \qquad Y_h=\bigcup_{I\in\mathcal A_h} B_I .
```

Keep one field $k$ throughout. Compare the first widths with the following properties.

* $`h_c`$ requires $`W(Y_h)=\partial Q`$.
* $`h_f`$ requires coverage and a separate certificate for **each** maximal flag $`G_1\supsetneq\cdots\supsetneq G_q`$ of nonempty proper faces. Take $`I_1,\ldots,I_q\in\mathcal A_h`$, $`J_0=\varnothing`$ and $`J_s=I_1\cup\cdots\cup I_s`$. Require $`B_{J_q}\ne\varnothing`$, $`1\le |J_s\setminus J_{s-1}|\le h`$ and $`G_s`$ the least face containing $`W(B_{J_s})`$. The bound is on each cover index set, as in [the flag certificate](../cv-cohomology/flags.md#lifting-a-flag-through-selected-intersections).
* $`h_d`$ requires a nonzero image of $`\widetilde H_{q-1}(Y_h;k)\to\widetilde H_{q-1}(\partial Q;k)`$ under $W$. This is the meaning of degree here, even if the source is disconnected or has larger dimension.

The known direction and a row estimate give

```math
 1\le h_c\le h_f\le h_d\le d-q+1\le a-q .
```

Indeed, missing a point kills the top image in the sphere. The [published argument](../cv-cohomology/flags.md) uses [Bauer, Kerber, Roll and Rolle, v6, Theorem 3.1](https://arxiv.org/pdf/2203.03571v6#page=18). For this finite closed convex cover, interpolating points chosen in the common faces gives a homotopy equivalence from the subdivided nerve to $`Y_h`$. After $W$ this map is homotopic to the map to face barycenters defined by the least containing faces. Both images of a simplex stay in the face for its smallest index set in the nerve chain. The inclusion of the nerve skeleton in degree $`q-1`$ surjects on homology in that degree by simplicial chains. Nonzero image on the subdivided $`(q-1)`$-skeleton forces a simplex over every target flag. The converse would have to fit these simplices into a cycle with nonzero image.

For the upper bound, the [inverse facet argument](../cv-cohomology/attachment.md) takes a basis of the active normals of each full inverse facet in affine hull coordinates. The face has dimension at least $`q-1`$, so at most $`d-q+1`$ rows recover it. The full boundary preimage admits a section by choosing lifts of vertices of a boundary triangulation and interpolating. Boundedness in dimension $d$ needs at least $`d+1`$ inequalities, since at most $d$ normals admit a common nonzero recession direction.

**Genuine facets.** If every marked row cuts out a facet and $`h_c=1`$, then $`Y_1=W^{-1}(\partial Q)`$. In fact, a selected facet maps into a visible supporting facet by convexity, taking support at a relative interior point of its image. Its full inverse supporting face is proper and contains the selected facet, hence equals it. Thus every covered point has its entire fiber covered. It follows that

```math
 \frac{h_d}{h_f}\le\max\{1,(a-q)/2\}.
```

The coefficient of $a$ here is asymptotically sharp, even for $`q=2`$.

## Two square controls with all rows priced

Fix $`L\ge3`$ and $`m\ge1`$ integral. Use $`C=Q=[0,1]^2`$, $`R=2Q=C+Q`$ with its four positive inequalities and identity map. This is one exact pair for every signed real objective, ties included. Equations are free. The negative projection keeps $`u=(x,y)`$. Write $`s_E`$ for the slack of edge $E$, one of $`x,1-x,y,1-y`$. Start from a square pyramid times an interval,

```math
 P=\{(u,w,t): 0\le w,\ w\le s_E(u)\ \text{for every edge }E,\ 0\le t\le1\}.
```

Write $`d_0(t)=t`$ and $`d_1(t)=1-t`$. Specify a set $T$ of pairs $`(E,i)`$ of an edge and a layer.

* **Paths.** At layer zero use the bottom edge and both vertical edges. At layer one use the top edge and both vertical edges.
* **Separate edges.** At layer zero use both horizontal edges. At layer one use both vertical edges.

These choices specify the **inequalities of the lift**. No selection is made afterward. For each slack $s$ in the table with length $n$, use its own variables with $`\sum_{j=1}^{n}z_j=s`$ and $`z_j\ge0`$. Include no additional inequalities.

| Slack | Number of blocks | Rows per block |
|---|---:|---:|
| $w$ | 1 | $`Lm`$ |
| $`s_E(u)-w`$ | 4 | $m$ |
| $`d_i(t)`$ | 2 | $m$ |
| $`s_E(u)+d_i(t)`$ for $`(E,i)\in T`$ | $`\lvert T\rvert`$ | $`2m`$ |

The last slacks are redundant on $P$. In the actual lift $B$ **each individual row defines a distinct facet**. For a block of length at least two take $`u=(1/2,1/2), w=1/4,t=1/2`$ and make just the designated part zero with all other parts positive. For a singleton upper bound take $`w=1/4`$, its edge slack $`1/4`$, the transverse coordinate and $t$ both $`1/2`$. For a singleton interval bound take its endpoint with the same interior pyramid point as before. In each case exactly one row is tight, and all can be strict together. This also shows the dimension is four plus the sum of the block lengths minus the number of blocks. The lift is bounded since all parts are bounded by their slacks. Its negative count is $`a=m(L+6+2\lvert T\rvert)`$, with $`b=4`$ additional positive rows.

## Exhausting the short intersections

Write $`p:B\to P`$ for forgetting the parts. The projection of $`B_I`$ to $P$ is exactly the locus where the slacks of all **complete** blocks in $I$ vanish. Necessity follows by summing. For sufficiency put each remaining slack into one part outside $I$ in each incomplete block. This is the [split slack argument](../cv-cohomology/blocks.md#face-projections-at-all-windows) with varying block lengths.

Suppose $`|I|\lt (L+1)m`$ and $`B_I\ne\varnothing`$. If no last-table block is complete, the projection contains the center of the square.

1. When the $w$ block is incomplete, take the apex $`u=(1/2,1/2), w=1/2`$. All four upper bounds hold with equality.
2. When the $w$ block is complete, there is no room for a complete upper bound. Take $`u=(1/2,1/2), w=0`$.

In either case use a layer coordinate satisfying the completed interval bounds, possible by nonemptiness. Thus eligibility requires a complete last-table block. Conversely such a block forces precisely

```math
 H_{E,i}=\{(u,0,i):u\in E\}\subset P
```

under $p$, since $`s_E,d_i\ge0`$ and $`0\le w\le s_E`$. The entire inverse image under $p$ of this segment is included at cost $`2m`$. Combining the cases gives the whole union, including every refinement by extra tight rows.

```math
 Y_h=\begin{cases}
 \varnothing & h\lt 2m,\\[2pt]
 p^{-1}\left(\bigcup_{(E,i)\in T} H_{E,i}\right) & 2m\le h\lt (L+1)m,\\[2pt]
 W^{-1}(\partial Q) & h\ge (L+1)m .
 \end{cases}
```

For the last line complete the $w$ block and one upper bound. This gives the full inverse image of the corresponding visible edge since $w$ is already zero there. At that width a section fixes $`t=1/2`$, $`w=0`$ and takes equal parts. In the middle range straight interpolation to equal parts deformation retracts the entire union onto a copy of the indicated subset of $P$, preserving $W$. It consists of two disjoint three-edge paths or four disjoint segments. Thus $`\widetilde H_1`$ vanishes throughout that range even though $`W(Y_h)=\partial Q`$. In both controls $`h_c=2m`$ and $`h_d=(L+1)m`$.

## Local flags and the effect of repetition

**Paths.** Each corner has both incident edges at the layer assigned to its horizontal edge. For either edge first, take the two complete layer blocks there, one per member of the certificate. Their common face has the chosen vertex as its whole image. Each adds $`2m`$ rows. Coverage gives the matching lower bound. Thus

```math
 h_f=2m,\qquad \frac{h_d}{h_f}=\frac{L+1}{2},\qquad a+b=m(L+18)+4 .
```

No bound depending only on visible dimension is possible. Even taking $`m=1`$ gives $`h_d/h_f=(a-17)/2`$. The two endpoint flags on a given vertical edge use different layers. Even knowing that the first face in each certificate maps onto its entire edge does not give a cycle.

**Separate edges.** A flag now costs

```math
 h_f=2m+\lceil m/2\rceil,\qquad
 \frac{h_d}{h_f}=\frac{(L+1)m}{2m+\lceil m/2\rceil},\qquad a+b=m(L+14)+4 .
```

For an edge $E$ and its endpoint on the transverse edge $F$, put the same full layer block for $E$ in both lists. Divide the $m$ parts of $`s_F-w`$ between them, with $`\lfloor m/2\rfloor`$ in the first and the rest in the second. Both lists are eligible. The first still maps onto $E$ and the intersection maps onto the vertex. For $`m=1`$ this uses a contained member of the full cover, which is allowed.

Conversely, below that width each eligible list must contain a layer block. For a nonempty intersection the two blocks must agree, since the four segments in $P$ are disjoint. Outside the shared $`2m`$ rows the union has at most $`2(h-2m)\lt m`$ rows. No further block is complete. Its image is still a full edge, so the second step fails. Doubling all negative rows by splitting changes the ratio from $`(L+1)/3`$ to $`2(L+1)/5`$.

**Why the scaling laws differ.** The lifts for arbitrary $m$ result from splitting each negative row at $`m=1`$ into $m$ parts. The intermediate sums can be removed by affine equations. More generally for a uniform split with projection $p'$ back to the given description, one has

```math
 Y'_h=(p')^{-1}(Y_{\lfloor h/m\rfloor}),\qquad
 h'_c=mh_c,\qquad h'_d=mh_d,\qquad
 mh_c\le h'_f\le mh_f .
```

For the equality of spaces, project any eligible list using its complete blocks. In reverse take all copies of each old list. The section by equal parts gives the homology comparison, as in [the degree scaling law](../cv-cohomology/blocks.md#an-exact-scaling-law-for-the-visible-degree). Lifting old flag certificates with whole blocks gives the last upper bound. Thus the ratio cannot decrease. It can increase because taking complete blocks need not commute with union of lists. In the second control the upper bound on $`h'_f`$ is strict at $`m=2`$.

If one instead imposed $`|J_q|\le h`$ on the **cumulative** list, both controls would have local threshold $`3m`$. Below it a nonempty eligible cumulative list completes only one layer block and projects onto an edge. At $`3m`$ one can use that block and then its union with a transverse upper block. The unbounded gap survives this stronger convention.

## Relifting and the transfer limit

With the same two visible squares, the identity lifts use $`a=b=4`$ and give $`h_f=h_d=1`$. In fact **every** bounded lift of this negative square within that four-row budget has ratio one. Its dimension lies between two and three. In dimension two the projection is an affine isomorphism and each of the four sides needs a row. In dimension three a bounded full-dimensional intersection with at most four rows is a tetrahedron, for instance by polarity about an interior point. Its four vertices must map bijectively to the four corners by extremality. Every triangular facet has image meeting the interior. Each visible edge has as full inverse the edge on its two lifts, cut out by two rows. Hence $`h_c=h_f=h_d=2`$. This covers any row-minimal bounded lift of this particular $Q$ by the direct budget alone.

The virtual model still allows unbounded fibers. [Fiorini, Kaibel, Pashkovich and Theis, v2, p. 2](https://arxiv.org/pdf/1111.0444v2#page=2) give bounded representatives within the same row budgets by equality slices after eliminating lineality, using that recession directions project to zero. The thresholds refer to the chosen bounded representatives. Equality of images does not identify marked faces across representations.

Full redesign may even change $Q$. On this control one may take a point at zero and the positive square $C$ at four rows total, outside the positive-dimensional test. This is a budget comparison only. The [earlier flag argument](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/full-reading/projection.md) at `5d05c21279c8f12e482f4054f6b169ffebb8042c` counts incomparable chains from **full** inverse faces. It gives no short simultaneous cycle on restricted faces. The [flag](../cv-cohomology/flags.md), [attachment](../cv-cohomology/attachment.md) and [block](../cv-cohomology/blocks.md) comparisons here are pinned at `9cf0960e80673312176e19eb4d8f5050a5e858ec`.

The missing implication is a joint incidence cost forced even after both lifts and the added body can change. A claim limited to short local chains on supplied lifts cannot supply it. The gap here is paid for by rows of those lifts and disappears even before changing visible bodies. No general claim for minimal lifts of other bodies follows. This adverse test leaves the [reviewed floor](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) at `7995a80a3cfed3df6e40979c78ce22c4dbd83a79` unchanged. It gives neither a gain beyond $`D\log D`$ at all large correlation sizes nor a reviewed transfer excluding any new range of costs toward the target of excluding every polynomial.

This is an author hand proof. It uses no randomness or approximation. The negative examples use only convexity, explicit deformation retractions and elementary homology. The nerve theorem enters the known forward implication. See the [finite checks, Lean coverage and source comparison](checks.md). Priority and independent verification remain open.
