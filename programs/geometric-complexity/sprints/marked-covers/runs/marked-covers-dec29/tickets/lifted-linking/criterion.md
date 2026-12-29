# A test for a fixed choice of tangles

The following two tests apply to the actual dual-disk construction, including arbitrary fixed identifications of the tangle balls realizing the prescribed tour.

## What the disk neighborhood sees

Use the [trimmed disks and seam circles](surface.md). Span the single circle in a tree ball by its cone to the ball center. At every other ball span each of the two circles by its own cone, using the **same image point** for their two apexes. These are maps from abstract disks. Glue as before, along the intervals specified by the incidence tree. Joining two disks along a proper boundary interval yields a disk, so the result is a singular disk with boundary $J$. There are $O(T)$ triangles from the trimmed flags and the finitely many cone models in $T$ balls.

The image of this disk contains the realization of $H$ used in the [matrix proof](matrix.md). The radial segment from a selected edge barycenter to a tetrahedral center lies in the trimmed disk until it meets the seam. The rest of it is present in the cone on that seam. This works at a non-tree ball precisely because both apexes map to its center. It follows that **every neighborhood of this disk image surjects on $`\pi_1 W`$**. With the two padding summands this group is infinite. Even the choice $`\ell_U=0`$ everywhere fails the trivial-neighborhood test for this disk.

[Baker, Boileau and Wang, Definition 2.1 and Propositions 2.3–2.4](https://rendiconti.dmi.units.it/volumi/32s1/02.pdf#page=3) require, for total null-homotopy, the existence of a disk whose regular neighborhood induces the trivial homomorphism. For such a disk the neighborhood lifts in disjoint copies. The lifted disks then give zero off-diagonal linking, and projection forces zero diagonal. Consequently the uniform $`\ell_U=-1`$ rule in any $W$ with $`\pi_1 W\ne1`$ precludes **every** such disk. Indeed the connected universal contact graph has an edge between distinct sheets, and all contributions to that off-diagonal entry are negative. For the zero rule the existence of a different disk satisfying this stronger condition is left open. The [homology comparison](transfer.md) needs only the lifted longitude calculation.

## When all finite-cover matrices vanish

Use either $`\Gamma=\pi_1 W`$ to test every cover of the padded manifold, or $`\Gamma=\pi_1 M`$ to test just those pulled back under the pinch $`g:W\to M`$. For each non-tree ball let $`h_U`$ be the element of $`\Gamma`$ given by the based loop along the tree, across the contact in its chosen direction, and back along the tree, applying $`g_*`$ in the second case. Put

```math
a=\sum_{U\notin R}\ell_U(h_U+h_U^{-1}-2\cdot 1)\in\mathbb Z[\Gamma].
```

With the root fixed, reversing the orientation of a graph edge interchanges its two group elements. A simultaneous basepath change conjugates the entire sum. On any right $`\Gamma`$-set take the matrix of each element with rows indexed by the starting sheet and columns by the ending sheet. Thus the inverse gives the transpose and $a$ gives exactly $A$ by [equation (1)](matrix.md). In particular the following are equivalent.

1. For every unordered pair $`\{h,h^{-1}\}`$ with $`h\ne1`$, the sum of $`\ell_U`$ over contacts with $`h_U`$ in the pair is zero.
2. $a=0$.
3. $A=0$ for every cover in the specified class.
4. $A=0$ for every connected finite cover in the specified class.

For the first equivalence the coefficient of $h$ is the indicated sum, doubled for a nonidentity involution. The identity coefficient follows by augmentation zero. The next two implications follow by evaluating on sheets and restricting the class. For the reverse implication, if $`a\ne0`$, take a finite quotient separating the distinct elements of its finite support. One exists by residual finiteness of compact 3-manifold groups, using the product of finitely many finite quotients separating pairs and then the image in that product. See [Friedl, Park, Petri, Raimbault and Ray, Theorem 3.1, p. 6](https://friedl.app.uni-regensburg.de/papers/covers-july24-2018.pdf#page=6), combining Hempel and geometrization. In the regular action of this quotient the row at the identity is nonzero. The associated connected finite cover supplies the test, also after pullback in the second case since $`g_*`$ is onto.

The finite quotient enters only this converse. The local rule setting each integer to zero needs no group computations or covering data. This criterion detects vanishing of the **linking matrix**. The precise first homology test for an individual finite cover is instead unimodularity of $I+qA$, by [equation (2)](matrix.md).
