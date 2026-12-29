# A chosen edge loop controls the extra homology

**Decision for `sparse`.** Yes for the uniform based-action dictionary. One prescribed nonzero contact suffices. The stronger extension guarantee specific to the zero-linking rule has an obstruction.

Let $M$ be a connected closed oriented simplicial PL 3-manifold with $n$ tetrahedra and vertex star bound $B$. Choose a simple edge loop $L$ and an integer $`q\gt8`$. The [construction](selection.md) gives one closed hyperbolic $P$ with a degree-one map $`p:P\to M`$ surjective on fundamental groups and fixing the original graph up to subdivision. For **every finite cover** $`M'\to M`$ let $P'$ be its pullback and $`P_L`$ its sheet permutation matrix along $L$. Then

```math
H_1(P';\mathbb Z)\simeq H_1(M';\mathbb Z)\oplus
\mathrm{coker}\bigl(I+q(2I-P_L-P_L^{\mathsf T})\bigr).
```

The induced map is projection. This works without any regularity assumption. The output uses $`O_B(n+q)`$ tetrahedra with vertex stars and subdivision of each old edge bounded solely in terms of $B$. Printing time is deterministic polynomial in $n+q$. The designated loop affects the choice of manifold. No action, covering data or score is needed. Pullback gives the exact bijection on based homomorphisms into every group $G$ with $[G,G]$ of exponent dividing $q$, preserving simultaneous old evaluations, images and relabelings with efficient inverse on given actions.

## Why the prescribed contact exists

The [parent calculation](../lifted-linking/matrix.md) at `21c26e61f65d1b2c364d557607267a3864726192` evaluates a contact outside the splicing tree by its fundamental loop. The [routing lemma](routing.md) exhibits the whole old graph as a minor of this particular contact graph, respecting its map to the manifold. The two existing barycentric subdivisions suffice. Each old vertex gets a disjoint tree, each old edge an eight-step connection. Distinct flag types separate these two jobs.

Keep every edge of $L$ except one in an old spanning tree. Expand that tree in the contact graph, retaining all but one step on the connection for the omitted edge. The resulting fundamental cycle is simple and maps to the required loop. The old graph stays away from the drilling and its tube. Give that contact mixed closure linking $-1$, all other non-tree contacts zero, and recompute the preferred framing. Linking $+1$ gives the opposite matrix sign instead.

## Simultaneous selection and limits

For disjoint simple loops, retain their complementary paths in **one rooted tree**. Use the tree stems to the loops, allowing individual inversions and a simultaneous conjugation. The same choice works for any subset of fundamental cycles of one tree. For bounded integral weights $`w_j`$ the added group is

```math
\mathrm{coker}\left(I+q\sum_j w_j(2I-P_j-P_j^{\mathsf T})\right).
```

The [three-sheet example](selection.md) shows why independent changes of basing can alter the answer. The [action comparison](actions.md) proves descent also for finite solvable extension kernels supported on primes dividing $q$. The double cover of $`S^1\times S^2`$ shows that retaining **all** solvable extensions as in the zero rule is impossible in general.

## What the measurement distinguishes

* For a single positive selection and known sheet count, [the order of the extra torsion](cycles.md) determines the entire permutation cycle type. This uses Voutier's primitive divisor criterion and separate small-index checks.
* For [the sparse family](sparse.md) the common stems can all be chosen inside the region centralizing the shared fiber. One choice determined by the graph makes the added group trivial exactly on the stable-set face of the five-sheet responses. The original disjoint short marks and linear size survive. The ordinary formulation implication still requires **EXTERNAL-PREPRINT S1**.

## Evidence and next decision

[selector.py](selector.py) prints the splicing tree and reserved contacts from a triangulation and old tree. [Verification](verification.md) records the Lean statements, 14 direct lifted traces and exact determinant tests. These checks leave the topology and full triangulation proof for independent review. The [comparison with Garoufalidis and Levine](prior.md) distinguishes unrestricted realization from realizing the specified paths at bounded cost. This is an author proof candidate with priority open.

The first review should check the flag identifications, agreement of all root tracks through padding, and the nonregular common-basing example. A distinct further question is whether arbitrary specified stems with bounded local overlap can be carried simultaneously at linear cost without the common-tree hypothesis.
