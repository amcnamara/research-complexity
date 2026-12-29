# One hyperbolic output, all pulled coefficient systems

**Theorem (author proof).** Let $M$ be a connected closed oriented simplicial PL 3-manifold with $n$ tetrahedra and at most $B$ incident to each vertex. For an integer $`q\gt8`$, the [uniform construction](../uniform-slope/transfer.md) at `1d4c576db0041e4fc56123ac29362e1a2c4da77e` with the [zero-linking choices](surface.md) gives a closed hyperbolic 3-manifold $P$ and a degree-one map $`p:P\to M`$ fixing the embedded old graph up to subdivision. It is onto on fundamental groups. For **each** local system $L$ of abelian groups on $M$,

```math
p_*:H_*(P;p^*L)\longrightarrow H_*(M;L)
\quad\text{is an isomorphism}.
```

In particular every cover of $M$ receives an integral homology equivalence from its pullback. The fundamental group kernel is perfect. All based actions on the two manifolds correspond by pullback whenever the target has derived subgroup of exponent dividing $q$. The same holds for extensions of such targets by groups with no nontrivial perfect subgroups.

The single output uses $`O_B(n+q)`$ tetrahedra with stars and lengths of subdivided old edges bounded solely in terms of $B$. Printing the triangulation and old-edge dictionary uses $`O_B((n+q)\log(2(n+q)))`$ bits and deterministic polynomial time in $n+q$, charging $q$ numerically. No marks, actions, cover, coefficient system, scores or random choices enter the output.

## The two maps and the costs

The ingredients from the pinned proof are as follows.

1. Perform $1/q$ surgery on the figure-eight knot in the 3-sphere to produce each of two copies of $`Y_q`$. Their first homology vanishes by the meridian relation. The meridian of the exterior is exceptional, so distance $`q\gt8`$ gives hyperbolic fillings by [Lackenby and Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1). Each copy uses a fixed exterior and a cap of $48+192q$ tetrahedra before subdivision. Insert the two punctured summands at two disjoint small balls in a tetrahedron of $M$. The result $`W=M\mathbin{\#}Y_q\mathbin{\#}Y_q`$ has $t=O(n+q)$ tetrahedra, stars bounded in terms of $B$ and bounded subdivisions of each old edge. It is reducible since each side of the first sum sphere retains an infinite free factor. Write $`g:W\to M`$ for the degree-one pinch, fixed outside the insertions.
2. Drill in this $W$, with the zero-linking rule at every non-tree ball. Use the [controlled exterior and framing](../hyperbolic-loops/framing.md) at `f292bed5d71d7bc09ded8f9fc13ea1a0b175c131`. By [the local proof](surface.md) the knot $J$ still contracts and its exterior $X$ still has one torus boundary and hyperbolic interior. The meridional filling gives the reducible $W$. Applying the same distance theorem to this exceptional meridian gives hyperbolic $P$ by filling along $`\mu+q\lambda`$, with $`\lambda`$ preferred.
3. **Recompute** the provisional parallel's linking $k$ after adjusting the tangles. In the second subdivision there are $`T=24^2t`$ tetrahedra. The bounding chain uses $4T$ flags and one cone correction per ball for the difference between its new strings and the corresponding radial portions. Each replacement still has constant complexity. With $m=4T$ longitudinal intervals, the same transverse intersection count gives $`|k|=O_B(m)`$ and $`\lambda=\lambda_0-k\mu`$. Keep the provisional tube chart. After a bounded overlay and a straight collar, install the [uniform cap](../uniform-slope/collar.md) with columns $(q,1-qk)$ and $(1,-k)$ in the basis $`(\lambda_0,\mu)`$. Its cost before subdivision is at most $`64m+192(q+|k|)`$. This implements the correction once. Each interval has bounded local data, every twist layer has fresh vertices and the old graph stays away from the tube. The fixed local models, bounded stars, final common subdivision and indexed lists give the bounds stated above.
4. Take $`f:P\to W`$ to be inclusion on $X$, retracting any extra mesh collars. Contract its peripheral torus along meridian disks and then contract $J$ using the tree disk. Send the rest of the cap to a point. The local path replacements in this singular disk still have bounded size. The [PL description](../uniform-slope/transfer.md) via elementary collapses remains polynomial. A regular point in the open exterior off the contraction image has one positive preimage. Inclusion of $X$ surjects on fundamental groups into $W$, so $f$ has degree one and is onto on fundamental groups. The same holds for $`p=g\circ f`$.

## Finite covers directly

For a connected finite cover of $W$, [equations (1) and (2)](matrix.md) give an isomorphism on integral first homology since $A=0$. Its pullback is connected by surjectivity, and the lifted map has degree one by comparing the two equal covering degrees. The first cohomology map is an isomorphism by universal coefficients. Naturality of cap product with the fundamental classes gives the second homology isomorphism. Degrees zero and three are immediate. For a degree $d$ cover of $M$, the pullback of $W$ has $2d$ punctured integral homology sphere insertions. Pinching them back induces integral homology isomorphisms by excision. Composition proves the finite-cover assertion, component by component. The same pinch explains why [the negative-linking alternative](matrix.md) adds the stated torsion even after the comparison to $M$.

