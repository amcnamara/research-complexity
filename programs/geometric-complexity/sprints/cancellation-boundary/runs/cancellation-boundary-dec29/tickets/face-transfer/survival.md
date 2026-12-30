# A common addition that survives every restriction to a fixed selector

**What changes under face restriction.** [CANCEL's polygon comparison](../deep-summand/depth.md) at `bb5e533ce46c6439ec5c783fd82d2e5d04d83891` supplies the rational lift, finite-error depth bound with convex additions, matching counterexample and attaining network. A single copy can disappear on an exposed face. Here one polynomial-size addition works simultaneously for **all** choices of exposing scores with a prescribed final coordinate selector and logarithmic loss of bits. It can even be full dimensional and Minkowski indecomposable before restriction.

## Statement

Start with $`P=C_n`$ in $`D=n+\binom n2`$ coordinates. Alternatively take the $D$-coordinate [mixed hull](paths.md) with one fixed path copy of $`C_n`$ and begin the restrictions by exposing that copy and selecting its correlation coordinates. Keep a prescribed set of $`m=n-k\ge3`$ correlation bits and all pairs on them. Write $`\Pi`$ for the resulting coordinate selector from the starting space, including the path selector when applicable.

Take any finite sequence of maximizing faces and linear projections with composite linear map $`\Pi`$ that leaves exactly $`C_m`$ on the target. All faces include all ties. Projections and exposing normals can depend on the addition. Apply the same operations in order to each term of a common pair. For every integer $`p\ge1`$ there exists a **single** rational polytope $T$ in the starting space, chosen before the sequence, with a lift of at most

```math
2(D-1)+(2p+2)2^{3k}+2
```

inequalities. For every such sequence, let $`T'`$ be its result on $T$. For any additional polytope $S$ in the final space, computing $`h_{T'+S}`$ even to unit absolute error on the integer box of radius $`6\cdot2^p`$ requires

```math
1+2^{p-1}\le L\prod_{i=1}^d(1+B_i).
```

Here the model is the signed affine and finite maximum DAG of [the real-input theorem](projected.md), with physical slot-pair counts $`B_i`$ at depth $i$, even allowing a free final maximum over $L$ outputs. For $`p=n`$, polynomial $`L,\sum_iB_i`$ force $`d=\Omega(n/\log n)`$. With $`k=O(\log n)`$ the lift has polynomial size and polynomial binary length. This tests the support of an **exactly restricted polytope**. No inference about restricting a network with error is used.

## One addition for all completions

Choose three retained singles in order, with ambient coordinate indices $`a,b,c`$. For a binary word use its correlation generator, or its unique path completion in the mixed case. For each of the three retained patterns $`0,e_b,e_c`$ form the list of its $`2^k`$ generators obtained by varying the other $k$ bits. All unmentioned retained bits are zero. For each triple $`q_0,q_b,q_c`$ from the respective lists include the image

```math
H(q_0,q_b,q_c)=
\left\{s(q_b-q_0)+t(q_c-q_0):(s,t)\in P_p\right\},\qquad
P_p=\mathrm{conv}\{(i,i^2):0\le i\le 2^p,\ i\in\mathbb Z\}.
```

Every copy contains zero and is contained in the hyperplane $`z_a=0`$. Sum them, add the box given by $`z_a=0`$ and $`|z_j|\le2`$ elsewhere, and call this base $K$. Set

```math
T=\mathrm{conv}(K\cup\{e_a\}).
```

The sum uses independent lifted variables with one output equation per coordinate. Each polygon uses CANCEL's $`2p+2`$ inequalities from the [cyclic polygon lift, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). To make the pyramid, multiply all base right sides and constant terms by $`\lambda\in[0,1]`$ and add $`(1-\lambda)e_a`$ to the scaled output. At zero the scaled bounded factors have only zero recession output. This proves the price. The maps use differences of binary columns. Using equations for the polygon doublings, the number of entries is $`O((D+p)2^{3k})`$ with constant-size coefficients and $`O(k+\log(D+p))`$ bits per index. The lists can be printed directly from the fixed selector and the [path inverse](paths.md). This constructs only the added control.

The box gives full dimension in the base hyperplane. Hence $T$ is a full-dimensional pyramid, indecomposable by [Wang and Yost, Theorem 2(i)](https://doi.org/10.1515/advgeom-2026-0006). In this convention any Minkowski factor is a translate of a nonnegative multiple of $T$. Indeed, in a sum each vertex has a unique summand decomposition. Across an edge the first summand's displacement is a fraction of that edge. On a triangular face all three fractions agree by vector closure. Each base edge and its two apex edges give such a triangle. Connectivity of the base graph equates all fractions, proving the assertion. This does not say that a factor cannot be removed when the **whole** pyramid is common to two sides.

## Why some polygon survives

Pull each face score back by all preceding projections to the original coordinates. The terminal generators on the target come from starting generators maximizing these scores successively, in order. This follows by induction since a maximizing face of a finite hull keeps exactly the maximizing generators and projection takes a hull to the hull of the images. Each terminal correlation vertex therefore has at least one surviving preimage. In the mixed case the first restriction puts all surviving generators on the chosen path copy.

Choose surviving preimages $`q_0,q_b,q_c`$ as above, and one more $`q_a`$ over $`e_a`$. No consistent choice across sequences is needed. Every pulled score $w$ annihilates the differences among these four points. Thus it vanishes on the entire designated polygon. Also $`(q_a-q_0)_a=1`$ and each other coordinate difference has magnitude at most one. Consequently

```math
w_a\le \sum_{j\ne a}|w_j|\lt 2\sum_{j\ne a}|w_j|
\qquad (w\ne0).
```

The last sum before doubling cannot vanish for such $w$. The first nonzero pulled score removes the apex, since the box alone supplies the rightmost value and all polygons contain zero. From that step on, maximizing over the base sum restricts every factor independently. The designated polygon stays whole at every step and projects to $`P_p`$ on singles $`b,c`$ with all other entries zero. This uses equality of faces of a sum before projection, with no unique decomposition assumption on base points.

If every pulled score is zero, test the final support at prices $`6j,-3`$ on $`b,c`$, zero elsewhere, for integral $`0\le j\le2^p`$. There the box strictly beats the apex as well. In both cases the values along this line are $`3j^2`$ from the designated polygon plus a convex function of $j$ from the remaining fixed factors and $S$. Apply [CANCEL's interval count and strict second differences, equations (1)–(2)](../deep-summand/depth.md#accounting-for-one-network). This proves the claim including zero scores and ties.

## Limits and replay

* In any given common pair, adding $T$ to both sides adds its lift cost per side and leaves the difference unchanged. After any allowed sequence, both supplied supports have the bound. The construction applies to the supervisor's weighted registers for a fixed set of discarded bits, even if weights are chosen after seeing $T$. When zero has the all-zero completion throughout, fixing just $`q_0`$ reduces the number of polygon factors to $`2^{2k}`$.
* For a polynomial menu of selectors take the sum of their additions. Each test keeps its own guarantee because every other restricted term supplies a convex addition. Indecomposability is asserted only for a single pyramid. The argument gives no polynomial price for arbitrary discarded sets of logarithmic size, a superlogarithmic total loss, or an unrestricted change of coordinates.
* A method that first chooses a short restriction to this fixed selector and then assumes shallow support for every small lift fails. Choosing a different pair or removing the common addition is still possible. The construction gives no small positive lift for correlation. It also leaves [the codimension conclusion](rank.md) intact.

Run `python3 -B survival.py` here. The [check](survival.py) ranges over all ternary exposing scores on the ten coordinates of $`C_4`$, retaining the 67 with full indicated three-bit image. It also tests 13 five-bit chains including register scores and successive equalities, and three mixed chains with the actual path normal. It verifies 186 surviving triples and 581 strict second differences on the resulting projections. These are finite checks of the face argument. The general statement is author evidence.
