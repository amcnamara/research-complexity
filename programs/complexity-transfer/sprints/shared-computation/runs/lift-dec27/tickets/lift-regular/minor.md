# Routing a fixed local graph inside every sufficiently large eight-port graph

This is the step that gives a linear exponent on the **previously specified** family. It uses the actual shear edges of the [pinned construction](https://github.com/amcnamara/research-complexity/blob/b17b22d8af279e640c0116c137e3d3ed8b77ec4f/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/tickets/lift-width/width.md#the-explicit-cubic-graph). The general [Chuzhoy–Nimavat minor bound, v2, Theorem 1.1](https://arxiv.org/pdf/1901.09349v2#page=4) would give room for order $`q^2/\log q`$ vertices and edges of an arbitrary graph here. We only need graphs organized around the same four coarse moves.

Write $`G_q`$ for the undirected multigraph on pairs modulo $q$ with one forward edge for each of the moves

```math
U_i(X,Y)=(X+2Y+i,Y),\qquad V_i(X,Y)=(X,Y+2X+i),\qquad i=0,1.
```

Contracting the eight-cycles of the simple cubic $`H_q`$ gives $`G_q`$. Keep the moves distinct even when some endpoints coincide.

**Lemma.** Fix integers $`M\ge2`$, $`k\ge1`$, $`q\ge 100000M^3 k`$. Take a simple graph with the following layout.

* Its vertices are grouped in cells indexed by $`(a,b)\in(\mathbb Z/k\mathbb Z)^2`$. Each has at most $`34M^3`$ vertices and $`51M^3`$ internal edges.
* In addition each cell has $M$ outgoing edges for each of the four coarse moves, going to the indicated cell of $`G_k`$. All external ends in a cell are on distinct vertices, including the incoming ones. A move back to the same cell still has separate ends.

This graph is a minor of $`H_q`$. For a subcubic graph it occurs as a subdivision. There is no divisibility requirement on $q$ relative to $k$.

## A grid in each cell

Put $`L=q/k`$, $`\eta=1/L\le 0.001`$. Use integer fine vertices with representatives $`0\le X,Y\lt q`$. The cell and offsets are the integer and fractional parts in

```math
X/L=a+u,\qquad Y/L=b+v.
```

Keep the square $`0.1\le u,v\le0.4`$ of each cell. In the union of these squares we can use all horizontal and vertical unit grid edges as **two-edge paths**, with distinct intervening vertices outside the union. This leaves every direct shear edge between two square points available.

For a horizontal step from $`(X,Y)`$ to $`(X+1,Y)`$ use one of two intermediate first coordinates, keeping $Y$ unchanged.

* Minus uses $`X-2Y`$, going by the inverse of $`U_0`$ and then $`U_1`$.
* Plus uses $`X+1+2Y`$, going by $`U_1`$ and then the inverse of $`U_0`$.

Choose plus as follows, using minus in all remaining cases. The ranges in the last two columns are lifts of the intermediate offset before reduction modulo one.

| Row | Condition for plus | Minus | Plus |
|---|---|---|---|
| $`v\le0.155`$ | $`u\ge0.25`$ | $`[-0.21,0.05]`$ | $`[0.45,0.711]`$ |
| $`0.155\lt v\lt0.345`$ | Never | $`[-0.59,0.09]`$ | — |
| $`v\ge0.345`$ | $`u\lt0.25`$ | $`[-0.55,-0.29]`$ | $`[0.79,1.051]`$ |

Indeed the offsets are $`u-2v`$ and $`u+\eta+2v`$ modulo one. In each row these intervals miss $`[0.1,0.4]`$ and miss each other modulo one. Within one sign at fixed $Y$ the map on $X$ is a translation modulo $q$, hence injective across **all** cells. Distinct rows cannot collide. Transpose to obtain vertical steps. A vertical intermediate point has first coordinate in the band and second coordinate outside, so it cannot coincide with a horizontal one. This proves the grid claim even when $L$ is nonintegral.

## External edges

Every external edge uses **one** fine edge, always the pure move $`U_0`$ or $`V_0`$. The two versions of each coarse move arise from carrying zero or one across a cell boundary. For $`j=0,\ldots,M-1`$ put $`s=j/(1000M)`$. The table gives intended offsets in the tail and head cells.

| Coarse move | Tail | Head |
|---|---|---|
| $`U_0`$ | $`(0.12,0.12+s)`$ | $`(0.36+2s,0.12+s)`$ |
| $`U_1`$ | $`(0.36,0.38+s)`$ | $`(0.12+2s,0.38+s)`$ |
| $`V_0`$ | $`(0.11,0.145+s)`$ | $`(0.11,0.365+s)`$ |
| $`V_1`$ | $`(0.39,0.36+s)`$ | $`(0.39,0.14+s)`$ |

For tail offsets $`(u,v)`$ take the integer ceilings of $`L(a+u),L(b+v)`$. Use the **actual** image for the head. A tail offset increases by less than $`\eta`$, an image offset by less than $`3\eta`$. For example $`0.36+2(0.38+s)=1.12+2s`$, which gives precisely the extra unit of $`U_1`$. The margins to cell boundaries preserve every carry, and reduction modulo $q$ subtracts whole multiples of $k$ in scaled coordinates. All ends lie in the squares.

Each move permutes the coarse cells. Thus in each cell there are $`4M`$ left ends at $`u\lt0.13`$ and $`4M`$ right ends at $`u\gt0.35`$. All end heights exceed $`0.11`$. **On each side separately** their heights are distinct. The four groups start at $`0.12,0.38,0.145,0.365`$ on the left and $`0.12,0.38,0.36,0.14`$ on the right. Each group spans less than $`0.001+3\eta`$ and the nominal spacing within a group exceeds $`3\eta`$. Ends across opposite sides may have equal height.

## Disjoint connected sets for the vertices

Give the vertices of each cell distinct consecutive vertical grid columns beginning at $`\lceil L(a+0.15)\rceil`$. They all fit at $`0.15\le u\lt0.16`$. The left ends get the leftmost columns, in increasing height **from left to right**. The right ends get the rightmost columns, in increasing height **from right to left**. All vertices without external ends go in between.

For $h$ internal edges in a cell, start all columns at row $`Y_0=\lceil L(b+0.104)\rceil`$ and run them through $`Y_0+h`$, still below offset $`0.106`$. For a column with an external end, continue up to that end's height and turn horizontally to it. These extensions are disjoint. A lower turn stops at a column farther outside than any higher turn on that side. When the higher turn is made the lower column has already ended. The two sides occupy disjoint ranges even at a common height. This connects every end to its assigned vertex and leaves all low rows available on the right.

For each internal edge choose a separate row among $`Y_0,\ldots,Y_0+h-1`$. Use its two column points at that height. Send **both** through the fine $`U_0`$ and connect the images by the horizontal grid segment between them. The images lie in cell $`(a+2b,b)`$ modulo $k$, with

```math
0.358\le u+2v\lt0.372,\qquad 0.104\le v\lt0.106.
```

Thus all these segments avoid the columns and the turns. Only one source cell sends into a given destination cell, and its rows are distinct. This works also when the source is its own destination. All direct shear edges used here have both endpoints in squares. The two-step grid paths use intermediate points outside, so they are compatible with every direct edge. Contracting the columns with their extensions and shortening the internal connections proves the minor claim in $`G_q`$, hence in $`H_q`$.

For subcubic graphs take a tree in each branch set joining the ends of its incident edges. For degree three use the median of the three attachments as center. Coincident attachments allow zero-length arms. For degree two use either attachment. The arms meet only at their center. This is the [standard subdivision step used in the startup report](https://github.com/amcnamara/research-complexity/blob/5818c8aaf823d0ac52c7f7093bc221a891c0adf4/programs/complexity-transfer/sprints/shared-computation/runs/lift-dec27/reports/2026-12-27-032445-startup.md).

## Checks and scope

[Grid.lean](Grid.lean) proves `outside` and `separate` for the integer residues $`kX,kY\bmod q`$, scaled by $q$ instead of using decimals. The side conditions include $`1000k\le q`$. The two declarations use `propext`, `Classical.choice` and `Quot.sound`. Equal-sign injectivity, the rest of the layout and the passage to subdivisions above are hand proofs.

[grid.py](grid.py) enumerates all 1,256,400 horizontal unit steps for $`(q,k)=(1000,1),(2001,2),(3002,3)`$. The always-plus control hits the square union 5,151, 19,702 and 44,254 times respectively. Using the sign rule passes. The script tests the full column and interval layout of the [routed graphs](proof.md) for $`(k,M,q)=(1,2,800000),(2,2,1600001),(3,2,3199999),(2,3,5400137)`$, including all external labels, rounding and intersections. The last test has 3,196 branches and 4,794 connections. It represents long grid paths by their intervals. It does not enumerate the host.

The shared program search for Margulis expander minors, title searches for Margulis expanders and minors in expanders (S2AG CS v2 dated 2026-11-10 and arXiv metadata through 2026-12-25), and a web search on the same terms did not settle priority for this geometric step. Coverage is incomplete. The lemma concerns these particular local graphs and shears. It gives no improvement for arbitrary source graphs or arbitrary expander hosts.
