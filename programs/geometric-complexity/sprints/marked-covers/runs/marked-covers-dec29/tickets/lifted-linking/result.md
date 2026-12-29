# Integral homology on every pulled cover

**Decision for `sparse`.** The spanning tree by itself leaves a genuine obstruction. A bounded local change in the identification of each Myers tangle ball removes it. The same output works for all pulled covers simultaneously.

Take the [variable-denominator construction](../uniform-slope/result.md) at `1d4c576db0041e4fc56123ac29362e1a2c4da77e`. The input is a connected closed oriented simplicial PL 3-manifold $M$ with $n$ tetrahedra, at most $B$ incident to a vertex, and an integer $`q\gt8`$. The [refined theorem](transfer.md) gives one closed hyperbolic $P$ and a degree-one map $`p:P\to M`$ surjective on fundamental groups, fixing the old graph up to subdivision. The output has $`O_B(n+q)`$ tetrahedra, bounded vertex stars and bounded length per old edge, with both bounds depending only on $B$. The deterministic printing time is polynomial in $n+q$, with $q$ charged by value.

**For every cover of $M$, the induced map from its pullback is an integral homology equivalence.** This includes disconnected, nonregular and infinite covers. In fact the map induces homology isomorphisms with every coefficient system pulled from $M$ and has perfect fundamental group kernel. For finite covers the induced cohomology ring maps are isomorphisms over any constant coefficient ring by universal coefficients and naturality of cup products. These comparisons commute with maps of covers by the pullback squares. The lifts on connected finite covers have degree one, so preserve evaluations on the oriented fundamental class.

## What determines the answer

Drill in the padded $`W=M\mathbin{\#}Y_q\mathbin{\#}Y_q`$ as in the parent. Two directed dual disks meet at each tetrahedral center. Interchanging outgoing successors on a spanning tree makes one contracting knot. At each remaining ball $U$ close each string separately along the corresponding trimmed disk seam and let $`\ell_U`$ be their signed linking. In any cover of $W$ let $`P_U`$ be the permutation matrix for transport across this contact relative to the tree. The [lift calculation](matrix.md) gives the linking of lifted knots with the lifts of the **downstairs preferred** parallel and the corresponding kernel on first homology.

```math
A=\sum_{U\notin R}\ell_U(P_U+P_U^{\mathsf T}-2I),
\qquad \ker H_1(f')\cong\mathrm{coker}(I+qA).
```

Here $R$ is the tree and $f'$ is the lifted replacement map to the cover of $W$. Pinching back to a cover of $M$ adds no further homology change.

* **Preservation.** [Full twists on the two incoming strands](surface.md) change $`\ell_U`$ by one in either direction. They change the identification of the ball and keep the external seams fixed. Set every $`\ell_U=0`$. This needs only finitely many bounded local templates. Recompute the provisional parallel's framing correction before installing the same uniform cap. The construction retains both the hyperbolic exterior proof and its linear cost.
* **Obstruction.** Set every $`\ell_U=-1`$ by the same procedure. Now $A$ is a connected graph Laplacian on the sheets of each connected cover. Every finite connected pullback of degree $`d\gt1`$ gains torsion of order at least $`1+dq^{d-1}`$. The null-homotopy, based action dictionary and size bounds still hold. For a double cover with $r$ transposing contacts the extra group is cyclic of order $1+4rq$.
* **Why the distinction matters.** The [cone disk test](criterion.md) shows that a neighborhood of the explicit contracting disk can carry the entire ambient fundamental group in both cases. The zero rule uses a surface with a tree of pieces, whose map lifts sheet by sheet. No hypothesis of total null-homotopy is needed. The same test gives a criterion for vanishing of all finite-cover matrices for any fixed template choices.

## Consequence for marked covers

Pullback is an exact relabeling-equivariant bijection on based actions into every $G$ for which $[G,G]$ has exponent dividing $q$, with inverse by old-edge products. For the zero rule the perfect kernel also gives descent into extensions of these targets by groups with no nontrivial perfect subgroups. The homology theorem applies to covers of $P$ induced from $M$.

Apply this to [the local sparse family](../local-loops/result.md) at `2e5b175566e938b4b69abae7ea8fb992f900951a`. With $q=30$ all five-sheet actions correspond. With $`q=\exp(A_d)`$ for the largest $`d\ge5`$ having this group exponent at most the graph order $N$, the [parent degree rule](../uniform-slope/degrees.md) gives every degree through $`d=(1+o(1))\log N`$ on one linear-size output for sufficiently large $N$. All these matched covers now have the integral comparisons above. The hyperbolic integral homology sphere keeps its pairwise disjoint short marks, simultaneous five-sheet readings, face projection and ties. The exponential formulation consequence still needs **EXTERNAL-PREPRINT S1** in the sparse input. The comparison of homology uses no formulation bound.

## Status and next test

This is an author proof candidate. The [Lean and Python checks](verification.md) cover contact algebra, local twist signs and lifted tours, including two nonregular actions. The [literature comparison](prior.md) separates known qualitative results and the present quantitative claim. Priority remains open. Independent review should audit the fixed seams under pure boundary twists, the orientation of the two mixed contributions and the lifted preferred framing in a nonregular cover. A distinct further question is whether the same bounds permit a contracting disk with a certified trivial fundamental group image for its whole regular neighborhood.
