# The full incidence pattern at the counting cost

**Structural control.** On the unit slice of [the contact cone](contact.md) consider the **entire** face lattice, keeping the labels of the weight-box facets and of all tight cuts at every selector. It has a realization with $O(D\log D)$ lift inequalities. Even the linear relations among all comparison forms simultaneously tight at any one price can be retained by a change of coordinates at that contact. This applies to any positive independent box. The changes of coordinates cannot be one common linear map. Thus the result concerns an incidence argument. It supplies no cheap numerical formulation of the original independent box.

## Product of face lattices

Let $B$ be the box at unit scale and let $Z(X)$ be the polytope of endpoint totals for one selector. It is the sum of the segments $`X_{aj}[e_a,e_j]`$. Maximizing a price on the labels fixes the end of an edge with unequal prices and permits the whole segment at a tie. Because all weights are strictly positive, the fan and all face labels are independent of $X$. To check inclusion of two such faces, take any permitted assignment in the first. The resulting point maximizes the second price only when **each individual** choice maximizes it. Thus inclusion is exactly componentwise inclusion of the permitted edge faces.

Consider any linear objective on $X$ and all totals. For fixed $X$, the selector optima are independent and their values are linear in $X$, by the edge description. Maximizing the resulting linear expression on $B$ picks a face of $B$. Conversely every specified box face and tuple of selector faces is realized by choosing the coefficient objective on $X$ to subtract the contributions of those selector prices and then expose the desired box face. Hence the nonempty faces, with inclusions and all their labels, are those of

```math
 B\times Z(\mathbf1)^t.                                                \qquad (13)
```

Empty faces are identified as well. This preserves all tied-cut incidences because tightness at $S$ is the face minimizing the sum of totals on $S$. In particular the same statements apply to all flags, not only saturated flags through a prescribed deepest intersection.

The [three permutation relations](../dense-mixtures/uniform.md) at `663628d156324a360a8616f0441af114a80999f9` give (13) a lift of size $O(pq+tm\log(2m))$. For clarity, sort the two parts of totals using increasing witnesses $u,v$ and membership of each original part in the corresponding permutation hull. Then require the concatenation of $u+(0,\ldots,p-1)$ and $v+(0,\ldots,q-1)$ to lie in the permutation hull of $(0,\ldots,m-1)$. Necessity follows by adding complete internal graphs after sorting. Sufficiency follows by taking the first $k,l$ coordinates of the parts to get lower bound $kl$ after subtracting the two internal sums, and the total must be $pq$. Permuting and mixing within each part preserves the arbitrary subset bounds. These suffice by (1). Each relation uses a sorting network as in [Goemans, Theorem 3](https://math.mit.edu/%7Egoemans/PAPERS/permutahedron.pdf#page=4). With the sorted output variable, each reverse comparator gives a convex combination of its outputs and their reversal. Forward sorting handles every permutation and convexity gives their hull.

This yields one common incidence realization even if an argument records the row sets tight on **whole preimages** and demands consistency under inclusion. Equivalently, for non-incidence rectangle covers compare [Fiorini, Kaibel, Pashkovich and Theis v2, Theorem 2.12](https://arxiv.org/pdf/1111.0444v2#page=10), which identifies the minimum Boolean-lattice embedding size with the rectangle covering number. One can also use the normalized polar of the homogenized product, as in [the compatible control](compatible.md), to realize the bends in that realization with one patch per contact. Bare incidence or counting flags cannot force a larger cost. This comparison does not preserve oriented displacement data between incompatible contacts.

## Exact linear information inside each simultaneous contact

Keep the weight coordinates in the product model, but use the homogeneous totals $b'_i(V)=pq\lambda$. Write $`L^0_{i,S}=b'_i(S)-\lambda|E(S)|`$. Fix any contact. Choose a refining total order tuple $A$ by taking one vertex in each assigned face at fixed weights. On the **whole price space** define the invertible shear between the two balance spaces by

```math
 b'_i=b_i-b_i^A(X)+\lambda b_i^A(\mathbf1),\qquad
 X'=X,\quad\lambda'=\lambda .                                         \qquad (14)
```

For every ideal of the tuple, (9) says that $`L^0_{i,S}`$ pulls back to $`L_{i,S}`$ exactly. This includes all cuts simultaneously tight at the chosen contact and every comparison tight anywhere along a coarsening flag through it. Box forms are unchanged. Thus all relations, signs, ranks and relative scalings of **those forms** survive together. The inverse changes can depend on the deepest contact. This statement does not identify all the numerical slack entries at a price.

The failure to glue these changes already has size $pq-1$. In the independent model the linear span of all cut forms has dimension $t(m-1)+pq$. In the product model its dimension is $t(m-1)+1$. Indeed

```math
 L_{i,\{a\}}+L_{i,\{j\}}-L_{i,\{a,j\}}=X_{aj},                         \qquad (15)
```

while on the product side each right side is the same scale $\lambda$. The singleton forms give all totals subject to the balance equations. All the displayed cuts have connected shores for $p,q\ge2$. The three nonzero forms on the left cannot be simultaneously tight, since the right side is positive at unit scale. No common invertible linear change can bridge the dimension difference, even allowing separate nonzero rescalings of the forms.

For fixed relative contrast one obtains a numerical contrast even for **ordinary** extension complexity of the unit slice, conditional only on the parent author argument [equation (20)](../dense-mixtures/contrast.md). A lift of that slice with $b$ inequalities gives width at most $b+1$ for the zero-addition table. Pick a preimage for each price. Each tested word defines a valid affine loss on the slice, hence a nonnegative combination of lifted slacks and a nonnegative constant. Thus the independent slice requires $\Omega(n^3/\log^3 n)$ inequalities on balanced sizes by that argument. The cheaper realization (13) has the same face lattice. This last lower comparison is unnecessary for (13)–(15) and does not transfer to arbitrary additions.
