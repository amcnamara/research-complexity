# Joining incompatible choices at their actual boundary

**SPREAD · candidate for reuse.** Keep the [brief](../../../../SPRINT.md) and the Lift2 comparison at `c060812c806717c8acbca153a2de1d39121b3dfc`. Freeze the labelled ordered split graph, request order, matching and all constants before circuits. At $P=16v$ raw ports let $U$ be the upward closure of coherent binary edge assignments and $V$ the downward closure of words covered by common binary two-entry tables with the first-core singleton charge. Require zero error on both closures and allow arbitrary gap answers. Count physical binary AND and OR and unary NOT once, including input complements. Inputs, constants, fan-out, wires and depth are free. Circuits are nonuniform. Write $`\ell=\log_2 P`$, $`L=\log_2\ell`$.

The [larger-system test](../l3-moving-schedules/envelope.md) at `2139d0d6124d90480ecb0406e0071046c1f85062` needs a common relaxation that **forces** the permission values. Here the common system may free every one of them. The following construction instead keeps a small set of projected possibilities and imposes all the actual local choices jointly. It needs no report of which extension or which number of extensions is active.

## Fixed part and arbitrary lists

In one prescribed piece, use all vertex stars. In either of two modes impose internal agreement, with crossing incidences free or pinned zero. Write $M$ for the linear map recording XOR discrepancies across internal edges, with individual boundary coordinates appended in pinned mode. Thus agreement in the chosen mode means $Mx=0$ on a vector of stars $x$.

Partition the vertices in advance.

* At a vertex of the fixed part prescribe a binary space of local differences. Require that the enabled tuples form exactly one of its cosets.
* Divide all other vertices into blocks $i$, each of size at most $s$. Compute the enabled assignments in a block, including agreement on edges internal to that block. The lists can be **arbitrary**. There is one predetermined space $D_i$ of differences on the block. Require only that the assignment list be nonempty and **contained** in one coset of $D_i$.

For a completely unrestricted block take its full space. A smaller space can reduce the price. No condition requires a coherent row at this stage. At a fixed vertex test whether some full coset is present by OR of ANDs. At each block require some assignment present, with one AND per assignment. Conjoin these positive tests into $a$. At either kind of location, flag seeing two different cosets by testing pairs of present cosets, or by counting the coset-hit flags to two. OR the results into $b$. Compute the hit flags by grouping the assignment tests, costing $`O(P(s+1)2^{4s})`$ binary gates overall, with a constant local cost on the fixed part.

At $a=1,b=0$ the local requirements hold. A hit is then one-hot at each location, and OR over the other hits supplies its opposite. Choose one reference representative per coset, which need not be enabled in a block. This determines a vector $r$ with both signs in positive gates. Every subsequent claim about the unsigned implementation of Boolean operations on paired signs is conditional on this event. The gates themselves are positive on the full cube.

## A width measure and a physical bound

Let $D_0$ be the direct sum of differences at fixed vertices, zero elsewhere. Let $\pi$ be quotient by $MD_0$. Extend each $D_i$ by zero and write

```math
 B_i=\pi MD_i,\qquad B_S=\sum_{i\in S}B_i,\qquad z=\pi Mr .
```

For a block assignment $x_i$ admitted by the raw flags take $u_i=\pi M(x_i+r_i)$, with block arguments extended by zero. A full solution exists in this mode exactly when the $x_i$ can be selected with $`\sum_i u_i=z`$. Indeed then $`Mr+\sum_i M(x_i+r_i)`$ is the image of an allowed fixed-part difference, and the converse follows by applying $\pi$. This uses that every fixed-part coset is complete.

Fix a binary tree on the blocks. Its width $w$ is the maximum of

```math
 \dim(B_S\cap B_{\bar S})
 \qquad (1)
```

over descendant leaf sets $S$. A different tree is allowed for each mode. Use the larger width. The two exact feasibility bits $J_f,J_0$ for free and pinned mode on the guarded slice, together with $a,b$, can be computed positively within

```math
 O\left(P^2+P(s+1)2^{4s}+P2^{8s}+P2^{2w}\right). \qquad (2)
```

In particular $`s\le\ell/8`$ and $`w\le\ell/2`$ suffice for quadratic size eventually. Any fixed block size qualifies. Space dimensions, routing and all the linear maps and tables below are fixed at circuit construction. There are no additional inputs.

