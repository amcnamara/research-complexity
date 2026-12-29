# A converse with at most two ports per box

Without a supplied triangle the [forward reduction](copies.md) has a converse. It suffices to use box side $36$ and **one port in every occupied box**. The unoccupied boxes can have two ports. Every nonzero endpoint of the input graph corresponds to one full triangle and conversely. The **southwest label of the triangle itself** is the original endpoint bit, with no sign test. The identity of paths between endpoints can change.

We refine the [earlier constant-side placement](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/boxes.md#place-a-labelled-graph-on-constant-boxes). The original crossing tile has four ports, so keeping that tile as a single box would violate the new cap. We also control the internal seam of the inlet explicitly.

## Routing before refinement

Take the [source-valid exact directed graph](../../../../../../CONTROL.md) on $a$ bits with label $L$ equal to the first bit. The construction works for any circuit label with a common value on answers. Use $V=2^a$ vertices indexed from zero, mutual arcs only, and put $T=2V+2$. A coarse tile will be three boxes wide and three boxes high. Each half has $`T\times T`$ coarse tiles. Thus the actual grid has $t=3T$, $S=36$, $W=tS$ and $R=0$.

For each nonzero vertex $v$ use half $`s(v)=L(v)\mathbin{\oplus}[v\text{ has an outgoing but no incoming edge}]`$. In the joint array with $2T$ coarse columns reserve two columns
```math
c_{\mathrm{in}}(v)=2v+s(v)(T+2),\qquad
c_{\mathrm{out}}(v)=c_{\mathrm{in}}(v)+1.
```
All are distinct. The left columns end at most at $2V-1$, and the right columns run from at least $T+4$ to at most $2T-1$. For zero use only $`c_{\mathrm{out}}(0)=T-1`$.

For each arc $`u\to v`$, go up its outgoing column from row zero to row $u+1$, across that row to the incoming column of $v$, then down it to row zero. In the bottom row, join each vertex's incoming and outgoing columns if both are used. A lone incoming column terminates there. A lone outgoing one starts there, except that zero continues from the prescribed exterior inlet. Isolates use no routes. Loops use both columns and the join.

Each positive row has at most one horizontal route. Each column has at most one vertical one. A turn uses both its own row and its own column, so no third segment meets it. At an intersection of two through routes there are two adjacent entrances and two adjacent exits. All other ordinary tiles have at most two ports. There are two special tiles at coarse addresses $`(T-1,0),(T,0)`$. The first feeds the source column and the second has no route.

## Refinement into actual boxes

An ordinary coarse side with a route uses the middle fine box on that side. Fine ports on each wall occupy offsets $17,18$ in increasing horizontal or vertical order, except for the prescribed exterior inlet. Label the edge $01$ for entrance or $10$ for exit in counterclockwise traversal. Neighbors agree because the sign and order both reverse. Use background $2$ elsewhere on the perimeter.

* In an ordinary tile with zero or two ports, put the same pattern on its center box. Extend each used side straight through the middle box of that side. Leave other boxes blank.
* A single port occurs in the bottom coarse row on the north side. In local box coordinates start at $`(1,2)`$, go down to $`(1,1)`$ and east to $`(2,1)`$. In the right half stop there, entering from the west. In the left half continue north to $`(2,2)`$ and stop there, entering from the bottom. These directions are for a sink. Reverse the route for a nonzero source. This choice puts the original label on the same corner of every full face.
* At a crossing, connect each entrance to the unique adjacent exit. Use the entrance's middle side box, their common corner box and the exit's middle side box. These two runs use opposite corners and have no box in common. Leave the other three boxes blank. This changes the pairing of routes while preserving every incidence on the boundary of the coarse tile.

The blank box is all $2$. Give a one-port box interior label $2$, so only the face touching that port is full, with the sign of the port. For an ordinary through box, carry each binary label in counterclockwise perimeter order through subsequent $2$'s until the next binary label, cyclically. Keep the actual perimeter unchanged. On the first interior ring use the carried word at the perpendicular projection to the boundary. Both projections at a corner of the ring agree. Fill the rest of the interior with zero.

In the carried word the only changes are across the two ports, since one edge enters and one exits. All interior triangles use only binary labels. In a noncorner boundary cell meeting a $2$, the projected edge cannot be a port, so all binary vertices of that cell agree. A corner cell has three boundary $2$'s. This excludes every full face in a through box with the prescribed diagonal.

### The corner at the exterior source

Within coarse tile $`(T-1,0)`$ use local box coordinates from zero. Start at $`(2,0)`$ and go north to $`(2,1)`$, west to $`(1,1)`$, and north through $`(1,2)`$ out of the tile. Only the first box needs a special fill. In coarse tile $`(T,0)`$ only the neighboring box at local coordinates $`(0,0)`$ needs any non-background labels.

In the first box take offsets $`0\le x,y\le36`$ and use the following rules.

* All boundary vertices are $2$ except the bottom pair $`(35,0),(36,0)`$ and top pair $`(17,36),(18,36)`$, each labelled $0,1$ in that order. Also label $`(36,1),(36,2)`$ by $1$.
* Interior vertices are zero except that $x=35$ with $y\ge2$, or $y=35$ with $x\ge18$, gives one.
* Copy the three ones at offsets $0,1,2$ of the east wall to the west wall of the neighboring box. Its other labels are $2$.

The east wall has no port. The bottom edge at offsets $35,36$ is exactly the required exterior edge and the top pair feeds the next box. For cells touching the bottom, all binary vertices are zero except in the last cell, which is entirely binary. On the east side the two lowest cells are entirely binary and above them all binary vertices are one. At the top, only the cell over the pair can have both binary labels and it has no $2$. On the west side no vertex is one. The neighboring box has no zero. Hence neither box has a full triangle. This verifies the physical two-port cap even at the exterior corner.

## Every face and the cost

The only full triangles lie in the terminal boxes of the coarse bottom row. Each has just one port in its box. Its positive sign denotes a sink, negative a source. Undo the half offset and divide the coarse column by two, rounding down, to recover the vertex $v$.

| Half | Port of terminal box | Cell triangle | Southwest label at a sink | Southwest label at a source |
|---|---|---|---|---|
| Left | Bottom | Lower | $0$ | $1$ |
| Right | West | Upper | $1$ | $0$ |

Indeed, on a bottom port the counterclockwise edge starts at the southwest vertex. On a west port it ends there. The southwest vertex is on every triangle because of the diagonal. Its **literal label** is therefore the half bit XOR the negative sign indicator, exactly $L(v)$. The northeast vertex is $2$. This correspondence holds also on mixed inputs, on which no agreement is claimed.

If the common bit is $b$, all sinks are in half $b$ and all nonzero sources in the other half. Sign agreement and radius-zero coverage follow. There is one more sink than nonzero source by conservation. For $b=1$ the right sum counts all sinks. For $b=0$ it is minus the number of nonzero sources, possibly zero. Thus the threshold returns $b$. The grid supplies no answer in advance. The [forward construction](copies.md#all-answers-and-their-labels) on these images has just one copy per full triangle, so the round trip also preserves answer multiplicity and sign.

The implementation needs no array of tiles. Let $f$ be the combined fan-in-two gate count of the input proposal and label circuits. Decode coordinates by division by $36$ and $3$. At boundaries choose a fixed incident box, since the labels agree. Determine the possible column owner from the half, the half offset, parity and quotient by two. Check the assigned half by evaluating the vertex label and incidences, and handle zero separately. A vertical route is present up to its tail's row plus one, using the predecessor to identify the tail of an incoming column. For a positive row $j$ the only possible horizontal route has tail $j-1$. Check its range and mutual edge and compute the two columns to determine membership and direction. These rules include the corresponding end turns. Row zero uses the local incidences and the two special tile addresses. The remaining state, subdivision and label rules are constant tables.

There are constantly many proposal and label evaluations. The widths are $O(a)$ and all coordinate operations use comparisons, shifts, additions and division by fixed constants with bounded remainders. The gate count is $O(f+a)$. Including all wire names and the binary headers in [the grid format](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md#inputs-and-conventions) costs $`O((f+a)\log(f+a+2))`$ bits and polynomial time. For fixed locality, expanding the source tables gives $f=O(a)$. The interior grid circuit itself need not have fixed locality.

## Replay

[refine.py](refine.py) uses [the pinned coarse router and ordinary filler](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/routing.py) and [the corner rule](copies.py). It checks the physical faces and exact perimeter of 23 types of fine boxes. It checks every common wall and the full exterior in layouts for all partial injections on four vertices with the known source, and all assignments of the other three labels. The 312 layouts include 276 unanimous ones. The tests find 312 coarse crossings, 536,820 portless boxes, 408 single-port boxes, 24,372 double-port boxes and exactly 408 full faces at the predicted signed positions. All 408 southwest labels match the associated original vertex labels. The arbitrary-width argument and the wiring bounds are by hand.
