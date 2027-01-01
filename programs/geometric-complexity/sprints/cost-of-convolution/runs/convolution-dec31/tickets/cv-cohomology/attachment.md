# A degree test for the full boundary maps

[The earlier comparison](maps.md) used an extra interval to erase the attachment of the exterior nerves to the full inside nerve. Here is a sharp one-row result and a restricted price on the original lifts. The argument also identifies a related map made out of labeled intersections which survives this change.

## Which map is measured?

Keep the same bounded real presentation $`U(A)=R=C+Q`$, $`W(B)=Q`$, with $b$ and $a$ inequalities respectively, free equations, all signed prices and all ties. Let $`d=\dim B`$, $`q=\dim Q`$ and $`T=C+Q-Q`$. Use $`q\gt0`$ unless specified. For any **finite** poset of compact convex polyhedral windows $`P\subseteq\mathbb R^D`$ ordered by inclusion, call a window exterior if it meets $T$ and misses $C$. For the exterior windows there are compatible maps

```math
 |N_P|\longrightarrow |N_B|\simeq S^{d-1}.
```

These are the inclusions of the full labeled nerves from [the trichotomy](maps.md#full-boundary-over-crossing-windows). Every exterior source is contractible. The **attachment** means the single induced map from their homotopy colimit to the displayed target. One may use the bar construction, gluing a prism $`|N_{P_0}|\times\Delta^j`$ for each chain $`P_0\subsetneq\cdots\subsetneq P_j`$, with the given inclusions on the initial face. We test null-homotopy, including constancy up to homotopy for a zero-sphere. This is an invariant of the simultaneous maps, beyond the induced linear maps on individual cohomology groups. Via the natural blowup comparison it measures the same gluing of the **removed parts upstairs** mapping by the second coordinate to $`\partial B`$. It makes no assertion of new classes in the normalized output sheaf.

**Claim.** The following statements hold.

* If $`d\gt q`$, the attachment is null for every family. This holds also when $`d=q`$ and all exterior windows lie in a common affine flat of dimension $`r\lt q`$.
* If $`d=q`$, a finite family in a $q$-flat has attachment of absolute degree one, using reduced degree-zero homology when $`q=1`$. Consequently the smallest dimension of an affine flat witnessing a non-null attachment is exactly $q$ in this case.
* A non-null attachment in a plane forces $`ab\ge (3/2)^n`$ for $`C=C_n`$. Yet one additional negative inequality always suffices to make **all** full-boundary attachments null while keeping both visible polytopes. That extra row can be necessary at fixed visible pair. The implication is restricted to representatives exhibiting the map.

For $`q=0`$, $`T=C`$ and there are no exterior windows. A point lift then has empty boundary. A hidden lift over the point may have a boundary, with no exterior source.

## A common representative of all arrows

Let $E$ be the Euclidean direction space of $B$, $w$ the linear part of $W$, and $`L=w(E)`$. Use $`V_P=(B-B)\cap w^{-1}(C-P)`$ and $`Z_P=\{(v,u): v\in V_P,\ u\in\partial B,\ u-v\in B\}`$ as in [the proof of contractibility](maps.md#full-boundary-over-crossing-windows). For each exterior window these are nonempty contractible spaces and $`0\notin V_P`$.

Take the closed-cover blowup of $`Z_P`$. A point has coordinates $`(v,u,\lambda)`$, where $`\lambda`$ is a probability vector supported on row labels tight at $u$. The projections to $`|N_P|`$ and $`Z_P`$ are natural homotopy equivalences by [Bauer et al., Theorem 3.9](https://arxiv.org/pdf/2203.03571v6#page=23). Projection further to $`V_P`$ is an equivalence since both spaces are contractible. Such natural comparisons remain equivalences on the bar constructions by [their Proposition 2.6](https://arxiv.org/pdf/2203.03571v6#page=16).

In coordinates on the affine hull let $`n_i`$ be the outward normals of the marked rows, identified with vectors. On $`|N_B|`$ the map

```math
 \lambda\longmapsto \frac{n(\lambda)}{\|n(\lambda)\|},
 \qquad n(\lambda)=\sum_i\lambda_i n_i
```

is a homotopy equivalence to the unit sphere of $E$. Indeed on the blowup of the boundary, choose $`u_0\in\mathrm{relint}(B)`$. The dot product of $`n(\lambda)`$ with $`u-u_0`$ is strictly positive by strict slack on every selected row. Normalized straight interpolation compares this map to radial projection of the boundary, a homeomorphism. Empty labels play no role.

On the exterior blowups we have $`n(\lambda)\cdot v\ge0`$ because $`u-v\in B`$. Hence the normalized interpolation from $`n(\lambda)`$ to $v$ never hits zero. It commutes with all exterior inclusions. The attachment is therefore represented by $`v\mapsto v/\|v\|`$ on the diagram $`V_P`$. When $`d\gt q`$, choose a unit $`e\in\ker w`$. No such $v$ is parallel to $e$, since $`wv\ne0`$ by $`C\cap P=\varnothing`$. Normalized interpolation to $e$ contracts the whole attachment at once.

This comparison also works as a zigzag of diagrams including windows meeting $C$. On those windows the target is always the full nerve, with identity arrows. On exterior windows use the blowups and the successive projections above. For each homotopy of the attaching maps use the sphere's path space as intermediate inside object, sending each exterior point to its displayed path. Both endpoint evaluations are homotopy equivalences. Empty windows give initial empty spaces. This argument treats simultaneous compatibility and does not choose unrelated null-homotopies.

## Geometry of a witnessing flat

There is a second useful representative. Over $`x\in T`$ choose a continuous PL function $`v(x)\in B-B`$ with $`x+w v(x)\in C`$. Such a function exists by lifting the vertices of one triangulation of $T$ and extending affinely on its simplices, using convexity of the relation. This is only a topological argument, with no bound on the triangulation and no charged description or computation assumed. On exterior windows the maps $`P\cap T\to V_P`$ given by this function are natural homotopy equivalences because both spaces are nonempty convex. Thus the attachment on the bar construction is induced by the single map $`x\mapsto v(x)/\|v(x)\|`$ on $`T\setminus C`$.

Suppose the exterior windows lie in a common affine $r$-flat $H$, $`r\lt q`$. Put $`K=T\cap H`$. If $`K\cap C`$ is empty, the map factors through a convex set and is null. Otherwise pick $`z_0\in K\cap C`$. Move each point of $`K\setminus C`$ along its ray from $`z_0`$ to the last point of $K$. The entire path misses $C$ by convexity. The exit is continuous even for $`z_0`$ on the boundary. In coordinates centered there, for a presentation $`\ell_i(y)\le h_i`$ in the affine hull of $K$, the exit multiplier is

```math
 \left(\max_{i:h_i\gt0}\ell_i(y)/h_i\right)^{-1}.
```

Rows with zero slack at the center cannot bound a feasible ray. Boundedness makes the maximum positive for a nonzero feasible $y$. If $K$ is a point in $C$, there is no exterior term.

The image now uses only the relative boundary of $K$, of dimension at most $`r-1`$. Its PL image under $v$ lies in a finite union of linear subspaces of dimension at most $r$ (take the linear span of each affine piece). These are proper since $`r\lt q\le d`$. Choose a unit vector outside their union. Normalized straight motion from the image to that vector gives a null-homotopy, common to all the exterior windows.

Conversely, let $`d=q`$, so $`w\colon E\to L`$ is invertible. Choose $`c_0\in C`$ and set

```math
 K_0=(C-c_0)\cap L,\qquad H_0=K_0+(Q-Q)=(T-c_0)\cap L.
```

The second equality holds since $`Q-Q\subset L`$. Every point of $`K_0`$ is interior to $`H_0`$ relative to $L$, since $`Q-Q`$ contains a neighborhood of zero there. Use the translates by $`c_0`$ of all nonempty proper faces of $`H_0`$ as exterior windows and use $`c_0+H_0`$ as upper window. Their bar construction on the spaces $`P\cap T=P`$ maps by evaluation to $`c_0+\partial H_0`$ by a homotopy equivalence. Indeed, projecting the same bar construction to the order complex of the faces is an equivalence by Proposition 2.6. Realize this order complex by barycentric subdivision. On a chain the evaluation point and its barycentric counterpart lie in the same largest face, giving a straight homotopy.

For $`z\in\partial H_0`$ write $`u=w v(c_0+z)`$. We have $`z+u\in K_0`$. The straight homotopy from $u$ to $`-z`$ avoids zero, since a zero would put $`z=(1-t)(z+u)\in K_0`$ for $`0\le t\le1`$. After the sphere identification by $w$, this yields inward radial projection on the shell, a homeomorphism. The absolute degree is one, as claimed.

## Row price and loss under redesign

A non-null attachment on a plane requires $`d=q\le2`$. Then $B$ and $Q$ are affinely isomorphic. A segment has two vertices and a polygon has as many vertices as sides, so $`|\mathrm{vert}(Q)|\le a`$ even with redundant rows. For any $Q$ the ordinary inequality cost obeys

```math
 C=\bigcap_{u\in\mathrm{vert}(Q)}(R-u),
 \qquad
 \mathrm{xc}(C)\le b\,|\mathrm{vert}(Q)|.
```

Indeed membership on the right gives $`x+Q\subseteq C+Q`$ by convexity. For $`x\notin C`$, any strictly separating functional on $x$ versus $C$ contradicts this containment by additivity of support functions. The bound counts one copy of the positive constraints per translate with shared visible equations. Compare the published [domain argument](../cv-translate/exits.md) at `b5b9eec901d85ad6358da2abfbeed18bc040625e`. For correlation, [Kaibel and Weltge, Theorem 1, v6](https://arxiv.org/pdf/1307.3543v6#page=3) gives $`\mathrm{xc}(C_n)\ge(3/2)^n`$. Their symmetric matrix form is affinely isomorphic to the singles and distinct pairs here. Their Lemma 2 uses an affine image of a polyhedron, so the lower bound permits free equations and arbitrary real extensions. This proves the stated product price, and hence $`a+b\ge2(3/2)^{n/2}`$, under the non-null plane hypothesis.

For an arbitrary real virtual pair, one may take bounded representatives at the same inequality cost by [Fiorini, Kaibel, Pashkovich and Theis, v2, p. 2](https://arxiv.org/pdf/1111.0444v2#page=2), as noted in [the translation audit](../cv-translate/audit.md) at `4dd403302f8de2c477041afc66c81c9da0f58ea7`. Briefly, remove lineality by a complementary slice. The projection kills the recession cone by boundedness of the image. If a pointed unbounded part remains, a functional positive on all nonzero recession directions has a bounded equality slice sufficiently far out meeting a ray from each vertex. Their images suffice since the recession cone projects to zero. Thus no extra inequality is needed. We only apply the topology to bounded representatives and make no claim that this change preserves an old diagram.

Now for $`q\gt0`$ choose one facet inequality $`\ell(u)\le h`$ of the bounded negative lift. Replace this row by $`0\le s\le h-\ell(u)`$ and forget $s$ in the projection. This is the standard wedge over a facet, see [Kim and Santos, Lemma 3.1](https://escholarship.org/content/qt813651vn/qt813651vn.pdf#page=17). The section $`s=0`$ retains every old point, the fibers are bounded, and strict slack somewhere increases the dimension by one. The two visible bodies and every support equality stay fixed. The new row $`s\ge0`$ supplies a common nerve vertex. Thus the full attachment can be erased with $`a+b+1`$ rows. At fixed visible $Q$ a simplex of positive dimension $q$ shows sharpness. With $`q+1`$ rows a bounded lift must have dimension exactly $q$, since any positive-dimensional bounded $d$-polytope needs $`d+1`$ rows (the facet normals positively span). The degree then survives. The wedge uses $`q+2`$ rows. This sharpness concerns fixed $Q$ and permits changing the whole lift. Changing $Q$ too can remove the need for the extra row.

## A labeled map which survives the wedge

There is an important qualification. Allow unions of common faces, including intersections of several labels. Each relative facet $G$ of $Q$ has a full inverse face $`B\cap W^{-1}(G)`$ cut out by a sublist of the old rows. It is exposed by pullback. At a relative interior point of this face the tight proper rows recover exactly the face, since any point satisfying all these equalities could otherwise be continued a little through the relative interior point to improve the exposing functional. This uses a representation of the face by the original constraints and adds no new inequalities.

Select the union of all these inverse faces. It is $`B\cap W^{-1}(\partial Q)`$. In the product over every window the cover indexed by $G$ has exactly the nerve obtained with the identity negative lift of $Q$ and its facets. Indeed availability on every intersection is tested by the same condition $`x+u\in R`$ with $`u\in Q`$ on the specified facets. All covering intersections upstairs are compact convex when nonempty. Naturality of the two blowup projections compares these whole diagrams, including the map into $`\partial Q`$. Therefore a degree-one map on the $q$-dimensional shell survives **every** change of lift of the same $Q$. Here and below degree one means absolute degree one. This union can use many row intersections. A list of single marked rows need not define it.

There is a price for seeing this class with short sublists. Choose any union $U_0$ of common negative faces, each cut out by at most $h$ marked rows, with $`W(U_0)\subseteq\partial Q`$. Take the map from the glued exterior pieces with negative coordinate in $`U_0`$ to $`\partial Q`$ by projection. Suppose it is nonzero on $`\widetilde H_{q-1}`$ over a field. Then $`W(U_0)=\partial Q`$, since a punctured sphere is contractible. Each selected face has convex image contained in a single facet. To see this, take a relative interior point of the image and a supporting facet there. Its equality extends across the image by relative interior. Thus at least one separate sublist is required per facet, by testing their relative interiors. In particular

```math
 f(Q)\le K_h(a)=\sum_{j=1}^{\min(h,a)}\binom{a}{j},
 \qquad |\mathrm{vert}(Q)|\le \binom{f(Q)}q ,
```

where $`f(Q)`$ counts relative facets. The vertex bound uses $q$ independent tight facet normals at each vertex in the affine hull. If the detected class comes from windows in a plane then $`q\le2`$, since the map factors through the full visible-boundary diagram just compared, whose attachment is null on lower-dimensional flats. For correlation we obtain

```math
 b K_h(a)\ge (3/2)^n \qquad\text{for a nonzero visible class on a plane.}
```

The image condition on $U_0$ and use of the **same** sublists at all windows are necessary hypotheses of this argument. One may always describe the full inverse facets with $`h\le d-q+1`$. Indeed their dimensions are at least $`q-1`$ by projection, and a basis of their active row normals in the affine hull recovers all the equalities. A restriction on $h$ independent of the hidden dimension needs additional evidence.

This bound also follows by ordinary face counting once coverage is known. It is a conditional diagnostic, with no claim to improve the unrestricted count. Full redesign can make $q$ large, invalidate the single-row hypothesis, or change the sublists that carry the class. Recovering high-dimensional spheres from a description is by itself inexpensive.

## Checks and scope

[Attachment.lean](Attachment.lean) verifies the nonvanishing estimates for the normalized straight homotopies. Use the [pinned command](maps.md#verification-and-prior-art) with `Attachment.lean`. With Lean 4.19.0, trust zero, the three declarations report `propext`, `Classical.choice` and `Quot.sound`. The first uses a functional nonnegative on the initial vector and positive on the final one, as provided by inner product with the latter vector. The second uses a kernel vector. The third uses convexity of the inner slice. Continuity, homotopy equivalences, degree, dimension arguments and row accounting are hand proofs. The earlier square control realizes the case $`q=2`$.

This test was checked against the primary editions linked here. The academic citation and reference comparison added arXiv 0907.1186, 1111.0444 and 1307.3543 and the journal identifiers 10.1365/s13291-010-0001-8, 10.1016/j.disc.2012.09.015 and 10.1007/s00454-014-9655-9 to [the earlier coverage](maps.md#verification-and-prior-art). The local citation sources are incomplete, particularly for the wedge. The operation, bounded-extension theorem and ordinary lower bound are prior work. No priority or independent verification is claimed for the application.
