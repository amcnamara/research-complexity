# One torsion reading of the sparse marks

The [local-loops construction](../local-loops/routing.md) at `2e5b175566e938b4b69abae7ea8fb992f900951a` supplies a graph $G$, an integral homology sphere $M$ and pairwise disjoint short edge loops. On every transitive five-sheet action its readings are the bits $`x_v`$ and $`x_v\oplus x_w`$ for $`vw\in E(G)`$, and every bit vector occurs. Fix bounded integer coefficients $`a_v,b_{vw}`$ and put

```math
h(x)=\sum_v a_v x_v+\sum_{vw\in E(G)}b_{vw}(x_v\oplus x_w).
```

**Consequence.** There is a choice in the [simultaneous construction](selection.md) with $q=30$ for which every corresponding connected five-sheet cover gains exactly

```math
\left(\mathbb Z/|1+4qh(x)|\mathbb Z\right)^2
```

in integral first homology. The order of this summand determines the signed integer $h(x)$. The manifold depends on the selected coefficients, and one choice works for all actions. The original simultaneous marked dictionary remains available on that same manifold, including for other scores.

## The required common tree exists here

Let $C$ be the old central product $`F\times S^1`$ with its tree ball replaced by the simply connected routing piece, including the boundary tori but excluding the interiors of the caps and final filling. It is a connected subcomplex in the compatible block triangulation. The sphere gluing identifies its fundamental group with that of the original product. Both singleton and pair loops lie in $C$. Choose a root in $C$, remove one edge per marked loop and extend the complementary paths to a spanning tree of $`C^{(1)}`$ first. Extend this tree to the full graph afterwards. All the paths used to base the selected loops remain in $C$.

In the source proof the common fiber $m$ is central in $`\pi_1 C`$. Its image in each transitive five-sheet action is a double transposition. Each cap boundary longitude has image either $1$ or this same $m$, writing $m$ also for the permutation. The two routing paths of a pair can be replaced by paths on the sphere inside $C$ for the group calculation, since the inserted piece is simply connected. Consequently the based pair has image the product of its two boundary images with one inverted. Any change of access path **in** $C$ conjugates by an element centralizing $m$. Thus the new tree sees precisely $1$ for each zero reading and the very same $m$ for each unit reading. It would be insufficient to know only that all active permutations have cycle type $(2,2,1)$.

## The matrix and the face

Give each selected chord the coefficient of its marked loop. Because $`\Delta(I)=0`$, the joint matrix $A$ is $`h(x)\Delta(P_m)`$. The fixed sheet contributes an identity entry to $I+qA$. Each transposition contributes the block

```math
\begin{pmatrix}1+k&-k\\[0pt]-k&1+k\end{pmatrix},
\qquad k=2qh(x).
```

Add column two to column one, subtract row one from row two, then add $k$ times the updated column one to column two. This gives diagonal entries $1,1+2k$. The two transpositions give the claimed group. Equality of two resulting orders means the signed factors $1+4qh$ are equal up to sign. They are all one modulo four, excluding opposite signs.

For one fixed choice depending only on $G$, take $`a_v=\deg_G(v)`$ and $`b_{vw}=-1`$. Then

```math
h(x)=\sum_{vw\in E(G)}(x_v+x_w-(x_v\oplus x_w))
=2\sum_{vw\in E(G)}x_v x_w.
```

There is no extra homology precisely on the independent supports. Equivalently the lifted map on first homology is an isomorphism exactly for the responses on the [stable-set face](../local-loops/family.md). The comparison concerns the kernel, or the ratio of torsion orders to those of the corresponding source covers. We do not assume the source covers are homology spheres.

For the specified bounded-degree family of order $N$ this single face test preserves the $`\Theta(N)`$ size, bounded stars and disjoint simple marks of bounded length on a closed hyperbolic integral homology sphere. The finite weight alphabet is bounded by the degree bound. The earlier formulation consequence still depends on **EXTERNAL-PREPRINT S1**. The homology computation is independent of that lower bound and supplies no method to find a cover.
