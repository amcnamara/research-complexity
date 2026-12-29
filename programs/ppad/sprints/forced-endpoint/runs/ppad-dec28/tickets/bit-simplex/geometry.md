# A signed triangle for each endpoint, with the bit read from its column

GEOMETRY · 29 December 2026 UTC · Candidate proof for [alternative](../../../../../../OBLIGATIONS.md) · No independent review or priority claim

## Statement

Take the [program input](../../../../../../CONTROL.md) at revision `3d83b1bf44fffae6a0574ee61e6fc02b9f5e9875`. There are $`M=2^m`$ vertices, $`m\ge 1`$. Use the edge $`u\to v`$ exactly when $`S(u)=v`$ and $`P(v)=u`$. Assume $`P(0)=0`$, $`S(0)\ne0`$ and $`P(S(0))=0`$. A loop contributes once each way. A genuine endpoint has exactly one incident direction. Exclude zero. The colour of a vertex is its most significant bit.

Fix the right triangle $`x,y\ge0,\ x+y\le L`$ with $`L=64M`$. Take integer vertices, unit horizontal and vertical edges and the northwest to southeast diagonal in every square. Include the lower half squares along the hypotenuse. Put $`a=24M`$. On the base use label $1$ up to and including $`x=a+7`$ and $2$ thereafter. On the remaining boundary above the base use $0$. These are Sperner labels for corner labels $1,2,0$ in counterclockwise order. The triangulation and boundary depend only on $m$.

For a full triangle (labels $0,1,2$), define its sign to be $+1$ when the labels in counterclockwise order are cyclically $0,1,2$, and $-1$ otherwise. Let $X$ be its least horizontal coordinate. Its bit is $`[X\ge L/2]`$. The geometric decision takes an explicit label circuit with this boundary and asks for the common bit of **all** full triangles when it exists. Mixed answers are free. Coordinates and the circuit are part of the cost. The boundary can be imposed by the format.

**Claim.** A uniform deterministic map gives a labelling for which the full triangles are in bijection with all nonzero genuine endpoints, even on mixed instances. The triangle at vertex $v$ has sign $`\deg^-(v)-\deg^+(v)`$. The inverse is

```math
v=\left\lfloor\frac{X-a}{16}\right\rfloor,\qquad
[X\ge L/2]=[v\ge M/2].
```

In particular both promised sides, uniqueness, multiplicities by sign and colour, and disagreement off promise survive. There is no requirement that a particular path connects the same two endpoints after routing.

## The directed grid

Use tiles $`Q_{ij}`$ with southwest corner $`(a+16i,1+16j)`$, side $16$, for $`0\le i,j\lt M`$. The farthest corner has coordinate sum $`56M+1\lt L`$. Assign vertex $i$ to $`Q_{ii}`$. Discard loops. From each edge $`u\to v`$ route a horizontal sequence of adjacent tiles from $`(u,u)`$ to $`(v,u)`$ and then a vertical sequence to $`(v,v)`$. Add one incoming crossing through the bottom of $`Q_{00}`$.

A row belongs to one tail and a column to one head. Mutuality therefore puts at most one crossing on any shared side. In each tile write $+1$ on the sides where a route enters, $-1$ where it exits and $0$ elsewhere. Call the four entries the word of the tile.

* Away from the diagonal, visits enter and leave in pairs. Even at a crossing the sum is zero.
* On the diagonal, a horizontal visit can only begin and a vertical visit can only end. At zero the extra entry balances the known exit. Every other diagonal tile is balanced or has just one active side of the claimed sign. Isolated vertices and discarded loops give zero words.

There is no need to trace a route. Define $`c(u,v,k)=[u\le k\lt v]-[v\le k\lt u]`$. In row $j$ let $d$ be its mutual successor, defaulting to $j$. In column $i$ let $p$ be its mutual predecessor, defaulting to $i$. The bottom, right, top and left entries are respectively

```math
\big(c(p,i,j-1)+[i=j=0],\ -c(j,d,i),\ -c(p,i,j),\ c(j,d,i-1)\big).
```

## Filling a tile