## Universal comparison

Take $`\widetilde W`$, the universal cover of $W$, and let $`\widehat P`$ be its pullback under $f$. Their common exterior is $`\widehat X`$. Ordinary chains have finite support. Consider the map of pairs

```math
(\widehat P,\widehat X)\longrightarrow(\widetilde W,\widehat X).
```

The map is the identity on the common exterior. By excision the relative integral homology on each side consists of free abelian groups on the lifted solid tori in degrees two and three only, with one generator per torus in each degree. This is the direct sum of the solid torus pair calculations. The lift need not map a filling solid torus into its corresponding solid torus.

* In degree two orient the generators by their meridian boundaries. On the left these have classes $`[\mu_i]+q[\lambda_i]=[\mu_i]`$ in $`H_1(\widehat X;\mathbb Z)`$ by the [lifted surfaces](surface.md). The right boundaries are the same independent meridians, by [the meridian retraction](matrix.md).
* In degree three use relative orientation classes. Their boundaries on both sides are the same oriented tori, with signs fixed by the orientation of the common exterior. On the right the boundary homomorphism is injective because $`H_3(\widetilde W;\mathbb Z)=0`$. Indeed the universal cover is connected and noncompact since $`\pi_1 W`$ contains the infinite group of a hyperbolic summand.

Naturality with the injective right boundaries identifies the two relative maps as the identity in these bases. The exact pair sequences now give an absolute homology isomorphism. In particular this check handles the possible second homology of a reducible ambient universal cover.

Take a cellular approximation downstairs and lift it equivariantly. The mapping cone of its cellular chain map between these covers is bounded, exact and free termwise over $`\mathbb Z[\pi_1 W]`$, using the pulled-back deck action on $`\widehat P`$. Exactness as abelian groups suffices for exactness over the ring. The bottom differential onto the lowest nonzero term splits since the latter is free. Successive kernels are projective by the splitting, so induction gives a contraction over the group ring. Tensoring with any right module preserves that contraction. This gives the assertion for $f$ with all local systems from $W$.

For $g$ use the common complement of the two insertions. Any local system from $M$ is constant on the two balls and pulls back to constant systems on the punctured summands. Each punctured integral homology sphere has the homology of a point by the pair sequence and its orientation class, also with arbitrary constant coefficients by universal coefficients. Mayer–Vietoris for the two decompositions, with identity maps on the boundary spheres and common complement, gives the comparison for $g$. Apply the comparison for $f$ to $`g^*L`$.

A permutation module on the sheets computes ordinary integral homology of the corresponding covering spaces by lifting cells, including for infinite sheet sets. Taking the universal cover of $M$ gives a connected pullback with zero first homology. Its fundamental group is $`\ker p_*`$ on fundamental groups, proving perfection.

## The simultaneous dictionary

For any target $G$ with derived subgroup of exponent dividing $q$, every representation of $`\pi_1 X`$ sends $`\lambda`$ into $[G,G]$ since $`[\lambda]=0`$ in $`H_1(X;\mathbb Z)`$. Hence imposing $`\mu\lambda^q=1`$ is equivalent to imposing $`\mu=1`$. Each extension from the exterior is unique. The analogous calculation in the figure-eight exterior forces the two summand representations to be trivial because meridional filling gives the 3-sphere. Thus $`p^*`$ induces a bijection on based homomorphisms into $G$. This part works for either local linking choice.

For the zero-linking rule let $E$ surject onto such a $G$ with kernel $V$ containing no nontrivial perfect subgroups. Every representation into $E$ maps $`\ker p_*`$ into $V$ by the quotient comparison. Its image there is perfect, hence trivial. This proves unique descent to $`\pi_1 M`$, including for any solvable extension kernel. This last implication uses the [earlier perfect-kernel argument](https://github.com/amcnamara/research-complexity/blob/646de097f80dca3a5f8c02b9c7e16bf813d93236/branches/alexander-trivial-gate-compiler.md).

The [edge algorithms](../hyperbolic-loops/transfer.md) still apply. Extend the given action trivially on the summands, pull back on the common exterior and integrate the trivial peripheral holonomy into vertex potentials to extend over the cap. In reverse multiply along the printed old-edge paths. Descent proves these products satisfy the source relations. Normalize on based trees. Both operations use polynomially many group operations, commute with relabeling and preserve all simultaneous based evaluations and images, hence all transitivity and tie tests. The proof does not inspect the list of marks. The homological claim concerns every pullback from $M$. Only for actions covered by a descent argument does the dictionary also identify all output actions of the specified kind.
