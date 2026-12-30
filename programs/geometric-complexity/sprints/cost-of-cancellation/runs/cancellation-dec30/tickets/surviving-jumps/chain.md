# A minimum signed circuit can be forced to reuse a long chain

WALL · Candidate for [signed](../../../../../../OBLIGATIONS.md) · author proof

A proposed charge assigns a path of physical maxima to a restriction on which the scalar answer still changes slope. Here is a control where even **every size minimizer** must use the same long path across exponentially many restrictions. Every comparison on the path has a visible scalar jump, with a different normal for each restriction. The observation is a scalar sum of running maxima. The claim concerns computation from all its real prices, with no prescribed intermediate outputs.

## Statement

Let $r\ge 2$ be even and $L\ge 1$. With $w\in\mathbb R^r$, $z\in\mathbb R$ and $y\in\mathbb R^L$, set

```math
q=\sum_i\max(0,w_i),\qquad g=\max(q,z),\qquad
M_0=g,\qquad M_j=\max(M_{j-1},y_j),\qquad
F_k=\sum_{j=0}^k M_j . \qquad (1)
```

Allow arbitrary signed real affine operations including biases, skips, unrestricted depth and fan-out. Count a binary maximum once, even if its result enters with both signs.

1. The minimum for exact $F_L$ is $d=r+1+L$. In **any** minimizing graph, in **any** topological order of its maxima, the last $L$ comparisons have input differences equal, as functions, to nonzero constant multiples of $y_j-M_{j-1}$ in increasing order of $j$. They form a path, allowing intervening affine operations.
2. For each $A\subseteq [r]$ of size $m=r/2$, take $w_i=1$ on $A$ and $-1$ elsewhere, $z=y_1=\cdots=y_L=m$. In every neighborhood of this price, each of those $L$ gates is the unique switching maximum on an open piece of a true output wall. Its scalar gradient jump, oriented toward increasing $y_j$, is
   $`(L-j+1)(e_{y_j}-\sum_{i\in A}e_{w_i})`$. All these directions are pairwise nonparallel across both indices.
3. The directional function at each center separately needs $L+1$ maxima, with depth at least $L+1$ at that minimum. For at least half the centers, **the same preceding physical maximum** joins the path in any global minimizer. For these centers the preceding gate also carries a jump with distinct normal. Which half may depend on the graph. There is a minimizing signed realization with this property at all centers and with opposite active paths from this gate.

These are exact values and true ties. For bounded absolute error on all real inputs, scaling each ray to infinity and dividing by the scale drops all biases by induction. This gives the size lower bound and conclusions about the resulting homogeneous graph. It does not locate ties in the original approximate graph.

## A two-value test for the last comparison

Write a binary maximum as its second slot plus the positive part of the slot difference. Substitute affine operations without copying any positive part. In topological order the signals and output have the form

```math
s_i=a_i\cdot x+b_i+\sum_{j\lt i}B_{ij}u_j,\qquad
u_i=\max(0,s_i),\qquad
f=c\cdot x+b+\sum_i d_i u_i . \qquad (2)
```

Each $s_i$ is the original slot difference up to orientation. Every output gradient on an open affine cell lies in $`c+\mathrm{span}\{a_i\}`$. This follows by forward substitution, also when a comparison vanishes on an open set. Thus the affine dimension of the gradients lower-bounds the number of maxima.

When that dimension equals the input dimension and gate count, the $a_i$ are a basis. In any fixed choice of slots, gradients of the $s_i$ are obtained by a unit triangular change of these rows. In particular no comparison is identically tied on an open set, and simultaneous ties of two distinct gates lie in a finite union of affine sets of codimension at least two. This argument uses all formal slot choices, even infeasible ones, to cover the ties.

Take a nonzero vector $v$ annihilating all rows except the last. Along each line parallel to $v$ all signals before the last are constant. The final gradient read on $v$ therefore has at most two values, $c\cdot v$ and $c\cdot v+d_{\rm last}a_{\rm last}\cdot v$. Full dimension forces both. Consequently **any pair of parallel gradient differences of unequal positive lengths must be annihilated by $v$**. All nonzero differences between two levels have the same absolute value. This step is formalized in [Cuts.lean](Cuts.lean) for lengths $t+1,t$.

## Peeling the ordered comparisons

The argument works with $g$ replaced by any support function on $p$ prices with full affine gradient dimension $p$ and an exact graph of $p$ maxima. For (1), the gradients of $g$ are the cube vectors $(\mathbf1_A,0)$ for all subsets, and the apex $(0,1)$. These span affinely and the printed computation uses $p=r+1$ maxima.

Fix $k\ge1$. For each base gradient $P$, strict choices realize these gradients of $F_k$ (base prices first, remaining entries in the $y$ coordinates).

```math
((k+1)P,0),\qquad (kP,e_k),\qquad
(jP,(k-j+1)e_j),\qquad
(jP,(k-j)e_j+e_k)\quad(1\le j\lt k).
```

Set all new prices low, or raise only $y_k$ above the base, or raise $y_j$ above the base with $y_k$ either low or still higher. The first group spans the base directions in differences. Modulo those directions the others span all $k$ remaining coordinates. This proves the size lower bound $p+k$, attained by (1).

In a minimizer, differences within the first group and within the second group give every base difference at lengths scaled by $k+1$ and $k$. Thus the last test vector $v$ has zero base component. For each $j\lt k$, compare the third group to the first and the fourth to the second at the same $P$. After dropping the base component the differences read $(k-j+1)v_j$ and $(k-j)v_j$. Again the two levels force $v_j=0$. Hence $v$ is parallel to the last coordinate.

