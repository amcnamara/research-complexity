# One self-linking observation at fixed lift orders

**Candidate geometric counterexample.** Change the installation once, before scores. In addition to the complete old measurements there is a single disjoint simple marked curve of bounded combinatorial length. Its permutation is trivial on every connected five-sheet class. Its lift orders and the isometry type of the **added** torsion form are independent of the assignment. Even so, the five self-pairings of its lifts in the standard representatives of $`\mathbb Q/\mathbb Z`$ give the sum of the third products by one fixed affine rule. Total incidence in the new components is linear in the number of ports.

The [earlier signed scalar construction](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-171905-lifts.md) at `2321b08bd2f473b047539e7177ee887c64ef0c5d` already lets an **order** vary with a specified score. The point here is to fix even the orders, use a self-pairing without a nonlinear denominator extraction, and price the precision.

## Desired two-component matrix

On a full assignment, write $`u_i=a_{i,j_i}`$, $`v_i=a_{j_i,i}`$ for the two directed entries at the third port $`j_i=m+3i`$. Put

```math
T=\sum_i u_i v_i,\qquad
t=1+11\sum_i\big(u_i+v_i-(u_i\oplus v_i)\big)=1+22T .
```

On the mixed configurations $`u_i=x_i`$ and $`v_i=y_i`$. Take $D$ the least positive power of $121$ with $`D^2\ge180000(m+1)`$, and $`s=(D-1)/120`$, an integer. Then $`D^2=\Theta(m)`$ and $`s=O(\sqrt m)`$. All these choices depend only on the public dictionary and its size.

In common sheet coordinates let $P$ be the permutation matrix of the common double transposition on the constant anchors, and $`\Delta(P)=2I-P-P^{\mathsf T}`$. We will have two nullhomotopic surgery components with preferred lifted longitude columns in the meridian basis given by

```math
A=\begin{pmatrix}s-t&-t\\[0pt]-t&-s-t\end{pmatrix}\otimes\Delta(P),
\qquad Q=\begin{pmatrix}30&0\\[0pt]0&-30\end{pmatrix}\otimes I_5 .
```

Use slopes $`\mu_j+q_j\lambda_j`$, where $`q_1=30,q_2=-30`$. The relation columns are $`C=I+AQ`$. First compute the resulting reading. The geometric construction and the linking convention follow below.

## Opposite slopes

On either moved sheet pair the symmetric sheet direction sees identity in $C$ and the antisymmetric direction sees

```math
C_- =D I-120tN,\qquad
N=\begin{pmatrix}1&-1\\[0pt]1&-1\end{pmatrix},\qquad
N^2=0,\qquad
C_-^{-1}=D^{-1}I+120tD^{-2}N .
```

These decompositions are over the rationals. Integrally the two sheet generators of each component become opposite, by adding its two relation columns. Eliminating one leaves the displayed $`C_-`$ on the two generators left. Its determinant is $`D^2`$. Its entries generate the unit ideal since $`\gcd(D,120t)=1`$ by reduction modulo $11$. This gives a single cyclic group of order $`D^2`$ on each transposition. The fixed sheet contributes zero. The two transpositions are orthogonal.

Normalize the torsion linking convention to $`-Q C^{-1}`$ on the meridians, reversing all values first for the other orientation convention. Its first-component diagonal on a moved sheet is

```math
-15\left(1+\frac1D+\frac{120t}{D^2}\right)
  \equiv -\frac{15D+1800t}{D^2}\pmod1 .
```

The factor of one half comes from projecting a sheet basis vector onto each of the symmetric and antisymmetric directions. The numerator is a unit modulo $11$. Hence this generator has exact order $`D^2`$. The other component has residue $`(15D-1800t)/D^2`$ and also generates. The added *unmarked* torsion forms on the two copies are isometric across all $T$. For each copy the ratio of any two first-component numerators is one modulo $11$ and thus a unit square modulo $`D^2`$. Indeed lift a root starting at one, adding a multiple of $`11^j`$ to correct the next digit since twice the root is invertible modulo $11$. Rescale the generator. This isometry does not preserve the designated lift of the first meridian when the self-pairing changes.

Let $U$ be a positive meridian of the first component. For its five integral lift classes $`g_a`$ on a supplied class use $`[\,\cdot\,]`$ for the representative in $`[0,1)`$. The marked reading is

```math
L=\frac14\sum_{a=1}^5[\ell(g_a,g_a)]
 =1-\frac{15D+1800(1+22T)}{D^2},\qquad
T=\frac{D^2(1-L)-15D-1800}{39600}.
```

The zero lift contributes zero. On the other four the fraction subtracted from one lies strictly between zero and $`1/4`$, since $`m\ge4`$, $`0\le T\le m`$, $`D\ge900`$ and $`D^2\ge180000(m+1)`$. There is no wrap. No sheet matching, sign guess, change of basis or determination of a cyclic generator by an optimization is needed. This is an affine combination of numerical entries after fixing the representatives as part of the measurement. It is not a homomorphism from $`\mathbb Q/\mathbb Z`$ to the reals.

