# Replaying the dense construction

Run in this directory with Python 3.12 or later, without `-O`. [layout.py](layout.py) uses only the standard library. The checks in [verify.py](verify.py) read the published printers and framed walk via `git show` at `b3ebd63eb4f4bdbb8b5e5e14cad952e7435298b1`.

```sh
python3 -B layout.py 2
python3 -B layout.py 2 --stream | wc -l
python3 -B verify.py
```

The first command prints the grid size, actual number of crossings and quantitative bounds from [the triangulation proof](grid.md). The second consumes a JSON Lines stream with a header followed by every level, including idle ones. A reading level gives every window's starting strand, original indices, signed local geometric word and closed polygon in unit grid vertices. Heights start at the top of the box, with nine units before the first reading. The stream describes the actual drawing and markings. The tetrahedra and their incidences are specified by the construction in the proof. The stream does not enumerate those tetrahedra.

## Geometry of the readings

For each of the two window shapes the check walks every edge and tests unit length, avoidance of closed tubes, strict containment and absence of any repeated vertex except the terminal return. Integral grid and tube coordinates make checking unit endpoints sufficient here. Recover the signed word by recording horizontal crossings of cuts from the back of each port square to the rear wall at $x=c+1/2$. The cuts exhibit the standard free generators accessed from the front. This recovers all $16$ and $254$ letters. The two walks have $1056$ and $27412$ edges before the final subdivision.

For each width $1$ through $64$, propagate distinct strand names through every routing crossing. Check disjoint active slots in each level, the exact successive ports of every window, occurrence of each required subset once, the level and crossing totals and return to the identity. [Meet.lean](Meet.lean) covers the all-width position calculation as detailed in [the schedule proof](network.md#exactly-one-meeting).

## Filled actions and adverse control

At the fixed first meridian $(12)(34)$, form the local tables by trying all $15^3$ triples of double transpositions through ten ordinary Hurwitz moves. Chain every closed triple and test the published filling word, including the hidden last block. For each survivor compare every original based mark with the routed word on the actual labels reached by the signed crossings. Check the trace, parity interpretation, multiplicities for every visible vector, and full return of the colors. As an adverse control use the product of the two local singleton readings with the second inverted, omitting the alignment word.

| $n$ | Filled tuples | Zero vector | Individual elements changed | Trace errors | Trace errors in adverse control |
|---|---|---|---|---|---|
| $1$ | $16$ | $8$ | $0$ | $0$ | $0$ |
| $2$ | $536$ | $8$ | $512$ | $0$ | $512$ |
| $3$ | $2080$ | $8$ | $4480$ | $0$ | $2944$ |

The changes and errors count readings, including all pair windows. The zero counts are before multiplying by $15$ and dividing by $120$, so the padding-only class remains unique.

## Printed geometry and peripheral walk

Compare every signed slot and exponent with [the row generator](../one-filling/filling.py), and check the total counts while consuming the complete stream. At each size take one zero and one all-ones visible example from the enumeration. Run [the independent physical traversal implementation](../framed-period/replay.py) on the source, the original expanded word and the routed parallel expansion. The wiring, tour, raw longitude image and preferred longitude image agree across all three. The writhe of the last two agrees exactly and differs from that of the source by a multiple of $60$.

| $n$ | Expanded crossings | Routed crossings | Routed writhe |
|---|---|---|---|
| $1$ | $267620$ | $267620$ | $42020$ |
| $2$ | $579870$ | $579902$ | $71070$ |
| $3$ | $1011160$ | $1011256$ | $103960$ |

These checks sample the large diagrams and do not establish hyperbolicity, the general framed period, or the global topology of the triangulation. They are tests by the author, separate from independent review.

## Local subdivision

Run `python3 -B mesh.py`. The [template check](mesh.py) gives integer coordinates in twelfths, triangulates the two kinds of unit cube and checks the absolute volumes, multiplicities of triangular faces, agreement at height cuts and absence of any prism straddling an integral tube or miter plane. Both templates have $72$ nondegenerate tetrahedra and identical four-triangle height faces.

The cap and each sign of crossing are also built from the prisms. Delete interior faces and the port disks, and count the remaining polygons before fanning. In each case all edges occur twice except the prescribed eight-edge port rims. Each connected component has Euler characteristic zero. There are $320$ polygons for the cap with its two ports joined and $768$ per crossing box with its four ports joined in two transposed pairs. This checks local incidence and connectivity. The global preferred chart, disk attachment, collar overlay and final star counts are hand arguments in [grid.md](grid.md).
