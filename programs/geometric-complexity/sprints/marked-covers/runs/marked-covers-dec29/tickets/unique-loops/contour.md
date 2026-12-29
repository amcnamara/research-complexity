# One generating triple along a tree contour

Fix $D,L$. Take a simple graph $G$ on $`n\ge 1`$ specified vertices of a simple connected host $H$ on $s$ vertices of maximum degree at most $D$. Require $G$ to be a subgraph. Supply a spanning tree $T$ of $H$ and an order of its other edges $`e_i`$, each with a path $`P_i`$ joining its ends in at most $L$ steps using only the tree and earlier edges. Erase returns if given walks.

**Claim for the source.** There is a single integral homology sphere with one connected five-sheeted cover class over the base for each **Claim for the source.** There is a single integral homology sphere with one connected five-sheeted cover class over the base for each a\in\{0,1\}^{V(G)}`$, including zero, and no others. It has disjoint embedded loops for the vertices and edges of $G$. For $d(g)=(5-\mathrm{tr}(g))/4$ with trace counting fixed sheets, the readings on that class are

```math
          d_v=a_v,\qquad d_{vw}=a_v\oplus a_w.
```

The proof below gives a relabeling-equivariant identification on **all** based $`S_5`$ actions with [single-fibers](../single-fibers/construction.md) restricted to the requested marks. It uses a different knot diagram. The size proof and passage to a hyperbolic output are separate. Throughout, the references to `single-fibers`, `dense-loops` and `local-loops` are at `87cdf97ffa221975a47c2365dc4e59f8e198ebf2`.

## The surface of the drawing

Root and order $T$, for instance by vertex indices. Take an oriented disk for each vertex and join the disks by untwisted rectangular bands on disjoint attachment arcs following the tree in these orders. The surface $`F_0`$ is a disk by leaf attachment. Its boundary runs twice along each band, once on each side. At a vertex it uses a free arc between each pair of successive attachments, including one arc at a leaf. For $s=1$ use the whole boundary as a single arc. Choose one such corner for each marked vertex by first visit in a rooted tour.

Attach a product collar to the whole boundary, giving a larger disk $F$. In the collar take coordinates $x$ across it from inside to outside and $y$ along it, periodic in $y$. Draw as on a page with $x$ to the right, $y$ down and $z$ towards the reader, using the clockwise tour. Use $`B_* = F\times[-8,8]`$ as the drawing ball. The front face $`F\times\{8\}`$ is free of the knot. This is a disk even though the collar itself is an annulus. In particular ordinary planar Wirtinger rules apply in a **single** front frame. The planar model is for topology only. The metric of a planar embedding of this thickened tree plays no role in the mesh.

Draw three lanes winding once along the collar in increasing $y$, joined across the seam in their same positions. Install one window in the chosen corner of each marked vertex. Install one seed just before the start of the tour at the root. There is room for both a window and the seed in the same corner, with the seam between the seed and the first window. All activity is as follows.

1. Through labels at the seam are $(M,X,Y)$ in order. At a vertex add an adjacent fourth down lane with initial label $`z_v`$ and a fifth up lane. Cap four to five locally at both ends of the window. Leave a reading interval on the straight strands below the top cap. On lanes two through four below this interval print, in travel order,

```math
                    R_3^{-4}R_2^6R_3^5R_2^{-6}.