All boundary vertices are zero except for two marks per active side. Use offsets $7,8$ in **increasing Cartesian coordinate** along the side. Read the two marked vertices in counterclockwise traversal of this tile. Give them labels $1,2$ for an entry, $2,1$ for an exit. On the other tile both the sign and traversal reverse, so every shared vertex agrees. In contrast, using offsets $7,8$ from each traversal's start would place the second pair at Cartesian offsets $8,9$.

**Balanced word.** Traverse counterclockwise from the southwest corner, lifting labels modulo three to integer heights $h$ starting at zero, with increments in $`\{-1,0,1\}`$. Each active side contributes three equal unit steps of its sign. Thus the lift closes. There are at most six positive steps and the range is at most six.

The boundary lift is $1$-Lipschitz for the maximum coordinate distance $`d_\infty`$. On a single side this follows by the step bound. Opposite sides are distance $16$ apart. On adjacent sides a distance below six puts both vertices within five steps of their common corner, where neither height has changed. For all greater distances the range bound suffices. For rim $R$ set

```math
H(z)=\min\left(\max_{q\in R}h(q),\ \min_{q\in R}\big(h(q)+d_\infty(z,q)\big)\right).
```

The rim inequalities and the term with $`q=z`$ give equality with $h$ on the rim. The minimum of these $1$-Lipschitz functions is $1$-Lipschitz. Use $`H\bmod 3`$ as label. All four vertices of any unit square have integer heights differing by at most one, hence at most two labels. This rules out even oppositely signed pairs of full triangles at crossings. The cap keeps an empty tile zero.

**One active side.** Set the whole interior to zero. The only possible full triangle includes the edge joining the two marks. Exactly one triangle in this tile contains that edge. Its third vertex is zero. Reading that boundary edge counterclockwise gives the claimed sign. The adjacent tile has its own proof, even when it too has one active side. Both arguments work for either diagonal independently in every whole unit square.

**Exterior.** Use zero at every still unlabelled vertex. The only nonzero marks on the tile rectangle's exterior are at $`(a+7,1),(a+8,1)`$, with labels $1,2$. Above the base strip, every triangle outside the rectangle is zero. In the strip $`0\le y\le1`$, squares to the left of the change use only $0,1$, those to the right use only $0,2$ (including the final half square), and the square over the change uses only $1,2$. No simplex straddles a tile edge in its interior. This accounts for the outer boundary and all shared facets.

The unique full triangle of a one-sided tile lies in a unit square whose least horizontal coordinate is between $`a+16v`$ and $`a+16v+15`$ inclusive, even when its marked edge is on the right wall. This proves the inverse and the bit formula. The sum of all signs is one by cancellation of directed edges with the distinguished source removed.

## Subdivision and a wrong-bit control

Consider any finite conforming straight subdivision, using the same subdivision on both sides of a facet. Assign each new vertex a label from the vertices of its smallest original face. A full child must lie in a full parent since every child's labels come from that parent. The vertical midline is a union of grid edges. No nondegenerate child can move to the other side, even if two of its vertices touch the line.

For an exact signed bijection order the original vertices globally, for instance lexicographically, and choose the least vertex of the smallest containing face. In a full parent with ordered vertices $A,B,C$, all points off $BC$ inherit $A$, points on $BC$ except $C$ inherit $B$, and only $C$ inherits $C$. Just one child touches the final subedge of $BC$ at $C$ from inside this parent. It is the unique full child. Its third vertex lies on the same side of the oriented line $BC$ as $A$, so its sign is unchanged. This applies round by round. The combinatorial claim makes no assumption of efficient access to arbitrary subdivisions. On a regular refinement by an integer factor $r$, parent and smallest face follow by division and testing the grid lines and diagonal, at polynomial cost in $`m+\log(r+1)`$ with binary coordinates.

The face condition matters. Use $`m=1`$, only the edge $`0\to1`$, hence red. The base strip square over the change has labels $1,2,2,1$ from southwest counterclockwise. Bisect its shared northwest to southeast diagonal and split both incident triangles to that midpoint. Giving the midpoint label zero adds two full blue triangles of opposite signs. The outer boundary, conformity and signed total all survive. A signed count alone would miss the failure.

## Cost and consequences

