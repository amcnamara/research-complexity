# An explicit bounded-degree solid torus for a variable slope

Write $`T_w`$ for the torus of a cyclic $w$ by $4$ square grid, with every diagonal of slope $-1$ in unit cell coordinates. The periods, in order, are the provisional longitude $`\lambda_0`$ and meridian $`\mu`$ of an exterior. Write $`T_w^+`$ for the opposite diagonals. The width $w$ is at least four. The size of a vertex star will mean the number of incident tetrahedra.

**Attachment lemma.** Given $`m\ge4`$ and integers $q,k$, a triangulated solid torus with outer surface $`T_m`$ can be attached with meridian and parallel columns

```math
A(q,k)=
\begin{pmatrix} q & 1 \\ 1-qk & -k \end{pmatrix}
```

in that order. It costs at most $`64m+192(|q|+|k|)`$ tetrahedra before any common final subdivision, with a universal vertex star bound. Its only interface with the exterior is the specified grid. An ordinary simplicial complex can always be obtained with one common face-poset subdivision. The construction is deterministic and polynomial in $`m+|q|+|k|`$.

Thus a large product $qk$ is a coefficient in a composite marking. No stage has to print $`|qk|`$ parallel arcs.

## 1. Reduce the width with distinct levels

Order the levels **from exterior to core**. At width $`w\gt4`$ let $`w'=\max(4,\lfloor w/2\rfloor)`$. Group the columns into $w'$ consecutive nonempty runs of lengths $`r\le3`$. Take the lengths as equal as possible, with the larger first. The grouping is consistent in every row. Place the new columns at the old run boundaries in a **fresh** torus. The collar is a product and carries the two period classes unchanged. One can use the old horizontal positions on its top, then reparameterize the top circle monotonically, linearly on each run, with the seam fixed. This sends unit cells of the abstract new grid affinely to the corresponding stretched cells.

Use one three-dimensional rectangular block for each run and each row. Its bottom has $r$ squares, its top has one, all with the chosen negative diagonals. The two vertical faces at the run endpoints are squares with consistently chosen diagonals. The two other vertical faces have $r$ edges on the bottom and one on top. Fan each of these from its top left vertex, using the increasing longitudinal coordinate to agree on shared faces. This gives $r+1$ triangles on each, with no degenerate triangles along the bottom. Cone the entire triangulated boundary **of each block** to a private interior vertex. The cost per block is

```math
2r+2+4+2(r+1)=4r+8\le20.
```

The cost per level is $16w+32w'$. For widths $`m=w_0,\ldots,w_s=4`$ we have $`\sum_{i=1}^s w_i\le m`$. Indeed for every step other than the last, $`w_i\le w_{i-1}-w_i`$, and the final four are at most $`w_{s-1}`$. The empty sum when $m=4$ is harmless. Thus the total is at most

```math
16m+48\sum_{i=1}^s w_i-64\le64m-64.
```

The decrease in mesh size spends a geometric sum. No surviving column vertex persists through all the levels.

## 2. A fixed block realizes either elementary shear

Write all marking matrices **from inner to outer coordinates**, acting on columns. At width four both periods have equal mesh size. Set

```math
U=\begin{pmatrix}1&1\\0&1\end{pmatrix},\qquad
L=\begin{pmatrix}1&0\\1&1\end{pmatrix}.
```

Both act simplicially from $`T_4`$ to $`T_4^+`$. The three undirected edge directions of $`T_4`$ are represented by $`e_1,e_2,e_2-e_1`$. Their images under $U$ are $`e_1,e_1+e_2,e_2`$ and under $L$ are $`e_1+e_2,e_2,-e_1`$. These maps carry each lifted triangle to one half of a unit square on the other diagonal. They descend invertibly modulo four.

Take the straight product of the $4$ by $4$ grid with an interval. Use negative diagonals on the outer surface and positive ones on the inner surface. Triangulate the vertical squares consistently. Cone each cube boundary to its own center, at cost $`16\cdot12=192`$ tetrahedra. Its outer marking by $`T_4`$ is identity. Mark its inner surface by $`T_4`$ using the chosen shear. Thus traveling outwards through the product induces that shear on period classes. Exchanging the marked ends implements the inverse. Either way both abstract interfaces are $`T_4`$ and all gluing between marked ends is simplicial.

Stack such cylinders with fresh vertex sets at successive levels. The two end markings do all the work. Do not overlay a long power of a shear on the initial boundary. This also implements any supplied word of length $h$ in the two generators and their inverses at cost $192h$.

## 3. Close the core and check the signs

Take a square disk times a four-edge circle. Use one cube per circle edge. Triangulate the two disk faces with a fixed diagonal and the lateral faces with negative diagonals in boundary-of-disk and circle coordinates. Cone each cube boundary as before, using $48$ tetrahedra. The side is $`T_4`$ in the meridian and parallel order. Use the swap $P$ of these coordinates in identifying it to the innermost interface. This preserves the negative diagonals and reverses surface orientation. Orient the cap with disk first and circle second, and use the oriented exterior basis $`(\lambda_0,\mu)`$.

From the outside inward, first reduce the width, then put the blocks for $`L^{-k}`$, then those for $`U^q`$, then the core with its swap. Reading the marking in the reverse direction gives

```math
L^{-k} U^q P
=\begin{pmatrix}1&0\\-k&1\end{pmatrix}
 \begin{pmatrix}1&q\\0&1\end{pmatrix}
 \begin{pmatrix}0&1\\1&0\end{pmatrix}
=A(q,k),\qquad \det A(q,k)=-1.
```

In the application the provisional parallel has class $`[\lambda_0]=k[\mu]`$ in the exterior. The preferred parallel is $`\lambda=\lambda_0-k\mu`$. Consequently the meridian goes to $`\mu+q\lambda`$ and the other column to $`\lambda`$. The distance of the attaching slope from $`\mu`$ is $`|q|`$ and the integral relation it imposes is exactly $`[\mu]=0`$. Reversing the order of the two powers generally changes that relation. The extra $48$ tetrahedra fit in the slack of the bound in Section 1.

## 4. Incidence and literal output

At a grid vertex there are at most four incident blocks on each side of its level. On the fine side of a width change the vertex could lie strictly inside the subdivided edge of a run, which only decreases this number. The two adjacent core cubes at a vertex of the core boundary obey the same bound. No interface map merges vertices on one surface. Every noncentral vertex belongs to at most two consecutive levels of blocks, hence to at most $`8\cdot20=160`$ tetrahedra. Each block center belongs to at most twenty. This count is for the solid torus, with the outer surface still free. Attaching adds the exterior incidences there.

The faces match exactly, and each tetrahedron has embedded closure. In particular no block goes around a whole period. The resulting regular gluing of tetrahedra and their faces can be made simplicial by one face-poset subdivision after attachment. This multiplies tetrahedron counts by at most 24, subdivides an old edge into two, and keeps stars bounded. A vertex at the barycenter of a face belongs to subdivisions of tetrahedra through that face, bounded by the star of any one of its original vertices. These factors apply once, independently of the number of layers.

Only cyclic column numbers, row numbers, level labels, fixed face patterns and permutations modulo four are needed. There is no requirement to realize all levels in one Euclidean coordinate chart. The index lists use $`O(H\log(2H))`$ bits for $`H=m+|q|+|k|`$. If physical horizontal coordinates are wanted, a run endpoint is always inherited from an original column. In particular the construction need not compute a cumulative common refinement of all surfaces.
