# Hyperbolic replacement preserving the marked graph

**Theorem (author proof).** Fix $`q\gt8`$ an integer and $B$ a star bound. Let $M$ be a connected closed oriented PL 3-manifold given by a simplicial triangulation with $n$ tetrahedra and at most $B$ tetrahedra at a vertex. There is a deterministic polynomial-time construction of **one** closed hyperbolic 3-manifold $P$ with the following properties.

1. Its simplicial triangulation has $`O_{B,q}(n)`$ tetrahedra and uniformly bounded vertex stars. It contains the entire old 1-skeleton as an embedded subdivision with at most $C(B,q)$ edges per old edge. Thus every disjoint family of simple edge loops of length at most $`\ell`$ remains disjoint and simple, with lengths at most $`C(B,q)\ell`$.
2. There is a degree-one map $`p:P\to M`$ restricting to the original identification on that graph and inducing an integral homology isomorphism. In particular integral homology spheres go to integral homology spheres.
3. For every group $G$ satisfying $`g^q=1`$ for all $g$, pullback along $p$ gives a bijection on based homomorphisms to $G$ with unchanged images, commuting with target homomorphisms. It preserves all simultaneous evaluations of based edge words on the old graph. For a fixed finite target the bijection and inverse on triangulation presentations are computable in polynomial time.

The output triangulation is chosen before the marks, actions or scores. The bound concerns cells and marked edges. No uniform bound on the hyperbolic lengths of geodesic representatives is meant.

## Force an exceptional slope

Use the [startup common-exterior construction](../../reports/2026-12-29-153405-startup.md) at `6bfdbd66982430fca1f0c2d8984f2125106141f2`. The two fillings of a knot exterior killing $`\mu`$ and $`\mu\lambda^q`$, respectively, have exactly the same allowed homomorphisms on that exterior for targets of exponent dividing $q$. Indeed, for any such $`\rho`$,

```math
\rho(\mu\lambda^q)=\rho(\mu).
```

