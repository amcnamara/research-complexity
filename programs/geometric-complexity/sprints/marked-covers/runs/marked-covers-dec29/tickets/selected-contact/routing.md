# The original graph as a minor of the contact graph

**Routing lemma.** Let $W$ be a connected closed simplicial PL 3-manifold. In the contact graph $H$ of the [second-subdivision drilling](../hyperbolic-loops/framing.md) at `f292bed5d71d7bc09ded8f9fc13ea1a0b175c131` there are disjoint trees $`B_v`$ for the vertices $v$ of $W$ and internally disjoint paths $`Q_e`$ of length eight for the edges $e$ of $W$. Each path meets the trees only at its two ports, one in each endpoint tree. Distinct paths have distinct ports. Collapsing the trees and reading each path as its original edge respects the maps to $W$ up to homotopy. Everything fits in the two already required barycentric subdivisions.

In particular, for **any** rooted spanning tree $S$ of the original graph there is a spanning tree $R$ of $H$ with one reserved edge $`a_e`$ outside $R$ for each chord $e$ of $S$. The based fundamental loop of $`a_e`$ maps to the based fundamental loop of $e$, under a single basepoint identification and with compatible orientations.

## Flags in two subdivisions

Write $`K=\mathrm{sd}\,W`$. A vertex of $K$ is a nonempty simplex of $W$, represented by its barycenter. We use the same letter for that simplex and its representative. An edge of $K$ is a strict inclusion, written $ab$, and a triangle or tetrahedron is a longer flag. A type such as $023$ lists the dimensions in $W$ of the three entries of a flag.

The second subdivision is $`\mathrm{sd}\,K`$, colored by dimensions **in** $K$. The two classes of selected edges of colors $01$ and $23$ in this subdivision give precisely the following vertices of $H$.

* A left vertex $D(p;ab)$ is an endpoint $p$ of an edge $ab$ of $K$ together with that edge.
* A right vertex $E(F;T)$ is a triangular face $F$ of a tetrahedron $T$ of $K$ together with that tetrahedron.

They are adjacent exactly when $ab$ is an edge of $F$. Indeed $p,ab,F,T$ then form the complete flag for one second-subdivision tetrahedron. Its zero-handle is this contact. Thus the right vertex touches all six endpoint incidences of its triangle. We use the [geometric realization of a contact](../lifted-linking/matrix.md) at `21c26e61f65d1b2c364d557607267a3864726192`, through the center of that small tetrahedron. It lies in $T$.

## A tree at each vertex

Fix an old vertex $v$. For every incident tetrahedron $t$, face $f$ and edge $e$ of $W$, use the left vertices $D(v;vt)$, $D(v;vf)$ and $D(v;ve)$. The last are the ports.

1. For each incidence $`v\subset f\subset t`$, join $D(v;vf)$ to $D(v;vt)$ through $E(vft;veft)$, choosing any $e$ in $f$ through $v$. These right vertices have type $023$ in their first entry and are distinct. The result is connected because the triangles in the link sphere of $v$ are connected across sides, and every link edge is on a triangle. Take a spanning tree of this connected graph.
2. For each $e$ through $v$, choose any $`e\subset f\subset t`$ and attach $D(v;ve)$ to $D(v;vt)$ through $E(vet;veft)$. The new right vertices have type $013$, one per port. This adds leaves by two-edge paths.

Call the resulting tree $`B_v`$. Its left vertices specify $v$ as first endpoint, and the right triangles specify $v$ as their unique old vertex. Hence these trees are disjoint. They lie in the closed stars of their respective vertices. With a bound of $B'$ tetrahedra per old vertex each tree has $O(B')$ vertices by counting flags in these stars.

## Eight edges per old edge

For $e=vw$ in $W$, choose a face $f$ containing $e$ and let $`t_0,t_1`$ be its two distinct incident tetrahedra. The following display lists a single path in order. The common middle vertex is $D(e;ef)$.

```math
\begin{aligned}
D(v;ve)&\longrightarrow E(vef;veft_0)\longrightarrow D(e;ve)\\[0pt]
&\longrightarrow E(vef;veft_1)\longrightarrow D(e;ef)\\[0pt]
&\longrightarrow E(wef;weft_1)\longrightarrow D(e;we)\\[0pt]
&\longrightarrow E(wef;weft_0)\longrightarrow D(w;we).
\end{aligned}
```

All incidences follow from the endpoint rule. The two cofaces of $f$ separate crossing the half-edge from turning at its midpoint. The four right vertices have type $012$ and record $e$ in the triangle. For each endpoint they differ by the coface, and the endpoints differ in their first flag entries. The three internal left vertices record the old edge $e$ as their **endpoint** and differ in their incident edge of $K$. Thus this path $`Q_e`$ is simple, avoids every branch tree internally and shares no vertices with any other edge path. This includes other edges choosing the very same $`f,t_0,t_1`$. Its realization lies in the closed star of $e$.

## Homotopy, basing and the tree extension

The port $D(v;ve)$ is realized on the old edge $e$. Move it to $v$ along that edge. Contract each tree to $v$ in the closed star of $v$ with exactly those port tracks. For instance use the straight contraction to the common vertex in each simplex of the star. Each path $`Q_e`$ then deforms to $e$ with the prescribed endpoint tracks, since its entire boundary prescription for a homotopy square lies in the contractible closed star of $e$. These homotopies agree at the ports. This proves the assertion about the maps to $W$.

Choose a root in $`B_o`$ for the old root $o$. Include in $R$ all the branch trees and the full paths for the edges of $S$. Each such path connects previously separate components. For each remaining $`Q_e`$ omit exactly one of its edges $`a_e`$ and include all the others. Both remaining portions are attached at just one end to the tree built so far. This gives a tree spanning the entire model. The graph $H$ is connected by the dual graph argument in [the drilling proof](../hyperbolic-loops/framing.md). Extend to a spanning tree by attaching fresh vertices. This extension leaves the unique paths between model vertices unchanged.

The loop based at the chosen root going by $R$ to the tail of $`a_e`$, across it and back by $R$ now follows the tree path to the first port, the **whole** $`Q_e`$ and the tree path back from the second port. Contraction of the model gives exactly the $S$-based chord loop, with possible backtracks. The track of the single root under the contraction identifies the basepoints for every chord at once. In particular any simple cycle whose other edges lie in $S$ becomes a simple fundamental cycle upstairs in $H$. Surjectivity of $`\pi_1 H\to\pi_1 W`$ alone would not prove this.

## Disjointness and cost

The auxiliary graph as drawn can touch an old edge at a disk center. The actual drilled knot and its tube lie on the dual cores and in the zero-handles away from the entire primal graph. Even the auxiliary realization can be made disjoint. A closed selected dual disk meets the primal 1-skeleton of $`\mathrm{sd}\,K`$ only at its center, by the flag description. In a polygonal disk chart draw new spokes to the same boundary contacts from a nearby interior point chosen so no spoke passes through that center. They meet only at their new hub. Distinct disks meet only at the contacts. This change is homotopic in the disks with the boundary contacts fixed, so it preserves the common based statement using the extra root track. The old graph is a subgraph of the subdivided primal graph.

All flag choices and tree choices can use label order. The model has size linear in the number of tetrahedra by counting incidences. There are boundedly many local possibilities for fixed $B'$. The model selects edges in $H$ for the subsequent construction and adds no triangulation cost.
