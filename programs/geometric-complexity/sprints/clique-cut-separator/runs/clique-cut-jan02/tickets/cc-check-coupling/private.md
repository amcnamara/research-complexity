# One repair for a whole private block

I test the [common affine assignment](../cc-marginal-coupling/coupling.md#model-and-result) by constructing a private witness directly. The crucial point is to choose **one larger mass before requesting the assignment**. The construction uses the parent's signed measures and hidden edge trades. It avoids rounding and does not require separation of a projected point.

## A finite lifting lemma

Fix one observed bit pattern. In this argument $n$ denotes the number of inequalities in that block. Homogenize the private polyhedron, adding a leading coordinate whose required value is one. Let $O$ be projection to that coordinate and the public data, namely the decoded array and shared vector. Call a vector feasible for the homogeneous constraints when it satisfies all linear equations and the $n$ nonnegative linear slacks $`h_i`$. We impose the leading one through $O$.

Fix feasible column lifts $`p_z`$ and target public point $a$, all with leading one. Fix a designated column $y$ and a set $T$ of competitors. Let $`K\gt1`$. Suppose that for every list of $n$ competitors $`z_i\in T`$, allowing repetitions, there is a feasible repair lift $v$ with

```math
 K O(v)+\sum_i O(p_{z_i})-O(p_y)=(K+n-1)a.                       \qquad (1)
```

Then either $a$ has a feasible lift or one physical slack ranks $y$ strictly above every competitor.

Indeed if there is no such slack, choose $`z_i`$ with $`h_i(p_{z_i})\ge h_i(p_y)`$ for each $i$. Use the repair for that list and take

```math
             v'=\frac{K v+\sum_i p_{z_i}-p_y}{K+n-1}.
```

All equations persist by linearity. Each slack stays nonnegative because the chosen term alone pays for the subtracted term. Equation (1) gives the target public coordinates, including the leading one. The proof allows unbounded fibers, different private choices for every column and different equation systems for every pattern. When $n=0$ use the empty list. If $T$ is empty and $n$ positive, any slack wins vacuously.

## Application at an integral scale

Use $`B=2^{r^3}`$, $`K=B^6`$. I use the following unscaled data from [the pinned column construction](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift). The [face identities](../cc-marginal-coupling/faces.md) give these premises for all sufficiently large $r$.

* A disjoint pair $x,y$ gives $`Q=V_x-M_{D_y}`$ of mass # One repair for a whole private block

I test the [common affine assignment](../cc-marginal-coupling/coupling.md#model-and-result) by constructing a private witness directly. The crucial point is to choose **one larger mass before requesting the assignment**. The construction uses the parent's signed measures and hidden edge trades. It avoids rounding and does not require separation of a projected point.

## A finite lifting lemma

Fix one observed bit pattern. In this argument $n$ denotes the number of inequalities in that block. Homogenize the private polyhedron, adding a leading coordinate whose required value is one. Let $O$ be projection to that coordinate and the public data, namely the decoded array and shared vector. Call a vector feasible for the homogeneous constraints when it satisfies all linear equations and the $n$ nonnegative linear slacks $`h_i`$. We impose the leading one through $O$.

Fix feasible column lifts $`p_z`$ and target public point $a$, all with leading one. Fix a designated column $y$ and a set $T$ of competitors. Let $`K\gt1`$. Suppose that for every list of $n$ competitors $`z_i\in T`$, allowing repetitions, there is a feasible repair lift $v$ with

```math
 K O(v)+\sum_i O(p_{z_i})-O(p_y)=(K+n-1)a.                       \qquad (1)
```

Then either $a$ has a feasible lift or one physical slack ranks $y$ strictly above every competitor.

Indeed if there is no such slack, choose $`z_i`$ with $`h_i(p_{z_i})\ge h_i(p_y)`$ for each $i$. Use the repair for that list and take

```math
             v'=\frac{K v+\sum_i p_{z_i}-p_y}{K+n-1}.
```

All equations persist by linearity. Each slack stays nonnegative because the chosen term alone pays for the subtracted term. Equation (1) gives the target public coordinates, including the leading one. The proof allows unbounded fibers, different private choices for every column and different equation systems for every pattern. When $n=0$ use the empty list. If $T$ is empty and $n$ positive, any slack wins vacuously.

## Application at an integral scale

Use $`B=2^{r^3}`$, $`K=B^6`$. I use the following unscaled data from [the pinned column construction](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift). The [face identities](../cc-marginal-coupling/faces.md) give these premises for all sufficiently large $r$.

* A disjoint pair $x,y$ gives $`Q=V_x-M_{D_y}`$ m_0`$, integral pairs and a single negative atom $`Q(D_y)=-1`$. Write $D$ for $`D_y`$. All other nonzero atoms are tight at $x$, meaning one or two hits. Every tight atom has weight at least $`B^{10}-1`$ and common tight atoms have at least $`B^{14}-B^{13}-1`$.
* In each block freeze the outside coordinates of $x,y$ as in the parent. The measures $`P_z`$ for all remaining columns have mass # One repair for a whole private block

I test the [common affine assignment](../cc-marginal-coupling/coupling.md#model-and-result) by constructing a private witness directly. The crucial point is to choose **one larger mass before requesting the assignment**. The construction uses the parent's signed measures and hidden edge trades. It avoids rounding and does not require separation of a projected point.

## A finite lifting lemma

Fix one observed bit pattern. In this argument $n$ denotes the number of inequalities in that block. Homogenize the private polyhedron, adding a leading coordinate whose required value is one. Let $O$ be projection to that coordinate and the public data, namely the decoded array and shared vector. Call a vector feasible for the homogeneous constraints when it satisfies all linear equations and the $n$ nonnegative linear slacks $`h_i`$. We impose the leading one through $O$.

Fix feasible column lifts $`p_z`$ and target public point $a$, all with leading one. Fix a designated column $y$ and a set $T$ of competitors. Let $`K\gt1`$. Suppose that for every list of $n$ competitors $`z_i\in T`$, allowing repetitions, there is a feasible repair lift $v$ with

```math
 K O(v)+\sum_i O(p_{z_i})-O(p_y)=(K+n-1)a.                       \qquad (1)
```

Then either $a$ has a feasible lift or one physical slack ranks $y$ strictly above every competitor.

Indeed if there is no such slack, choose $`z_i`$ with $`h_i(p_{z_i})\ge h_i(p_y)`$ for each $i$. Use the repair for that list and take

```math
             v'=\frac{K v+\sum_i p_{z_i}-p_y}{K+n-1}.
```

All equations persist by linearity. Each slack stays nonnegative because the chosen term alone pays for the subtracted term. Equation (1) gives the target public coordinates, including the leading one. The proof allows unbounded fibers, different private choices for every column and different equation systems for every pattern. When $n=0$ use the empty list. If $T$ is empty and $n$ positive, any slack wins vacuously.

## Application at an integral scale

Use $`B=2^{r^3}`$, $`K=B^6`$. I use the following unscaled data from [the pinned column construction](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift). The [face identities](../cc-marginal-coupling/faces.md) give these premises for all sufficiently large $r$.

* A disjoint pair $x,y$ gives $`Q=V_x-M_{D_y}`$ of mass # One repair for a whole private block

I test the [common affine assignment](../cc-marginal-coupling/coupling.md#model-and-result) by constructing a private witness directly. The crucial point is to choose **one larger mass before requesting the assignment**. The construction uses the parent's signed measures and hidden edge trades. It avoids rounding and does not require separation of a projected point.

## A finite lifting lemma

Fix one observed bit pattern. In this argument $n$ denotes the number of inequalities in that block. Homogenize the private polyhedron, adding a leading coordinate whose required value is one. Let $O$ be projection to that coordinate and the public data, namely the decoded array and shared vector. Call a vector feasible for the homogeneous constraints when it satisfies all linear equations and the $n$ nonnegative linear slacks $`h_i`$. We impose the leading one through $O$.

Fix feasible column lifts $`p_z`$ and target public point $a$, all with leading one. Fix a designated column $y$ and a set $T$ of competitors. Let $`K\gt1`$. Suppose that for every list of $n$ competitors $`z_i\in T`$, allowing repetitions, there is a feasible repair lift $v$ with

```math
 K O(v)+\sum_i O(p_{z_i})-O(p_y)=(K+n-1)a.                       \qquad (1)
```

Then either $a$ has a feasible lift or one physical slack ranks $y$ strictly above every competitor.

Indeed if there is no such slack, choose $`z_i`$ with $`h_i(p_{z_i})\ge h_i(p_y)`$ for each $i$. Use the repair for that list and take

```math
             v'=\frac{K v+\sum_i p_{z_i}-p_y}{K+n-1}.
```

All equations persist by linearity. Each slack stays nonnegative because the chosen term alone pays for the subtracted term. Equation (1) gives the target public coordinates, including the leading one. The proof allows unbounded fibers, different private choices for every column and different equation systems for every pattern. When $n=0$ use the empty list. If $T$ is empty and $n$ positive, any slack wins vacuously.

## Application at an integral scale

Use $`B=2^{r^3}`$, $`K=B^6`$. I use the following unscaled data from [the pinned column construction](../cc-marginal-coupling/coupling.md#common-columns-for-one-private-lift). The [face identities](../cc-marginal-coupling/faces.md) give these premises for all sufficiently large $r$.

* A disjoint pair $x,y$ gives $`Q=V_x-M_{D_y}`$ m_0`$, integral pairs and a single negative atom $`Q(D_y)=-1`$. Write $D$ for $`D_y`$. All other nonzero atoms are tight at $x$, meaning one or two hits. Every tight atom has weight at least $`B^{10}-1`$ and common tight atoms have at least $`B^{14}-B^{13}-1`$.
* In each block freeze the outside coordinates of $x,y$ as in the parent. The measures $`P_z`$ for all remaining columns m_0`$ and nonnegative weights. They have integral pairs agreeing with $Q$ on the observed edges. Each has weight at least $`4K`$ on $`D_z`$. Every weight is at most $`2B^{12}`$ outside the common tight family and $`2B^{14}`$ inside it.
* For a one-hit competitor $z$, the **entire** support of $`P_z`$ is tight at $x$. Indeed the auxiliary tight family works on every completion, and $`D_z`$ itself hits once. Therefore $`P_z(D)=0`$ for every such competitor.

Scale the test arrays by $K$, including the signed target and all genuine columns. Use the assignment for mass $`K m_0`$ only. For a measure $q$ of that mass put

```math
        F(q)=(1,Y(q),u_*+\sum_A q_Au_A).
```

This formula also specifies a proposed point $`a=F(KQ)`$ on the signed measure. No premise requires its feasibility. Choose fixed feasible private lifts $`p_z`$ at $`F(KP_z)`$ by completeness. These choices depend on the block and frozen outside coordinates, and are common to all remaining rows.

Assume $`n=s_j\le B^3`$. For any list of $n$ one-hit competitors define the measure

```math
        R=(K+n-1)Q+P_y-\sum_i P_{z_i}.                           \qquad (2)
```

It has mass $`K m_0`$. Its weight at $D$ is at least $`4K-(K+n-1)\gt0`$. At every other atom the following inequalities suffice since the competitor measures only charge tight atoms.

```math
 \begin{aligned}
  2nB^{12}&\le(K-1)(B^{10}-1),\\[0pt]
  2nB^{14}&\le(K-1)(B^{14}-B^{13}-1).
 \end{aligned}
```

Every decoded entry of $R$ is integral by (2), even if some atom weights are fractional. On observed edges $`Y(R)=K Y(Q)`$. Copy the exact same raw words there, including cancellation bits. On the other edges any encoding works. The mass $`K m_0\le 2^{3r} B^{20}`$ bounds each genuine entry, far below the field capacity, since $`w\ge d^2(d+1)/4`$ and $`d=\binom{3r}2`$. Thus completeness gives a repair lift $v$ at $`F(R)`$ in the **same** polyhedron.

Equation (1) follows because the affine offsets on its left have total coefficient $`K+n-1`$ and the linear parts agree by (2). In particular the identity holds even if $u$ records the entire vector of atom weights. For every block where no physical score wins, the lemma constructs a private lift at exactly $`F(KQ)`$. All these vectors can be used together. Equation-only blocks with the hidden trades always accept at this point.

## Compatibility with all-bit direct rows

In the parent's [direct-row construction](../cc-marginal-coupling/order.md#how-a-failed-inequality-induces-a-fixed-order) shift every used level up by $`6r^3`$. The tie is divisible by $`KB^{11}`$ edgewise. Use level $`6r^3`$ for the trade and the next $`r+2`$ levels for the matched cancellation bits. These levels are free, and the mass bound leaves sufficient headroom. The signs must be chosen using the actual coefficients at the shifted levels. A repair formerly of size $`2^i`$ now has size $`K2^i`$ and still fits the scaled tight reserves, even for two simultaneous repairs. The witness price in the score is $`K2^i`$ times the linear witness coefficient on the mask. No relationship between assignments at two different masses has been used.

The hidden pattern and the direct rows therefore coexist on one family of forbidden binary words. Only the private lifts of the auxiliary columns and repairs vary by block. This proves the private order implication independently at this larger scale. The [parent's original scale](../cc-marginal-coupling/coupling.md#the-two-integral-repairs) uses two integral neighbors for each comparison.

## Formal scope

[Private.lean](Private.lean) proves the lifting dichotomy for arbitrary real vector spaces with linear readout, equations and physical slacks. It also checks the affine projection identity including the offset, and the scalar reserve and deficit implications. The four theorems use only `propext`, `Classical.choice` and `Quot.sound`. The construction of columns, integral grid, estimates supplying the reserve premises and order count remain by hand. Replay from the repository root with Lean 4.19.0.

```sh
d=programs/geometric-complexity/sprints/clique-cut-separator/runs/clique-cut-jan02/tickets/cc-check-coupling
(cd lean && export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Private.lean")
```
