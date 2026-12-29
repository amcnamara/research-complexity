# Selecting one contact per fundamental loop

**Theorem.** Let $M$ be a connected closed oriented simplicial PL 3-manifold with $n$ tetrahedra and at most $B$ at any vertex. Fix an integer $`q\gt8`$ and a spanning tree $S$ in the old graph rooted at $o$. Give each oriented chord $e$ one weight $`w_e\in\{-1,0,1\}`$, taking just one orientation of each unoriented chord. Let $`L_e`$ go from $o$ by $S$ to its tail, traverse $e$ and return by $S$. We construct **one closed hyperbolic 3-manifold** $P$ and a degree-one map $`p:P\to M`$ surjective on fundamental groups and fixing the embedded old graph after subdivision.

For an arbitrary finite cover $`M'\to M`$, let $P'$ be its pullback and $`p':P'\to M'`$ the lifted comparison. On the common fiber over $o$ let $`P_e`$ have a one in row $i$ and column $j$ precisely when transport along $`L_e`$ sends $i$ to $j$. Write

```math
\Delta(P_e)=2I-P_e-P_e^{\mathsf T},
\qquad A=\sum_{e\notin S}w_e\Delta(P_e).
```

Then in integral homology there is a splitting

```math
H_1(P')\simeq H_1(M')\oplus\mathrm{coker}(I+qA)
\qquad (1)
```

with $`H_1(p')`$ projection to the first factor. The second factor is finite of order prime to $q$, since the determinant is one modulo $q$. This is one cokernel of a sum on the **same** sheet set. No regularity or transitivity is required. The map preserves integral homology downstairs, since all sheet matrices on a singleton are identities and degree one gives the remaining degrees by duality.

The output has $`O_B(n+q)`$ tetrahedra with vertex stars and subdivision length per old edge bounded solely in terms of $B$. The manifold and edge dictionary use $`O_B((n+q)\log(2(n+q)))`$ bits and deterministic printing time polynomial in $n+q$, with $q$ charged by value. The tree and selected edges may affect the geometry. The construction never uses a cover, an action, a score or random bits. Pullback is a natural bijection on based actions into every group $G$ with $[G,G]$ of exponent dividing $q$, preserving images and simultaneous evaluations of all old words. The same theorem holds for any fixed finite weight alphabet of integers, with constants allowed to depend on that alphabet.

## One simple loop and simultaneous choices

For a specified simple edge loop $L$, omit one edge $e$ of $L$, keep its complementary path and extend this path to $S$. The omitted edge cannot be added in this extension. Root on $L$ and orient $e$ consistently. The based chord word is $L$ up to backtracks and choice of starting point. Set only $`w_e=1`$. This gives precisely

```math
\mathrm{coker}\bigl(I+q(2I-P_L-P_L^{\mathsf T})\bigr).
```

A different path from a common root to $L$ only conjugates its permutation, which reindexes this single cokernel. Reversing direction leaves the matrix unchanged.

For pairwise vertex-disjoint simple loops, omit one edge per loop and extend the union of complementary paths, a forest, to a single spanning tree. This works for every such collection simultaneously. More generally this step works if the omitted edges are distinct, none lies on a retained path, and the retained paths form a forest. For a specified **based** comparison use the following condition.

* Use one root and one tree containing all the complementary paths. Base each loop by the tree path to its first point on the loop. The two paths from that point to the endpoints of the missing edge are then the two subpaths of the complementary path. This gives the chord word, up to inversion. Supplied simple stems can be included whenever they avoid the omitted edges and their union with the complementary paths is a forest.
* More generally it suffices to provide this tree and have the requested based classes agree in $`\pi_1 M`$ with the chord classes up to individual inversions and **one simultaneous conjugation**. This is a sufficient condition on the inputs, with no word problem test required in the construction. For a particular cover the analogous condition on permutations suffices.

Independent conjugations need not preserve (1). For two positive weights on three sheets, two copies of $(12)$ give determinant $1+8q$, whereas $(12),(23)$ give $(1+2q)(1+6q)$ by the two-edge path Laplacian. The separate cycle types coincide. For a connected example take the two circle generators in the connected sum of two copies of $`S^1\times S^2`$ with monodromies $(12),(23)$. They generate a transitive action with trivial deck group. Rebase just the second circle along a loop whose image conjugates $(23)$ to $(12)$, available since the two permutations generate $`S_3`$. The action stays fixed while the proposed sum changes. This tests the comparison of labels, without assuming every independent choice can come from a single tree.

## Proof of the construction

Use the [variable-denominator replacement](../uniform-slope/transfer.md) at `1d4c576db0041e4fc56123ac29362e1a2c4da77e` and the [lift calculation](../lifted-linking/matrix.md) at `21c26e61f65d1b2c364d557607267a3864726192`. Here is the choice left undetermined by those results.

1. Make $`W=M\mathbin{\#}Y_q\mathbin{\#}Y_q`$ with the two hyperbolic integral homology spheres obtained by $1/q$ filling the figure-eight exterior. The punctures lie in the interior of a tetrahedron of $M$. Let $`g:W\to M`$ pinch the two insertions. In the resulting graph keep the subdivided $S$. For each old chord include its subdivided path except for one subedge $`b_e`$. All added pieces are branches on the tree and all old graph vertices, including subdivision vertices, are now in it. Extend to a spanning tree of $`W^{(1)}`$ without changing paths within the old graph. Its based word at $`b_e`$ maps by $g$ to $`L_e`$.
2. Apply the [routing lemma](routing.md) to this tree in the padded triangulation. Its extension $R$ in the contact graph has a distinct reserved contact $`a_{b_e}`$ per old chord. Orient its crossing along the corresponding path. The based contact loop maps to $`L_e`$ after pinching, using one root track for all chords. The geometric convention in the lift calculation may orient a contact oppositely. The transpose in $`\Delta`$ removes this ambiguity.
3. Splice at precisely the contacts of $R$. At every remaining contact set the [mixed closure linking](../lifted-linking/surface.md) equal to zero except at the reserved contacts, where it is $`-w_e`$. This uses bounded full twists of the incoming ends with the seam arcs kept fixed. The signed contact formula there contributes $`\ell(P+P^{\mathsf T}-2I)`$, which explains the minus sign. The tangle identifications still satisfy the same Myers proof and the knot $J$ still contracts in $W$. The knot and its tube avoid the old graph.
4. Fill its exterior $X$ along $`\mu+q\lambda`$ using the recomputed preferred parallel $`\lambda`$. Use the common-exterior map $`f:P\to W`$, extending by contraction of the torus via $J$, and set $`p=g\circ f`$. The pinned proof gives degree one and surjectivity on fundamental groups. The meridian restores the reducible $W$, so the same exceptional slope distance bound gives hyperbolic $P$ for every $`q\gt8`$.

Pull back $M'$ first to $W'$. Its sheet transport is induced by $g$, so in the root labels the reserved permutations are the required $`P_e`$ or their inverses. The preimage of the exterior is common to both fillings, with one peripheral torus per sheet since $J$ contracts. By the pinned calculation the meridians are independent in first homology there, with splitting given by intersection with lifted spanning surfaces. The columns expressing the lifts of the downstairs $`\lambda`$ in this meridian summand are the columns of $A$. Thus the new filling kills exactly the columns of $I+qA$ in the meridian summand. The lifted $g$ replaces punctured integral homology spheres by balls and is an integral homology isomorphism by excision. This gives (1), component by component, including disconnected covers. The same proof of (1) works with direct sums on infinite sheet sets, using ordinary chains as in the pinned calculation. The finiteness and determinant assertions apply only to finite sheet sets.

## Resources and based actions

There are $t=O(n+q)$ tetrahedra of bounded stars in $W$, including two fixed-width caps costing $48+192q$ tetrahedra each before subdivision. Its second subdivision has $`T=24^2t`$ tetrahedra. The graph construction consumes existing contacts. Each receives one of a fixed finite list of local identifications. With $m=4T$ longitudinal intervals, recompute the provisional framing $k$ by the local flag and cone chain, so $`|k|=O_B(m)`$ even if linearly many weights are nonzero. The [uniform cap](../uniform-slope/collar.md) implements columns $(q,1-qk),(1,-k)$ at cost at most $`64m+192(q+|k|)`$ before subdivision. The local overlays and the straight layer cost $`O_B(m)`$. The parent star and old-edge bounds persist because the only changes are choices of switches and bounded ball templates. Tree searches, labels, local triangulations and all path lists take polynomial time. The tree plus one weight per chord is a compact specification, even when explicitly listing all rooted words would be longer.

For any exterior action into the indicated $G$, $`\lambda`$ maps into $[G,G]$ because it is zero in integral first homology of $X$. The two filling equations therefore coincide. The same argument forces the actions on the padding summands to be trivial by meridional filling in the 3-sphere. The [parent edge algorithms](../hyperbolic-loops/transfer.md) extend by trivial labels on the summands and boundary potentials on the cap, then invert by multiplication along old edges. They commute with relabeling, use polynomially many group operations and preserve transitivity and all ties. These facts use the preferred longitude downstairs and the contractible knot. They do not require $A=0$ upstairs.