## Geometric installation

Use the source, bounded disk accesses and common frames from [the first return](../lift-invariance/geometry.md) at `e1b104c1b15018cc140d137882fe678b277cfa63` **before** the last hyperbolic replacement. The product version suffices. The optional contour version uses the same stated extra constant-anchor hypothesis there. In the disk frames the three probe types at each site give $`P^{u_i},P^{v_i},P^{u_i\oplus v_i}`$. The constant anchor has transport $P$. Their inverses give the same permutations. The two directions and the reciprocal pair are in one cell. Consecutive third cells $`(i,m+3i)`$ have grid distance four. Carry connectors in the simply connected routing region and use the local product accesses to the individual models. Transport the disk frames along these paths. All active permutations are the same in this convention. Matching only their cycle types would not suffice.

Use the [box](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/box.md) at `dca2972a89645dfc14b18f533c58d8437367e1e0` in disjoint solid tori along parallel copies of the indicated probes. Each local knot bounds a mapped disk in its torus. For a probe with transport $R$ its preferred parallel has lifted intersection matrix $`\Delta(R)`$. Mirroring the pattern reverses all the linking signs, and a possible inversion of core transport leaves $`\Delta`$ unchanged. The following instructions use actual copies in bounded number per site.

* For each common signed contribution put two parallel copies of the same local knot, with the second following a zero-linking longitude of the first. Orient them consistently. Use one negative constant, eleven negative copies of each of the two input probes per site, and eleven positive copies of the reciprocal XOR probe there. The common contributions sum to $`-t\Delta(P)`$.
* In private tori for component one use $s$ positive constant boxes. For component two use $s$ negative constant boxes. Distribute them evenly along the sites. There are $`33m+1`$ common tori and $`2s`$ private ones.
* Join the first knots consecutively by bands in site order, including the first private knots. Do the same independently for the second. Use a path for each component. All attachments are oriented boundary connected sums of the mapped disks. They leave a mapped disk for each of the two resulting knots. Use the access in the first rectangle visited in the box lift calculation, on the $`F_1`$ side, for each attachment. This avoids changing sheet labels by traversing the connector of that box.

Here are local details for these band sums. On a free straight arc of the side of $`F_1`$ at $`z=1`$, $`1\lt x\lt3`$, the other rectangle at width one is absent. Reserve disjoint small subintervals there. For the common copies take two normally separated disk patches with the boundary arcs parallel, choosing the framing correction on a different subinterval. This can be done by a small push near the reserved arcs, extending the parallel over the rest of the boundary with the prescribed number of twists and adjoining the corresponding annulus to a spanning disk. One can equally displace both patches to opposite sides of the plane. Exit each on its own side, in the positive or negative $y$ direction to the torus boundary. Other disk pieces and any framing twists miss those exits. The sign-reversed model has the reflected choice. Reserve one more free arc at a first-component private box for the short square meridian $U$. The disks need not be mutually disjoint. Their seams at the exits and the narrow band strips outside the tori can be made disjoint from the other boundary curves and unintended disk intersections.

Outside these neighborhoods route disjoint cores for the bands with the stated local accesses, then take thin strips about them. A prescribed orientation at each end is achieved by matching the strip ends in the normal disks along its interval. General position in the three-dimensional blocks first separates the finitely many core arcs with fixed end collars from each other and the old graph. Keep every local box and strip off all the old graph and the disjoint separate-control tori. There are boundedly many passages in every block since walk lengths between neighboring sites and total visits per site are bounded. A site shared by the two band paths uses distinct parallel passages. The singular disk of each connected sum uses strips forming a tree, so labels on its local disks propagate by the chosen accesses. There is no additional monodromy along a loop of strips.

## Check the presentation on every cover

For different lifted sheets, compute the linking of the lifted knots by intersecting the first lifted spanning disk with the other lifted boundary. In a common box the off-sheet entries between parallel copies are the original off-sheet entries. An annulus bringing the parallel back to its core knot is in the tube on the other sheet and misses the first knot, so it does not change this linking. The same calculation holds within either component for distinct lifts. In a private box only one component occurs. Joins cause no further off-sheet intersections. The attachment patches are isolated and the strips are disjoint outside them. Downstairs the distinct components have linking zero by the local zero framings and the same band argument.

For each lifted disk and each component, the sum over the other sheet index equals the downstairs linking by projection, using the preferred parallel for self entries. This sum is zero. It determines the same-sheet entries too. Thus a common box gives its signed matrix in **all four** component blocks. A private box contributes only to its own diagonal block. This proves the matrix $A$, since $`\Delta(I)=0`$. A remote basing that changed the active transposition at only one negative term would invalidate the cancellation.

