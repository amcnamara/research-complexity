# Which splits of the square grid are planar?

CLOCK · [connected cells](../logic-clock-connected/ports.md) · [cubic cells](../logic-clock-cubic/spectrum.md) · candidate

Both published square constructions have planar realizations **at their existing vertex counts**. The [connected proof](../logic-clock-connected/squares.md#machine-and-exact-cost) already sketches this for free tips. Here is a criterion that also detects a wrong split even if one could redraw the whole graph. It handles clipped permutation cycles in the cubic case. Coordinates and rotations in this argument are for proving existence. The first-point test only receives the adjacency relation and its singleton.

## A local obstruction with a global converse

Start with the ordinary rectangular grid of unit steps, with no wraparound. Replace each site by two hubs joined by a path. Each incident grid edge uses exactly one of the hubs at each end. A hub serves at most two distinct directions. Allow parallel copies of a grid edge with the **same** two hubs, local returns at a hub and subdivisions. Port rotations are free. For now regard this as a multigraph. The physical replacements below produce simple graphs.

**Criterion.** A planar drawing exists if and only if at every interior site the two directions assigned to each hub are consecutive in the circular list $E,N,W,S$. The condition is empty if a side length is at most two.

**Necessity.** Suppose the east and west neighbors go to one hub $H$ and the north and south neighbors to the other $V$. Take the surrounding three-by-three subgrid. Delete unused edges and extra copies, suppress subdivisions by contraction, contract the eight surrounding sites each to one point and reduce the rim through the four corners to the cycle $E,N,W,S,E$. Keep the central link $HV$. The result has the two parts

```math
 \{N,S,H\},\qquad \{E,W,V\}.
```

All nine cross edges are present. This is $`K_{3,3}`$. It has no plane drawing since each face would have length at least four, forcing at most $`2\cdot6-4=8`$ edges by Euler's formula. Deletion and contraction preserve planarity. Thus a single opposite split obstructs **every** drawing. For instance, interchanging the north and west attachments at just the central tree of the free three-by-three example does this while leaving all individual cell trees planar.

**Sufficiency.** Draw the grid first. Use disjoint small disks around its sites and narrow strips around the remaining open edges, disjoint except where they end on disks. Reserve a short interval on the disk boundary for each incident strip, with one point for each strand. In cyclic order each hub's intervals form one block. This is automatic at a boundary site with at most three directions. When both blocks are present, cut the disk by a chord between the two gaps. Put a hub on each side, with its spokes to that block and its link to the midpoint of the chord. Choose the hubs off all lines through two of their required ends. The two fans then fit by convexity. An empty block needs only a short branch toward a spare interior sector. Two empty blocks give an isolated site. Draw returns in small sectors at their own hubs.

Choose the order of strands for an edge at one end and the reverse circular order at the other. They can now run side by side through its strip. All choices can be made simultaneously because the strips have disjoint interiors and the orders inside each interval are free. Subdivide on the drawn arcs. This uses one global grid drawing, with no constraint on an outer boundary beyond the actual missing edges.

Both implications survive the two CLOCK decorations. For necessity, delete the pendant parts and local returns, keep one strand per grid edge and one path through each diamond, then contract the chains to recover the simple split graph. Conversely each chain can be drawn in its own strip and each private pendant part in a small sector. The details below identify exactly which ends and sectors are needed.

## An integer drawing for the free tips

Use the [published codes](../logic-clock-connected/ports.md#layout) at `f7531c6fe49f247d65cfa2838e578a4c18265f39`. For $q$ letters take $k=q+10$, and set

```math
 c=3+8(k+1),\qquad L=2k+1,\qquad d=10L,\qquad B=6d+10 .
```

A site $(i,j)$ uses local coordinates relative to $(Bi,Bj)$. Put the root $R$ at $(0,0)$ and the other hubs $O,I$ at $(d,d),(-d,-d)$. Their groups are $E,N$ and $W,S$ respectively. The following segments use the actual vertices, even at a missing neighbor.

* Draw the two paths from $R$ to $O,I$ by $L$ equal steps each. In each path the first $k$ new points form the root arm, the next edge is the tip join, and the last $k$ steps traverse the other arm backwards.
* From $O$ use the directions $(2,-1)$ and $(-1,2)$ for arms $4,5$. From $I$ use their negatives for arms $7,8$. Add the direction times the scalar $20u$ at arm position $`1\le u\lt k`$, then times $d$ at position $k$. Thus the tips lie at $(3d,0),(0,3d),(-3d,0),(0,-3d)$ in code order. Join only facing pairs $4,7$ and $5,8$ between neighbors, along the axial gap of length ten. A free tip ends at exactly the same point.
* For every arm, add $(1,0)$ to its coded position to obtain its side leaf. Put the $c$ tail points at $(-u,u)$ for $`1\le u\le c`$.

To verify this drawing, the three northeast carriers have equations and intervals

```math
 x=y,\quad 0\le x\le d,\qquad
 x+2y=3d,\quad 0\le y\le d,\qquad
 2x+y=3d,\quad 0\le x\le d .
```

Their pairwise intersections consist of $O$. The reflected carriers meet them only at $R$. The tail fits in the spare quadrant since $`c=8k+11\lt 3d`$. Every leaf anchor has its interval parameter between $10$ and $d-10$ because all codes are between $2$ and $k-2$. Moving it horizontally by either sign of a nonzero distance at most one stays strictly in its quadrant inside the box and misses all carriers and the tail. This follows by substitution into the three equations. Two such leaf segments pointing to the right cannot meet since their distinct anchors are on the ten-unit lattice. [Geometry.lean](Geometry.lean) verifies these inequalities and the lattice separation. The closed site boxes have radius $3d$ in the maximum norm, so they are disjoint. Each joining segment runs only in its own gap, meeting a box just at its tip. This also covers a lone site with four free tips.

For a square of side $s$ the drawing has

```math
 n=2cs^2,\qquad m=(2c-1)s^2+2s(s-1),\qquad f=1+(s-1)^2.
```

Here each site is a tree before the joins. The integer drawing fits in side $Bs$ and hence area $`O_q(n)`$. It is bipartite as well. Alternate root colours by site parity, use the opposite colour at each of the other two hubs and alternate on the odd-length hub paths. Pendant trees extend this colouring. There is no colour input.

## A simultaneous drawing for the cubic joins

Use [the two-permutation tests](../logic-clock-cubic/blocks.md) at `3de535068cbeadb1d0d4fb7a66a988201ad43e3f`. Here every arm ends at a join, even beside a missing logical direction. At equality the covered cells have two permutations. For each index look at the forward and backward neighbors, discard the site itself and collapse duplicates. A distinct neighbor changes exactly one parity bit. There is at most one neighbor per changed axis for each index. At a site with bits $p,r$ the assigned indices in cyclic order are

```math
     (E,N,W,S)\longmapsto (p,r,1-p,1-r).
```

The corresponding hubs are $X$ for index zero and $Y$ for one. Their arm codes in order toward the root, outward, inward are $(2,3,4)$ and $(5,6,7)$. Thus each pair is consecutive, as checked by `parity` in [Geometry.lean](Geometry.lean). The changed bit ensures the reverse reading assigns the same index. Distinct indices cannot both use the same neighbor, since that would give opposite logical steps to the same site in the recovered rectangle. Every physical step to a different site is a logical step. These arguments apply to any covered square satisfying the decoder, even before choosing a particular realization of the permutations.

At a hub two distinct neighbors give two single strands. One distinct neighbor gives a transposition with two strands in **one** strip. With zero distinct neighbors there is a fixed point with its two ends at that hub. With the hub-to-root branch first, use the circular order outward then inward for a transposition at **both** ends. The outward strand leads to the inward end and vice versa, so the orders of the two physical strands as seen around the two disks are reversed. For a fixed point draw the return as a small loop with both arms inside the disk, separate from the link to the other hub. In the one-cell case each hub has its own return. The root and its tail fit along and beside the link between hubs.

There is a useful sensitivity check on the choice of rotation. In a rectangle with both sides at least two, a doubled edge has a second route between its hubs around an adjacent unit square using their root branches. Thus the two strands and that route form three internally disjoint paths. At the two ends their orders must reverse in any plane drawing, by separation along the cycle of two paths. Flipping just one hub violates that rotation constraint. On a one-dimensional path the doubled edge separates the two sides after both strands are removed, and the two sides can lie in different faces of the doubled edge. A failed rotation alone would be insufficient to prove nonplanarity of the graph.

For [the physical replacements](../logic-symmetry-regular/diamonds.md#building-the-graph) at `6bccf8a91ff0ad0fd379e548d16a485af53ca1d9`, place each diamond in a separate disk with both tips on its boundary. Draw the four-cycle through tips and middle pair and insert the edge between the middle vertices as a diagonal. A cap is a $`K_4`$ with one edge subdivided. Choose that edge on the outside of a planar drawing of $`K_4`$ so that the subdivision vertex can attach to the marker. The caps attach at one point each, and the capped tail fits in a separate free sector. With finitely many disjoint arcs one can choose all these disks small enough before making any replacements. A return now uses two distinct arms and a simple tip join. The two strands of a transposition use four distinct tips. No actual loop, parallel edge or crossing is introduced.

For a physical alphabet of size $q$ the cost is still $C=64(q+9)+128$ vertices per site, all of degree three. Hence $`n=Cs^2`$, $m=3n/2$ and $f=n/2+2$. For existence at every side, cycle around each full block of each offset two-by-two partition, transpose a clipped pair and fix a clipped singleton, exactly as in [the reverse construction](../logic-clock-cubic/blocks.md#from-any-rectangle-to-two-permutations). Neither the drawing nor the formula needs to pad the boundary.