Van Kampen identifies each filled group as the quotient by the corresponding normal closure. Restricting by either quotient is injective on homomorphisms and the displayed identity identifies the two ranges. This direct observation is related to [Gilmer, Definition 2.2 and Proposition 2.8](https://msp.org/agt/2007/7-4/agt-v7-n4-p04-p.pdf#page=6) on weak congruence and exponent quotients.

Let $Y$ be $1/q$ filling of the [figure-eight knot](https://arxiv.org/pdf/2002.12652#page=90) in $`S^3`$. Its exterior has complete finite-volume hyperbolic interior by the two regular ideal tetrahedra, as in Purcell, Examples 4.14 and 4.16. Its meridian is exceptional since it gives $`S^3`$. The geometric intersection distance between slopes $(1,0)$ and $(1,q)$ is $q$. By [Lackenby and Meyerhoff, Theorem 1.2](https://arxiv.org/pdf/0808.1176v1#page=1), two exceptional slopes on such a one-torus exterior have distance at most eight. Thus $Y$ is hyperbolic, with nontrivial fundamental group. The numerator one gives an integral homology sphere. By the common equation all maps from $`\pi_1(Y)`$ to the stated targets are trivial.

Set $`W=M\mathbin{\#}Y\mathbin{\#}Y`$. Use two disjoint small balls strictly inside an old tetrahedron to attach the punctured copies. Fixed triangulations of the summands and the local replacement with the old tetrahedron boundary unchanged cost $`O_q(1)`$ cells and preserve bounded stars. These are literal fixed pieces, for instance from drilling a fixed polygonal figure-eight and attaching a solid torus by the fixed slope, then taking simplicial subdivisions with boundary collars. The whole old graph stays in place. The two added factors force $W$ to be nonhyperbolic even if $`M=S^3`$. The separating sphere cutting off one $Y$ cannot bound a ball on either side since both sides have nontrivial fundamental group. Closed hyperbolic manifolds are irreducible.

## Drill once and fill once

Apply the [controlled Myers construction](framing.md) to this $W$ with **the spanning-tree switches**. Its actual oriented knot $J$ has hyperbolic exterior $X$, with only one torus boundary. The core curve, tubes and every surgery avoid the old graph. The meridian $`\mu`$ fills to $W$, so it is exceptional. Attach the [rotating disk solid torus](cap.md) along $`\mu+q\lambda`$ using the computed preferred chart of $J$ in $W$. The distance from $`\mu`$ is $`q\gt8`$, proving this particular $P$ hyperbolic by the same theorem. No choice among several outputs or recognition test occurs.

In integral homology $`[\lambda]=0`$ in $X$. Both fillings therefore impose the **same integral relation** $`[\mu]=0`$. This is distinct from equality of the group equations on exponent-bounded targets. A bad parallel could preserve the target equations while introducing torsion into integral homology.

## A map realizing the comparison

There is a useful stronger conclusion from the tree choice. Initially each oriented circuit bounds its own dual disk. Switching the two successors at a common vertex of *different* circuits concatenates their loops based at that vertex, up to cyclic choice of starting point. A concatenation of null-homotopic loops is null-homotopic. At every step the two circuits belong to distinct tree components, so induction makes the final tour null-homotopic. Each tangle arc is homotopic relative to its ends to its route through the zero-ball center. Homotopies need not keep the two arcs apart. Hence $J$ itself is null-homotopic in $W$. This argument would not follow merely from the chain equation for an arbitrary directed tour.

On $X$ map to $W$ by inclusion. The boundary map contracts in $W$ by first retracting the old tube to $J$ and then contracting $J$ through a PL singular disk. Use this homotopy on a collar of the new solid torus boundary, precomposed with the attaching map, then map the rest of the solid torus to the endpoint. The resulting map $`P\to W`$ has degree one. Choose a point of the open exterior off the two-dimensional disk image. It has one preimage at which the map is the orientation-preserving identity. The first stage of the contraction stays in the old tube. On $`\pi_1`$ the map is induced by the common exterior quotient to $`\pi_1(W)`$ and is onto. In particular, the longitude maps to the trivial element, since the knot contracts in $W$.

Compose with the degree-one pinch $`W\to M`$ which fixes the old graph and maps each punctured summand into its former ball. It induces projection of the free product killing the two added groups and an isomorphism on integral first homology. Thus $p$ has degree one, induces a surjection on fundamental groups and is an isomorphism on integral first homology. The degree-one identity for cap product, duality and the isomorphism on $`H^1`$ then imply an isomorphism on $`H_2`$ as well. Degrees zero and three are immediate.

For a basepoint on the old graph, write $`\pi`$ for the based fundamental group. On homomorphisms the maps are

```math
\mathrm{Hom}(\pi M,G)\longrightarrow
\mathrm{Hom}(\pi W,G)\longrightarrow
\mathrm{Hom}(\pi P,G).
```

The first arrow extends by the two trivial representations, bijectively by the property of $Y$. The second is the common-exterior bijection, because the comparison map restricts to inclusion on $X$. Both are pullbacks. Their composition is pullback along $p$. The images coincide by surjectivity on $`\pi_1`$. The pullback fixes every evaluation of the original based words at once. In particular there is no per-loop choice of conjugator. For permutation targets the maps commute with all simultaneous relabelings, preserve transitivity and give bijections of isomorphism classes over the respective bases. This is a claim about all representations of the specified exponent. It does not claim that lifts of $p$ preserve the homology of covering spaces.

## Literal size and the two algorithms

Choose all spanning trees and orientations deterministically from the simplex indices. The drilling uses $`T=24^2(n+O_q(1))`$ tetrahedra before local cuts, $m=4T$ intervals, a bounded number of models per simplex and bounded shear per interval. The cap and its collars add $`O_{B,q}(m)`$ cells. Subdivision factors are accounted for in the two linked proofs. Unbounded fan-in to a cone point is avoided even at the center of the cap. All counts include the final simplicial refinement. The output can be printed as lists of tetrahedra and old-edge paths in $`O_{B,q}(n\log(2n))`$ bits. Literal word lists add only a bounded multiple to the number of edge traversals per source letter in edge notation. In particular bounded-length disjoint marks add at most $`O_{B,q}(n)`$ indices in total since they share no vertices. Construction and rational overlays take polynomial bit time.

For clarity one can compute both maps without printing the singular homotopy.

* Represent a based action by oriented edge transports, inverse on reversal, with the triangle equations and identity on a fixed maximal tree rooted at the basepoint. Tree normalization is unique under changes of labels at vertices fixing that root. Path products use travel order.
* From $M$, extend the transports over $W$ by trivial extension on the punctured summands. In a subdivided old simplex choose for each new vertex an anchor among vertices of its minimal old face. Give an edge the transport between its anchors in a common simplex. The triangle equations give a consistent extension and the correct old-path products. In the modified tetrahedron use its vertex potentials for the original boundary labels and extend these potentials over the replacement, which realizes the desired trivial representations. The same anchoring rule on $W$ gives transports on the drilled pieces in $X$, triangulated within the original simplices. Collars extending a boundary refinement use the projection to that boundary.
* On the torus of $X$ every based loop already has trivial transport in these data. The meridian bounds in $W$ and a parallel is homotopic there to the null-homotopic $J$. Integrate transports along a boundary tree to get vertex potentials on the torus, extend arbitrarily to interior vertices of the attached torus, and take their differences in the group. Tree-normalize the output with the old basepoint. This implements the unique descent through the filling.
* In reverse multiply edge labels along each surviving old edge, then normalize along the original tree. These products satisfy the old triangle equations because by the bijection every output action comes from a source. This reasoning does not require the original triangle interiors to be present after drilling. The old based paths generate $`\pi M`$, which proves that this is the inverse on both sides.

These procedures use polynomially many group operations with fixed finite tables. They also apply when the supplied representation is intransitive or trivial. No scoring or representation search takes place.

**Dependencies.** The general transfer uses the established Myers construction, hyperbolicity of the figure-eight exterior, the exceptional-distance bound, and standard PL and algebraic topology. It uses the common-exterior padding idea from the named startup report. Neither the earlier sparse realization nor a formulation lower bound is an input to this theorem.
