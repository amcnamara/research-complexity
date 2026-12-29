# A three-edge reading in a fixed local mesh

Work in a straight portion of the [integer grid](../dense-loops/grid.md) at `0b11c8d638ede05f612345783e455e955aa9975e`, **after** the face-poset subdivision of the filled triangulation. Use local coordinates centered on the reading, with $x$ to the right, $y$ down the drawing and $z$ toward the viewer. On $`-1\le y\le1`$ there are four straight strands at $x=-12,-4,4,12$ and $z=0$. The removed tubes have square cross section of radius one in the maximum norm. The two grid steps use $x$ as active coordinate in the prism subdivision.

The rectangular loop is the boundary of $`[-6,6]\times[-2,2]`$ in the $(x,z)$ plane at $y=0$, based at its back midpoint $(0,0,-2)$. It surrounds precisely the two inner tubes. It uses $32$ unit edges before the flag subdivision and $64$ edges afterward. The following replacement keeps the manifold and the based word and gives a simple cycle of **three** edges. The edges in the new abstract simplicial complex may bend under the PL comparison to the old grid.

## Three balls

In the transverse plane take the closed annulus

```math
  A=[-8,8]\times[-4,4]\ \setminus\space
              \mathrm{int}\big([-6,6]\times[-2,2]\big).
```

Take its product $V$ with $[-1,1]$ in $y$. All $160$ unit cubes are in the exterior, disjoint from the filling interface. Cut it on the following three rectangular disks, extending each indicated radial interval across the whole $y$ factor.

| Disk | Transverse interval $(x,z)$ | Interior vertex $(x,y,z)$ |
|---|---|---|
| $`D_0`$ | $(0,[-4,-2])$ | $`p_0=(0,0,-3)`$ |
| $`D_1`$ | $([6,8],0)$ | $`p_1=(7,0,0)`$ |
| $`D_2`$ | $([-8,-6],0)$ | $`p_2=(-7,0,0)`$ |

In cyclic order the sectors $`B_i`$ go from $`D_i`$ to $`D_{i+1}`$, indices modulo three. Start to the right along the back. Each is a PL ball since it is an interval times a polygonal disk. They consist of $40,80,40$ cubes respectively. Two sectors meet in just their common disk. All the pieces and cuts are grid subcomplexes. Each is full after flag subdivision, since a chain of old faces in a subcomplex belongs to its subdivision. The same holds for the closure of the outside of $V$.

For each boundary sphere $`K_i=\partial B_i`$ retain the triangulation and delete the **open star** of $`p_i`$ in $`K_i`$, leaving the closed simplicial disk $`L_i`$ of faces which omit $`p_i`$. Replace $`B_i`$ by

```math
                          B'_i=p_i * L_i .
```

Here the apex is the same vertex as in $`K_i`$. The boundary is $`L_i`$ together with the cone on its boundary, precisely the old sphere $`K_i`$. This is a PL ball and the identity on the boundary extends to a PL homeomorphism of balls by the PL cone extension. The vertex $`p_{i+1}`$ lies in the interior of $`L_i`$. Indeed every triangle of $`K_i`$ containing $`p_i`$ is on $`D_i`$, disjoint from $`D_{i+1}`$. Thus $`p_i p_{i+1}`$ is a new edge whose open part is interior to $`B'_i`$.

There is no duplicate simplex on gluing. Every new simplex of a sector contains its apex, which is absent from the outside of $V$. Along $`D_i`$ the preceding sector has its apex off $`D_i`$. Hence on that disk's vertex set every simplex of the preceding sector lies in the old boundary, and there it lies in $`D_i`$ by fullness. Any simplex common to the two sectors has all its vertices in this disk, since vertex sets can only shrink. This proves that the intersection is exactly the prescribed disk even if the new cone on the other side adds chords among disk vertices. The same argument with the retained outside proves the required intersection there. The three poles never occur together in a simplex. Each new sector meets only two of them. In particular this last operation requires **no further subdivision**.

## The word and the cost

The cycle $`p_0 p_1 p_2 p_0`$ follows the positive boundary direction, going right at the back midpoint. In each ball its new edge is homotopic relative endpoints to the corresponding arc of the rectangle of half-widths $7,3$ at $y=0$. The annulus between that rectangle and the original one identifies the based classes via the radial segment on $`D_0`$. Extend the original approach to $`p_0`$ by this segment. Reverse the cycle to read the inverse. A comparison path through a changed sector may use any edge path there with the same boundary endpoints, by simple connectivity. A simple edge cycle is embedded here because we have an abstract simplicial complex. This argument needs no isotopy of the new edges to straight segments in the old coordinates.

Apply this operation on disjoint copies of $V$. It adds at most a constant to each old star bound. For a direct estimate each new tetrahedron comes from a boundary triangle of a sector. Each such triangle can be charged to a face of a flag tetrahedron in that sector. Thus a safe bound on the entire replacement at one reading is

```math
                   K=4\cdot160\cdot72\cdot24 .
```

This also bounds the contribution to a single vertex star since distinct replacements use disjoint vertex sets. All three new edges are necessary for a simple cycle in an abstract simplicial complex.

## Executable patch and checks

[triangle.py](triangle.py) prints the replacement tetrahedra, the complete attaching surface and the oriented cycle. Each vertex is named by the old simplex defining its flag vertex, with old coordinates in twelfths relative to the reading center. On a face normal to $z$ the $x,y$ grid square has both diagonals and four triangular faces to fan. The other exposed squares have just the square fan. The flags then give six triangles per pre-flag triangle.

[test_triangle.py](test_triangle.py) reconstructs the old boundary independently by canceling faces of the actual prism tetrahedra from [the published mesh code](../dense-loops/mesh.py) at the revision above. It checks all dimensions of the intersections between the new sectors, the unchanged outer faces, absence of a filling triangle, and edge and vertex links of the sectors and of their union. For a vertex link the incident edge links check the surface condition. Connectedness, Euler characteristic and the boundary test then distinguish a sphere or disk.

From the repository root run

```sh
d=programs/geometric-complexity/sprints/marked-covers/runs/marked-covers-dec29/tickets/dense-unique
python3 -B "$d/triangle.py"
python3 -B "$d/test_triangle.py"
```

Use `--emit` on the first command for the literal template. The replay found $6843$ vertices, $13056$ outer triangles, $3632+7072+3616=14320$ tetrahedra and maximum star $7104$ inside this template. These are local counts. The homeomorphism and the based word comparison above are hand arguments.