Test $`z\in B_{\rm all}`$ by a fixed linear map. If true, take one fixed linear section yielding $d_i\in B_i$ with sum $z$, and choose lifts in $D_i$. Extend the section linearly to the whole target space and gate the answer with the membership test. The lifts have $O(P)$ bits in total. Their calculation and membership cost $O(P^2)$ by a matrix applied to the reference bits with both signs. XOR on paired bits has constant binary-gate cost. This also deals with zero blocks, by testing membership in the zero space.

At a node with set $S$, report attainable values of the shifted sum of $u_i+d_i$ inside (1). At a leaf route each present assignment to the state given by its shift, when that state is retained. Concretely use a table on the **combined** shift $r_i$ plus the chosen lift of $d_i$ on the block and the candidate assignment, at most $`2^{8s}`$ entries per block. All exact patterns of the shift can be shared by building prefix indicators. Each table entry is gated by the assignment's positive presence bit. At an internal node form all pairs of child states, AND their indicators, and OR into their sum when retained. Return state zero at the root.

Trimming is exact. If the parent sum belongs to the image of the complementary blocks, each child's sum lies in the sum of that complementary image and the sibling image. Thus both necessary child states are retained. Conversely child witnesses concern disjoint blocks and join by addition. This proves (2) by counting at most $`2^{2w}`$ pairs per internal node. It also proves correctness on all guarded inputs, including partial lists, without assuming a promised sign. In particular $J_0$ implies $J_f$ there.

## Use in the sweeps and residual

Use $`b\lor(a\land J_f)`$ as one positive flag. Suppose all the trial words pass the guards, a true moving upper has a pinned local row, the selected deletion has no free-boundary row, and every fixed trial has a pinned row even after deletion. Then the flag detects every moving deletion and is one throughout every fixed sweep. The same guard and positive gates can be used for a signed, globally safe rejection. Recover the signs of the three flags and require

```math
 \neg a\lor b\lor J_f . \qquad (3)
```

A global raw row restricts to a local free-boundary row. Thus (3) keeps **every** member of $U$, regardless of the layout, including those on which a guard fails. This is why a detector computed only on a fixed list of valid extension matrices is unnecessary.

For $`O(P/\ell)`$ proposals satisfying the quadratic regime, add their three bits to the unary thresholds of the reviewed weight quotient. Sum the bits, recover their signs by the omitted-count construction and AND all passes with $F_+$ in the [reviewed pair](../l3-review-projections/review.md) at `e19221cea2f5b9a84a12e56f9555f32cd008740c`. At known sum $y$ the omitted count reaches $y$ precisely for a zero bit. The count, all omitted tables and routing together cost $O(P^3)$ positive gates. One balanced selector buys the exact sum indicators with $`\ell-L+O(1)`$ NOTs. Total physical cost including the original pair is $`O(P^{7/2})`$. The [earlier guard argument](../l3-moving-schedules/filter.md) then applies to the reduced residual with this new pass. This does not certify positives just from (3).

## Provenance and checks

The intersection calculation is an instance of classical tree realizations. See [Kashyap, *On Minimal Tree Realizations of Linear Codes*, v1, November 9, 2007, equations (4)–(5)](https://arxiv.org/pdf/0711.1383v1#page=6). Indeed for the kernel of the sum map on the block differences, the kernel dimension minus the two dimensions supported separately on the cut sides is the sum of the two image dimensions minus the joint image dimension. An earlier [path calculation](https://github.com/amcnamara/research-complexity/blob/083068f9fa2307ea50a4bae2ad4bae87c8a02570/branches/summing-the-first-edge-on-an-affine-syndrome-trellis.md) also used the span intersection. Here the raw lists are physical ports. The charge includes guards, shift data and joint positive computation for all choices. The linear algebra above gives a direct proof. No general novelty for tree states is claimed.

[Join.lean](Join.lean) checks the trimming equivalence in an additive commutative group, shift identity and guard. [projection.py](projection.py) compares every sublist and target in four small binary systems, covering 77,824 cases, removing 78,952 inaccessible partial states and checking 16 local guards. The rank calculation, physical construction and prices are hand arguments.