For fixed $K$, compile each local output table into $`O_K(1)`$ fan-in two gates reading its named wires. Computing $`S(j),P(S(j)),P(i),S(P(i))`$ and testing mutuality uses $`O_K(m)`$ gates. Tile selection uses offsets, constant shifts, comparisons and subtraction on $`O(m)`$ bits. At a shared vertex choose any incident tile inside the rectangle, clamping at its far edges. The tile word and within-tile offsets index a constant table. Thus there are $`O_K(m)`$ gates with $`O_K(m\log(m+1))`$ printed bits including wiring. For general input circuits with $g$ total gates the bounds become $`O(g+m)`$ and $`O((g+m)\log(g+m+1))`$. One can print these descriptions in polynomial time by copying circuits a constant number of times and writing the indicated elementary operations. The exponentially many simplices are implicit. No advice, random bits, precision loss or path traversal is needed.

A triangle code uses its unit square's lower coordinates and a half selector, of length $`2(m+6)+1`$. Its bit is a single input position, and the entire inverse takes $`O(m)`$ bit operations. Forward witness placement uses the incident direction from the original maps and the unique triangle at the specified side. A separator on the geometric descriptions gives a separator on the input descriptions with the printing cost plus its time at the new length. Malformed inputs and invalid sources can be handled arbitrarily after a polynomial syntax and source check. No promise recognition is required.

The labelling circuit has general locality. Even with free outer boundary labels, at $`(a+7,1)`$ changing any one horizontal address bit in positions $4$ through $`m+3`$ (zero based) changes label $1$ to $0$. For positions through $`m+2`$ it moves to another bottom tile. At $`m+3`$ it moves outside the rectangle since that bit of $a$ is one. Thus at least one of two binary label outputs reads an unbounded number of coordinates. This obstruction concerns this encoding. A lower bound for the whole geometric class would need a reverse comparison to imply the same for fixed-locality graphs.

## Evidence and comparison

The prediction before comparison was a signed bijection with re-pairing allowed at crossings. [Chen and Deng, TR06-037 (2006)](https://eccc.weizmann.ac.il/report/2006/037/download/), Definition 3, Lemma 3 and Section 5 through Theorem 1, already preserve leaves at planarization and decode **any** trichromatic triangle to a noninitial leaf. Their normalized source points to the all-ones string. They use side $`2^{2m+5}`$ and an affine leaf placement. Consequently a common bit obtained by decoding a leaf is already implicit in that comparison. See also the [ICALP version](https://doi.org/10.1007/11786986_43) and [journal version](https://doi.org/10.1016/j.tcs.2009.07.052). Here the side is linear in the vertex count, the bit is a literal geometric half, and the proof gives exact signed fibres and a subdivision rule. These are differences from the cited statement and construction. Priority is open. The proof uses no external completeness or hardness assumption.

The scoped and historical searches for Sperner and the semantic query for Sperner, End of Line and triangulation returned general cubical parity and unrelated results. The local history index warned of staleness. The academic title and citation checks used S2AG CS v2 of 10 November 2026, arXiv 316 with changes through 25 December, and Crossref-to-arXiv July 2026. Neither Chen–Deng DOI resolved in that subset. The [path-following comparison](https://arxiv.org/abs/1506.04882) concerns a particular solution. The local citation edges were incomplete. Locators above use the inspected report, without assuming identical numbering in later versions. No exhaustive edition or priority audit was possible.

* [Finite checks](tiles.py) cover all $19$ balanced and $8$ one-sided words, both diagonals per square, $534$ compatible ordered seams, every valid-source pair on one or two bits ($912$ blue, $1826$ red, $336$ mixed), nine complete meshes including cycles, crossings and disconnected components, and the bad refinement.
* [Lean](Filling.lean) checks extension from consistent finite height data, absence of full triangles for that filling, and the signed one-port square. For Lean 4.19.0, `#print axioms` gives `propext` for `extends_data`, `propext`, `Classical.choice` and `Quot.sound` for `no_full`, and none for `port`. The boundary hypotheses, routing, subdivision and costs are hand proofs.

Replay from the repository root.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-simplex
python3 -B "$d/tiles.py"
(cd lean && ~/.elan/bin/lean "../$d/Filling.lean")
node graph/github_math.cjs "$d/geometry.md"
```
