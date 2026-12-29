# Separating the two passages through a ball

**Local choice.** In the [controlled drilling](../hyperbolic-loops/framing.md) at `f292bed5d71d7bc09ded8f9fc13ea1a0b175c131`, keep the orientations, spanning tree, successor switches and ports. At each contact outside the tree one can independently prescribe the linking number of two *specified closures* in that ball, from any fixed finite list of integers. In particular the list can be $`\{0,-1\}`$. This preserves hyperbolicity of the exterior, null-homotopy of the knot and all local complexity bounds. With all the numbers zero the downstairs preferred parallel bounds in the exterior of the **whole preimage** on every sheet of every cover of the ambient manifold.

## Where the closures come from

Use the closed oriented triangulated 3-manifold $W$ of the drilling lemma. In the second barycentric subdivision color vertices by the dimension of the corresponding simplex in the first subdivision. Select all edges of colors $01$ and $23$. Each triangle contains one selected edge and each tetrahedron contains two, opposite one another. For a selected edge $e$ take its oriented closed dual disk $`D_e`$. Its triangles are flags of $e$, an incident face and a tetrahedron containing that face.

The disks use each dual edge once in their boundaries. Two distinct selected disks can meet only at tetrahedral centers. In fact a shared flag vertex would have to correspond to a simplex containing both selected edges. At each center take a small convex zero-handle $U$ in the tetrahedron. For each of the two disks the flags there cut out a cone on a simple arc in $`\partial U`$, joining its incoming and outgoing ports through the direction towards the barycenter of its selected edge. The two arcs are disjoint. Call them **seams** $`c_1,c_2`$, oriented from incoming to outgoing. Delete the open balls from the disks. The trimmed disks are disjoint embedded disks with the seams in their boundaries.

The connected contact multigraph $H$ has vertices the disks and edges the balls. Adjacent dual vertices lie on the boundary of the same disk, proving connectivity from the dual graph. Choose a spanning tree $R$. Interchange outgoing successors at the tree balls. Processing a forest gives one directed circuit per component, since each new tree edge joins two different components and merges their circuits. Thus the final tour is a single circuit.

Insert the true lover's tangle in each ball with its two strings $`s_1,s_2`$ oriented by the tour, labeled by incoming port. Connect the ports outside by the original truncated dual edges. At a tree ball the cycle

```math
s_1+s_2-c_1-c_2
```

is one oriented polygonal circle. At each other ball it consists of two disjoint oriented circles $`K_a=s_a-c_a`$ for $a=1,2$. Define

```math
\ell_U=\mathrm{lk}(K_1,K_2)
```

in an oriented standard 3-sphere containing a copy of the oriented ball. One may push the seams slightly outwards to close the strings. The seam pair is fixed by the dual disks and is part of the specification.

## A change by one that keeps the Myers proof

Start with a fixed orientation-preserving identification for each of the finitely many local patterns. Even permutations suffice to realize all three endpoint pairings. At a non-tree ball take a disk on its boundary containing both incoming ports and neither outgoing port. The two strings are vertical near the ports in a thin inward collar of this disk. Give those two strands one signed **full** twist.

More explicitly, move the two points in the disk by a full turn as one travels from the inner to the outer end of the collar. Extend the motion to an isotopy of the disk fixed on its rim, starting at the identity and ending at the identity near the two ports with a twist in a surrounding annulus. This is the usual two-point pure braid. For a PL model rotate a small inner polygon by successive short steps inside a concentric outer polygon with fixed rim, triangulating the intervening annulus. Each short motion extends over a triangulated product strip by moving the top vertices and fixing the bottom. Sufficiently small steps keep all simplices positive. The intermediate polygon positions can be rational, with a return to the exact initial position. Compose the successive disk motions and extend by the identity over the rest of the ball.

This changes the identification of the tangle ball. It fixes the ports and leaves the seams used for closure **outside** the motion of the strings. Carrying the seams along by the boundary homeomorphism would compute a different operation. In a small braid cylinder one crossing change turns the full twist into two cancelling crossings. That crossing is between distinct components of the specified closure, so the signed change in linking is one in absolute value. The two twist directions give opposite changes. This argument is independent of the rest of the diagram. Compute the initial integer by the signed mixed crossings of a regular projection divided by two, then apply the required number and sign of full twists. Ordering the ports and choosing all charts by simplex labels makes the rule deterministic.