Drill the two knots. Both downstairs longitudes vanish in the common exterior homology. They die after meridional restoration by contraction of the knots, and the meridian coefficients from the disks vanish by the preceding downstairs calculation. In any exterior action into $`S_5`$ both longitudes therefore land in $`A_5`$, of exponent $30$. The signed fillings impose just the old meridian equations on every such action, with unique extension, preserving images, relabelings and exterior paths. This also works in the presence of the earlier separate surgeries by using disjoint exteriors and zero mixed entries. Downstairs $A$ is zero on one sheet, so integral sphere homology persists.

Upstairs all peripheral tori lift sheet by sheet. As in the [meridian splitting](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/surgery.md), restoration kills free meridian generators split off by intersection with lifted disks. The preferred parallels project to zero on restoration, so the new relations lie entirely on these generators with columns $`I+AQ`$. To compute the pairing, bound $`\lambda_j-\sum_i A_{ij}\mu_i`$ in the exterior by a chain with peripheral product collars. Subtract $`q_j`$ times that chain from the newly attached meridian disk for column $j$, using boundary chains for slope addition. Its boundary now represents the column of $C$. Against small exterior pushes of meridians only the longitude collar on $j$ intersects, with contribution $`-q_j`$ in the fixed convention. Rational combinations using $`C^{-1}`$ give the stated matrix. The meridian form is nonsingular as also seen from its unit numerators. The degree-one map restoring the old manifold is defined by contracting the torus through the nullhomotopy of each knot. Duality gives an orthogonal copy of the old torsion linking form. The old graph misses the disk images and represents the old summand as in the first return. Only the extra forms have been asserted constant across arbitrary assignments. In particular on the balanced switches of [the local test](locality.md) with $x$ fixed, even the old ambient paired types agree, so the change in the marked value can be isolated.

## Mesh and price

The two surgery knots have $`O(m)`$ local pieces each. For each use a provisional parallel obtained from local normal sections joined over bounded patches. Take a grid of width $`w=O(m)`$ and four meridional edges on its tube, using the bounded local overlays of [the slope construction](../../../../../marked-covers/runs/marked-covers-dec29/tickets/uniform-slope/transfer.md) at `1d4c576db0041e4fc56123ac29362e1a2c4da77e`. Its self-framing $k$ is the intersection with the mapped disk of linear size. Both use bounded local models and bounded visits, so after local transverse perturbation $`|k|=O(m)`$. The preferred direction is $`\lambda_0-k\mu`$ from the provisional $`\lambda_0`$. The [collar lemma](../../../../../marked-covers/runs/marked-covers-dec29/tickets/uniform-slope/collar.md) at that pin permits either sign of the slope parameter and charges at most $`64w+192(|q|+|k|)`$ tetrahedra per cap before common subdivision. Its variable twists do not touch the square mark.

The two long components need no separate hyperbolicity assertion. Apply the prior candidate [zero-linking replacement](../../../../../marked-covers/runs/marked-covers-dec29/tickets/lifted-linking/transfer.md) at `21c26e61f65d1b2c364d557607267a3864726192` to the entire closed filled mesh once. Its comparison carries the short graph and all based actions and induces an integral homology isomorphism on every pullback. Degree one preserves the pairing. The new installation costs $`O(m)`$ local pieces and $`O(m\log m)`$ indexed instructions in addition to the source before common replacement. The final host has $`\Theta(n^2)`$ tetrahedra with bounded stars and $`O(n^2\log n)`$ printed bits, with deterministic polynomial printing under the earlier templates. Only a bounded number of marks and frame letters per original site are used. A supplied cover can be handled through the original readings or by the integral presentation and bounding chains. Neither a generator of the full mesh nor an independent proof of the replacement is part of this check.

**Precision.** The scalar $L$ uses a common denominator $`D^2=\Theta(m)`$ and adjacent levels are separated by $`39600/D^2`$. Thus the exact scalar and the affine coefficients need $`O(\log m)`$ bits each. One can use exact rationals or recover integer $T$ by nearest-integer rounding from error strictly below half that spacing. If the other weights are integers with at most $w$ bits, substituting the affine rule and clearing fixed denominators costs at most $`w+O(\log m)`$ bits per new coefficient including the offset. No rounding of final scores or tied comparisons is needed.

This order of precision is necessary for one scalar in a bounded interval of length one. On the independent switches the target minus any old affine price takes at least $`m+1`$ values along a chain of steps of at least $`1/2`$, by the two-bit range argument in [orders.md](orders.md). If this residual is a constant plus a scalar times one new reading, the coefficient has absolute value at least $`m/2`$. The alphabet needs at least $`m+1`$ symbols. A single value on a grid of common denominator $H$ thus needs $`H\ge m`$, and some adjacent symbols are separated by at most $`1/m`$. These are costs of the specified affine measurement. They do not apply to arbitrary formulations.

[Pairing.lean](Pairing.lean) verifies the determinant, inverse, diagonal formula, chart bounds and decoder. [paired.py](paired.py) tests the integral ten-generator matrices, their invariant factors and rational inverse, the orders of individual generators and the representative convention for $705$ choices. It also checks signed contributions on $276$ small input lists. The installation and the full geometric interpretation of those matrices remain hand arguments.