All earlier signals are independent of $y_k$. Along that price line the true output is $F_{k-1}+\max(M_{k-1},y_k)$, with a unique kink at $M_{k-1}$. The last difference is affine in $y_k$ with fixed nonzero slope. Its root must be exactly this kink on **every** line. Orient it with positive slope if necessary. The one-dimensional assertion is checked in `threshold`. Freeze the last gate to its branch for sufficiently large $y_k$ on each line. It is the same branch on all lines by the fixed slope. The resulting expression equals $F_{k-1}+y_k$ on a half-line for each choice of the remaining prices. Being affine in $y_k$, it agrees on the whole line. Set $y_k=0$ to obtain a minimum graph for $F_{k-1}$ with all preceding differences unchanged. Iterate.

The comparison at $j+1$ depends on $M_j$ and has a kink as $y_j$ crosses $M_{j-1}$. Before comparison $j$ every signal is independent of $y_j$ by peeling. Thus a nonzero dependence on the result of comparison $j$ is necessary. Consecutive comparisons are connected in the original graph since eliminating affine operations cannot invent a dependency without a path. This proves part 1.

## Jumps and the preceding gate

Near a center, write $W_A=\sum_{i\in A} w_i$. For the wall of gate $j$, keep $z$ and every $y_i$ other than $y_j$ just below $W_A$ and cross $y_j=W_A$. Locally $F_L=jW_A+(L-j+1)\max(W_A,y_j)$. The displayed jump follows. Other simultaneous ties can be avoided on this wall by the triangular basis argument. This is a charge in the final scalar even if the preceding graph had extra subdivisions.

In directional prices the local answer is (1) with $g$ replaced by $\max(\sum_{i\in A}\dot w_i,\dot z)$. Indeed every term of the sum is tied between precisely the indicated alternatives and its prefix of $y$ prices. Subtract the common affine term $(L+1)\dot z$ and use independent inputs $\sum_{i\in A}\dot w_i-\dot z$ and $\dot y_j-\dot z$. This has a linear section because $A$ is nonempty. The base is now a single positive part. Peeling forces all $L$ subsequent comparisons, with the first dependent on that positive part. Substitution of the section can only decrease size and depth. This proves the local minimum and depth assertions.

In the remaining minimum graph for $g$ apply the last test once more. An affine reading of the cube at two levels is constant or depends on just one bit. Two nonzero coordinate differences would each have to be a full level spacing in absolute value. Equal signs fail on their sum and opposite signs already give three levels with the origin. Thus the apex is separated from all cube vertices or from one coordinate half. At least half the balanced sets occur on the other side from the apex, by complementation. For each such $A$ the last base gate must switch at $z=W_A$ with the specified signs on $w$, since the two gradients have different readings on the test vector. At generic points here no other base gate ties. Taking all $y_j$ slightly lower shows the output jump $(L+1)(e_z-\sum_{i\in A} e_{w_i})$. The comparison with $y_1$ must depend on this base gate because its own slot difference has that base kink while all earlier gates are locally affine there.

The half bound is sharp for that position in a chosen order. Compute $q'$ omitting one coordinate $i$, then take $\max(q',z)$ followed by $\max(\max(q',z),q'+w_i)$. This equals $g$ and costs $r+1$ maxima. On the indicated base walls with $i\notin A$, the last comparison is strict.

## Reconvergence and limits

Use the printed $g$ in (1). Compute $M_1=g+\max(0,y_1-g)$, then the remaining running maxima, and sum. At a base wall with $y_1$ slightly above $g$ and all other new prices below $g$, the active paths from the **same** $g$ contribute $L+1$ and $-L$ after collecting the later copies. Their sum is one. The output is locally $g+L y_1$ and the kink survives. In contrast, returning only $M_L$ kills this kink there. This tests the failure of counting every tied or visited gate. The signs are a feature of this realization. The forced comparison differences and the scalar jumps survive redesign at minimum size.

This construction has $O(d)$ wires with unbounded affine fan-in, small integral coefficients and depth $L+2$ counting maxima. Even its depth need not survive extra gates. On the list $g,y_1,\ldots,y_L$, a balanced binary tree computes interval maxima upwards. Pass a maximum of preceding entries downwards, forwarding it on the left and combining with the left interval on the right, omitting the empty prefix. Combine at leaves and sum. This uses $O(L)$ additional maxima at depth $O(\log(2L))$ beyond $g$. Therefore a long path in every **minimum-size** graph does not imply the same depth for all linear-size graphs.

For $K=\binom r{r/2}$ restrictions the common suffix has length $L$ and maximum use $\rho=K$. Even counting a distinct normal for each gate and restriction gives only $KL/\rho=L$. This defeats a multiplicity estimate based solely on nonparallel surviving jumps and individually optimal local paths. It does not bound multiplicity from above on the full correlation support.

## Comparison and checks

[Masden, arXiv v1, Theorem 14 and Lemma 16](https://arxiv.org/pdf/2207.07696v1#page=4) give sign coding of cells and a codimension rule with genericity and supertransversality. [The SIAM edition](https://doi.org/10.1137/24M1646996) concerns the canonical complex of a supplied network. Here independence follows at equality in a dimension bound on the **output**. The two-value test and deletion argument identify comparisons across all minimum signed graphs, without assuming generic network parameters or distinguishing cells merged by the output. The counterexample to summing path costs is the shared suffix itself. No external theorem is needed for the proof. Priority is open.

Run from the checkout root

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/surviving-jumps
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Cuts.lean")
```

The three `#print axioms` lists contain `propext`, `Classical.choice` and `Quot.sound`. They cover unequal projected lengths, the hinge location after orientation and the signed residual identity. The circuit, geometry, induction and incidence arguments are human proofs.