By [Myers, *Simple knots in compact, orientable 3-manifolds*](https://doi.org/10.1090/S0002-9947-1982-0664030-0), Lemma 5.1 and the proof of Theorem 6.1, pp. 85 and 87, one identifies each zero-handle with a copy of the tangle ball, matching the four ends to the one-handle cores and obtaining one simple closed curve. These conditions persist. The tangle space with its punctured sphere is homeomorphic as a pair to the original one. The complementary handle piece stays fixed. The gluing argument there uses Proposition 4.1, Lemma 5.3 and Lemma 3.3 with these pair properties. It imposes no pointwise boundary marking on the identification. Hence the same simplicity and hyperbolization argument through Corollary 6.3 works. The oriented knot $J$ still contracts. Rel endpoints, every string is homotopic in its ball to the routed path through the center. Equivalently the tree joins the original disks by bands into the [singular disk](../hyperbolic-loops/verification.md), with the local path replacements attached along its boundary.

There are only finitely many initial diagrams, seam pairs and desired integers. All twists, tubes and polygonal models therefore have uniformly bounded local cost. No correction touches the primal graph. The construction uses no cover as input.

## An abstract surface with controlled lifts

In a tree ball span its one circle by a connected oriented Seifert surface. In a non-tree ball span the two circles **separately** by such surfaces $`F_1,F_2`$. Each surface can meet the sphere just in its own seams. Use coordinates in a large box, taking the disjoint seams of that circle to straight segments on the top face with disjoint horizontal ranges. This amounts to straightening disjoint arcs on a sphere and extending the sphere homeomorphism over the ball. Arrange short vertical segments of string at their ends. Project onto a vertical plane, generically below this top strip. In the oriented smoothing construction the top segments lie on exposed arcs of outermost circles. The Seifert disks for those circles can be at the common depth of the top segments, the nested disks at distinct depths, and the bands below the strip. In detail, give the top segments common depth in the initial straightening, take the smoothing disks at levels ordered by nesting depth, and attach bands on the free side of their boundaries in small crossing neighborhoods. The lower sides and bottom of the box can be taken far out, using a half-space chart with a boundary point at infinity. This gives the required surface meeting the top exactly along the seams.

Surfaces for different circles may intersect one another. Put each transverse to the other string. Its signed intersection number with that string is $`\ell_U`$, since the other closing arc misses it and linking is symmetric.

Glue the local surfaces to the trimmed disks along the matching seams, which have opposite boundary orientations on the two pieces. Use the abstract gluing, keeping distinct preimages wherever pieces happen to intersect in $W$. The incidence graph of the pieces is $R$ subdivided at its edges, with two separate leaves added per non-tree ball. It is a tree. The result is a connected oriented surface mapped to $W$ with boundary $J$ exactly once. Denote the map by $`\Sigma`$. Every piece has trivial image on fundamental groups, as it is a disk or maps into a ball. Successive gluings along intervals and van Kampen give

```math
\Sigma_*\pi_1(\mathrm{domain}(\Sigma))=1\quad\text{in }\pi_1 W.
```

In particular the **map** lifts with any choice of initial sheet. Intersections in the image of separate pieces need not lift to intersections in a chosen lift. This distinction will determine the matrix.

## Zero linking gives preferred bounding surfaces upstairs

If $`\ell_U=0`$, tube $`F_1`$ off the second string. Along that string choose two consecutive intersection points of opposite signs. Remove small open disks there and connect the new boundary circles by a thin tube parallel to the intervening subarc. The signs give an orientable extension. The open subarc misses $`F_1`$, and the tube can avoid $`s_1`$ and the seams. Repeat until no points remain, using thinner tubes if necessary. Do the same for $`F_2`$ independently. Mutual surface intersections are allowed throughout. All this takes place in fixed ball templates and leaves the incidence tree unchanged.

Now the interior misses $J$ and there is an embedded boundary collar. Indeed the trimmed disks were disjoint, each local surface is embedded near its own boundary, and the other surface in its ball misses this boundary. Round the seam corners. Cutting off a sufficiently thin open tube of $J$ gives a surface map to the exterior $X$ bounding a degree-one parallel. The parallel has zero class in $`H_1(X;\mathbb Z)`$, so it is the preferred longitude $`\lambda`$. Uniqueness follows from the positive meridian having infinite order by intersection with the spanning surface. Shrinking or expanding the chosen tube identifies the same slope.

The cut surface still has trivial fundamental group image **in** $W$. Lift it to any cover of $W$. Its interior misses all lifted knots, and its boundary is one lift of the downstairs $`\lambda`$. The peripheral torus has trivial image on fundamental groups in $W$ because $J$ contracts, so each lifted torus maps with degree one. Every lift of the preferred slope thus vanishes integrally in the common exterior upstairs. This uses no claim about the fundamental group of a neighborhood of the image of $`\Sigma`$.