```

2. Lane one stays straight there. The fifth lane also stays straight between its caps and has no crossings. There is no shuffle to the next window. Only lanes one through three run between windows, with no crossings on the intervening pieces.
3. On those three lanes the seed is $`(R_1R_2)^5`$. The positive generator passes the right strand over the left. All crossing strands point down in these local coordinates.

The permutation of the window braid swaps positions three and four. The third physical path runs to output four, continues through the return to input four and exits at output three. The result on the through paths is the identity permutation, with no internal circle. The seed sends each of the three inputs to the next cyclic position. Hence this is one knot $K$. Turns along the contour introduce no crossings, including on the long closure back to the root. The diagram has $21n+10$ crossings and writhe $n+10$.

## Filling and the external routes

Use the simply connected piece $W$ of [the routing construction, §§1 and 4](../local-loops/routing.md). Here is the input needed from it. Take a punctured three-sphere at each host vertex, one spherical hole per incidence, joined by spherical cylinders for edges. Reserve a closed thin ball along $T$, with one ball per vertex and a disk tube per tree edge. Keep two distinct arcs through the direct cylinder for each edge of $G$, from distinct ports of the tree ball at one vertex to distinct ports at the other. Use a separate surgery circle for every $`e_iP_i^{-1}`$. The passages are disjoint and all surgery tubes avoid the tree ball and routing arcs.

The complement of the surgery tubes still has the original graph group. Indeed, descending in $i$, the middle sphere for $`e_i`$ punctured by the tubes kills the meridian at its unique passage of circle $i$ once the later meridians are trivial. The routing arcs have not been removed. Restoring the tubes thus induces an isomorphism. Filling instead along any parallels imposes the graph relations $`e_i=P_i`$. After contracting $T$ these kill the group in ascending order. Deleting the interior of the tree ball leaves the simply connected $W$ by van Kampen. Its boundary consists of punctured spheres at vertices joined along annuli at tree edges.

Glue in the **whole** ball $`B_*`$ by an orientation reversing boundary identification. Divide its collar among the corners and band sides of $`F_0`$. The portions over a vertex disk and over a band are balls, meeting along end disks extended through the collar. Thus the boundary has exactly the indicated pattern. Match the ports to the designated points in front at each vertex. Boundary circles can be matched first and finitely many distinct interior points moved as prescribed by a PL map on a punctured sphere. This gluing can be made before deleting a neighborhood of $K$, which is entirely interior to $`B_*`$. By van Kampen on the sphere, inclusion from the drawing ball with knot tube removed induces the same group with peripheral data as if an empty ball had been attached. In particular there is no graph group generator or choice of a relative representation at any vertex.

Fill the knot along $`\mu+15\lambda`$, with $`\mu`$ the positive meridian at lane one and $`\lambda`$ the preferred longitude. The exterior has first homology generated by $`\mu`$, with $`\lambda`$ null homologous. The slope kills this group. The closed oriented result is an integral homology sphere by duality.

## Exhausting the actions

Use travel order of factors and rightmost-first composition of permutations. Every $`S_5`$ action factors through $`A_5`$ by the sign character. If $`\mu`$ maps to the identity the whole action is trivial by normal generation. For order three or five the commuting longitude lies in a cyclic centralizer of that order in $`A_5`$, so the slope would force $`\mu=1`$ in the image. All remaining meridians are double transpositions.

For these labels $R$ acts by $`(u,v)\mapsto(v,v^{-1}uv)`$. A physical underpass appends the over-label raised to the crossing sign to the uncorrected multiplier. A path with multiplier $p$ changes its label $u$ to $`p^{-1}up`$. At a window the unbroken up lane forces output four to equal input four. Indeed positive geometric meridians of down and up lanes in the same transverse plane are inverse at each cap. The two caps and the up lane give identity transport on the continuation of the oriented arc.

Apply the [three-lane return lemma](../single-fibers/block.md) to lanes two through four. For every incoming pair $(X,Y)$ there is the closing choice $`z_v=Y`$. Exactly when $XY$ has order five there is a second choice $Z$, the unique other double transposition commuting with $Y$ whose product with $X$ has order five. Every closing choice restores $(X,Y)$ in position and contributes multipliers $1,Y$ on the two physical paths **including the continuation**. Consequently the same $M,X,Y$ occur at every window, in the same front coordinates. The constraints on these three labels are just seed closure and the filling. No choice is made on passing a branch of the tree.

Let $B$ be the raw seed multiplier from the start on $M$ to arrival on $Y$, and $C$ the rest of the raw seed traversal. The seed reaches $X$ before $Y$. Thus $MB=BY$ and $BC$ commutes with $M$. On the full knot all extra factors occur during the one passage on lane three. The preferred longitude has value

```math
       B Y^n C M^{-(10+n)}
        = M^n B C M^{-(10+n)}
        = B C M^{-10}.
```

In particular the possible long return makes no change to the preferred seed test. Using just the raw value would change that test for odd $n$.

By [the seed calculation](../single-fibers/construction.md#the-seed-and-the-connected-classes), closed triples of double transpositions are constant or form one free $`S_5`$ orbit of size $120$ represented by

```math
      M=(12)(34),\qquad X=(13)(25),\qquad Y=(12)(45).
```

The constant case has longitude one and fails the slope. The other triples generate $`A_5`$, satisfy $o(XY)=5$ and have longitude $M$, so all pass. At the representative $Z=(15)(24)$ and $`h=ZY^{-1}=(14)(25)`$. Fixing a seed therefore gives exactly one labeling per vector, choosing $Y$ at zero and $Z$ at one. Every other arc label is forced by Wirtinger propagation. Simultaneous relabeling acts freely transitively on the $120$ choices of seed for a fixed vector, and preserves each test $`z_v=Y`$. This proves the count over the base. The zero vector retains the generating seed. Even on the longer contour no nonconstant intransitive action survives.

On labeled actions the dictionary to `single-fibers` is to list the seam triple and the $`z_v`$ in **vertex index** order, irrespective of visit order. Use this as the top down tuple there, writing $M$ in its first position. Include the all-identity tuple in both directions. The closing and filling tests just proved are exactly theirs. Neither an isotopy of the two knots nor a homeomorphism of the filled manifolds is required.

## Common frames at the short marks

Use front approaches to positive geometric meridians $`m_v`$ of the fourth lane and $`r_v`$ of the third in a straight reading interval of window $v$. They evaluate to $`z_v`$ and $Y$. Use separate heights for every requested reading. For a singleton take a local loop for $`m_v r_v^{-1}`$. For $`v\lt w`$ use a front-to-front arc reading $`m_v`$ at $v$, one direct arc of $W$ to $w$, a front-to-front arc reading $`m_w^{-1}`$ there and the other direct arc back.

To compare them, replace each route in $W$ by a path in the front disk with the same endpoints. Such paths lie on the gluing sphere and the replacement is a homotopy relative endpoints by simple connectivity of $W$. This is a calculation in the manifold, where other marks are allowed during homotopy. Connect endpoints through one common point of the front disk. The auxiliary paths cancel in pairs and the front slab is simply connected. Thus in this one basing the products evaluate simultaneously to

```math
    z_vY^{-1}=h^{a_v},\qquad z_v z_w^{-1}=h^{a_v-a_w}.
```

Relabeling conjugates the whole list together. The identity moves no sheets and $h$ moves four, giving the claimed readings. The paths used for the calculation are absent from the printed loops. In particular the frequent occurrence of $Y$ charges one local meridian per vertex, with no common segment of any two marks.
