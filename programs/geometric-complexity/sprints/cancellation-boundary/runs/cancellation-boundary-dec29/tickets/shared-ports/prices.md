# A bound after optimization and addition of any common summand

**Candidate.** Even on a fixed slice of the mixed support function, adding an arbitrary support function cannot remove the following cost. With one-coordinate prices per vertex, $r$ disjoint triples need $`2^r`$ matching alternatives. Allowing each vertex a completely redesigned dense linear price, a different slice forces either many alternatives or large graphs. The second test varies only the unary prices on third exits. On precisely these variables the two-interaction projection admits one polynomial matching for any fixed remaining score.

The claim charges how prices enter a matching. There is an [explicit small perfect matching](slices.md#controls-on-exactly-these-prices) on the same slices once probe prices can instead follow arbitrary edges. This rules out inferring an unrestricted lift lower bound from this measurement.

## Witness, quantifiers and cost

Use either [price slice and its tied masks](slices.md). Let $u=gk$ be the number of probes, $g$ the number of blocks, $k$ their size, and $r$ the number of third interactions. In every block take a family of $M$ allowed masks. Take an arbitrary nonempty compact convex summand $Q$ in the same objective coordinates. The target at scale $D\gt0$ is

```math
T(p)=h_K(D\theta+Pp)+h_Q(D\theta+Pp).
```

Thus for a single identity $K+Q=R$ this is **exactly the corresponding slice of $`h_R`$**. No cost, uniqueness or bound on the number of faces of $Q$ is assumed. Adding the same summand $Z$ to both sides replaces $Q$ by $Q+Z$. Use this replacement before choosing the scale for the finite error test.

An alternative $a$ is any finite loopless multigraph with any free, required covered or required uncovered vertices. For every feasible matching $J$ its affine score is

```math
c_a+\sum_{e\in J} c_{a,e}
+p\cdot\left(v_a+\sum_{w\text{ covered by }J} v_{a,w}
+\sum_{e\in J} d_{a,e}\right).
\qquad (1)
```

All scores and vectors are arbitrary signed reals. All auxiliaries can be shared. Omit empty alternatives. Take the maximum $G$ over all matchings in all $L$ alternatives. They may be chosen after seeing $`K,Q,\theta,P,D`$ and redesigned separately. They are fixed before $p$, in particular before the masks and sign probes. There is no randomization, price-dependent choice of feasible lists, or requirement to return a particular witness. Preprocessing, ties, real precision, reused subgraphs and intercepts are free. The count is of alternatives even if a circuit could describe them implicitly with fewer gates. A disjoint sum of independently priced matchings can be treated as one graph.

For each alternative form the set of nonzero slope changes from flipping **one** alternating component between two feasible matchings. Call the number of distinct lines they span $`S_a`$. At most two endpoint saturations change along a path and none change on a cycle. With $`V_a`$ vertices and $`t_a`$ edges with nonzero $`d_{a,e}`$,

```math
S_a\le (2V_a+1)^2\,3^{t_a}.
\qquad (2)
```

Indeed each endpoint contributes zero or a signed vertex vector and each exceptional edge contributes zero or a signed edge vector. It suffices that such a decomposition of the price map exists. Project each change to each block $i$. If its projection $v$ is nonzero it marks at most one allowed mask there, the indicator of $`2|v_j|\ge\|v\|_\infty`$. Write $`s_{ai}\le\min(M,S_a)`$ for the number of distinct marked masks in that block. A block in which the selected mask is marked is called a hit for $a$.

## The inequality

For exact agreement for all $p$ at any fixed positive scale, or for the finite test below,

```math
2^g\ \le\ \sum_{a=1}^{L}\prod_{i=1}^g
\left(1+\frac{s_{ai}}{M}\right)
\ \le\ \sum_{a=1}^{L}\left(1+\frac{\min(M,S_a)}{M}\right)^g.
\qquad (3)
```

* **Only one coordinate per vertex.** Allow arbitrary coefficients, permutations, complements, repetitions across vertices and any number of auxiliary vertices, with no direct edge prices. For the disjoint test $g=r$, $k=3$, use only the all-one mask. Every change is supported on at most two coordinates, hence all $`s_{ai}=0`$. This gives $`L\ge2^r`$. It is attained for $Q$ a point by taking the maximum over constant bit choices in [the block formula](slices.md#two-ways-to-expose-independent-segments), using independent priced private edges for each alternative. Any affine translation is free. Even a single graph per block in a factored expression would require rechecking the cost of expanding an outer maximum.
* **Arbitrary dense vertex prices.** Use chains of odd length $k$, $r=gk$, $`M=2^{k-1}`$. If all $`S_a\le M/2`$ then $`L\ge(4/3)^g`$. Thus if $`V_a\le V`$ and $`t_a\le t`$, it suffices to take $k$ odd with $`k\ge 2+2\log_2(2V+1)+t\log_2 3`$. For an upper budget of $r$ active thirds choose $`g=\lfloor r/k\rfloor`$ and ignore the leftover bits. Polynomially many vertices per graph and $O(\log r)$ exceptional edges force $`2^{\Omega(r/\log r)}`$ alternatives for an appropriate fixed slice. The degree of the polynomial determines the constant in $k$. For a single choice independent of any polynomial, take $k$ odd within two of $\sqrt r$ and $t=0$. Either $`L\ge (4/3)^g`$ or some $`2V_a+1\gt 2^{(k-2)/2}`$. In particular explicit total size grows as $`2^{\Omega(\sqrt r)}`$. These are worst-case tests of a scheme required to handle all the indicated objectives.
* **More general price maps.** Even free edge prices are allowed in (3) when one charges $`S_a`$ or the actual marked families. It is the set of changes after composition with the actual probe directions that matters. Any affine recoding of vertex saturations is already allowed. An invertible linear change of observation coordinates with the inverse score substitution leaves the tested affine functions identical. Using new probes after the substitution would be a different claim.

## Exact proof, also for polytopes without an exchange operation

Fix a mask tuple. Choose a point on the tying plane of [equation (2) of the slice calculation](slices.md#which-tied-directions-can-be-requested) in its stated open neighborhood. Avoid every proper hyperplane section of this plane where two matchings of the same alternative have equal affine score. Only finitely many sections arise. At that point any two maximizing matchings of one alternative can be switched component by component. Switching preserves their combined score, so each switched matching also maximizes. Each single-component slope difference must annihilate the tangent space of the tying plane. Its projection to each block is a multiple of that mask. Thus all active slopes of an alternative coincide on every missed block.

This last conclusion also holds for any alternative of the form $`\max_{x\in B_a}(c_a(x)+p\cdot v_a(x))`$ on a fixed polytope $`B_a`$ with affine maps, when the changes used in the definition of $`s_{ai}`$ are projected **edge directions**. Avoid proper tie sections for vertices. The maximizing face has connected edge graph, so its slopes can change only through edges lying in that face. Each such projected edge annihilates the tangent space. This argument requires no bound on the number of vertices.

Choose one pivot where each mask is one. Perturb just these pivots independently by $\pm\eta$ for a sufficiently small common $\eta\gt0$. Finiteness ensures that in each alternative only forms active at the center can win nearby. Assign each of the $`2^g`$ probes to any winning alternative. If two assigned to the same alternative agree on its hit blocks, its value is affine on their segment, since every active slope agrees on the missed blocks. The outer maximum at the midpoint must then be at least the average of the two endpoint values. But the sum of the true endpoint values minus twice the midpoint value is at least $\eta$ per differing sign. This follows from the block hinges and convexity of the added function. Hence each alternative receives at most $`2^{\#\text{hits}}`$ probes. Average this inequality over independent uniform masks. The expected factor per block for $a$ is $`1+s_{ai}/M`$, proving (3).

For equality tested on integer directions of two support functions, positive homogeneity and continuity give the real identity first. The finite argument next avoids generic real probes entirely for matchings.

## Finite integer test with errors, independent of graph size

Let $H$ be an integer at least one plus the largest coordinate width of $`P^\top Q`$. With $n=u-g$ nonpivot positions, use

```math
N=128nH,\qquad A=256ngH,\qquad D=4u(N+1)A.
\qquad (4)
```

It suffices that $`|G(p)-T(p)|\le1/8`$ for integer $p$ with $`\|p\|_\infty\le3D`$. At scale one, dividing all these prices and values by $D$ gives error $1/(8D)$ on the corresponding rational grid. In particular $`D=O(u^4H^2)`$, and the mixed objectives use $`O(\log(uH+2))`$ bits per coefficient. The grid is a universal requirement. We never charge an evaluator for traversing it. Arbitrary common addition preserves the exact obstruction, while a very wide summand can increase the precision needed by the error test.

**Choosing the center.** Subtract the affine value of any one point of $Q$ from $T$ and every alternative. Write $q$ for the remaining summand support on the slice. It is convex and $(H-1)$-Lipschitz in the one-norm, since each of its slopes is bounded coordinatewise by $H-1$ in absolute value. The translated $T$ is $H$-Lipschitz since the observed flags are binary.

Fix the masks. Let $`j_i`$ be a chosen pivot of mask $`m_i`$. For every nonpivot $j$ in block $i$ put

```math
b_{ij}=e_{ij}-m_{ij}e_{i,j_i}.
```

These $n$ vectors are tangent to the tying plane. Using the pin prices $b$ of the [slice calculation](slices.md#which-tied-directions-can-be-requested), take centers $`p=Db+A\sum_{ij}t_{ij} b_{ij}`$ with $`t_{ij}\in\{1,\ldots,N\}`$. Every center, its two neighbors at step $A$ in a tangent direction and all pivot perturbations of magnitude at most two remain inside the neighborhood of (2) of that calculation. Indeed $`n(N+1)A+2\lt D`$. Thus all the prices used are in the claimed box.

For each tangent vector $`b_{ij}`$ write $`\Delta_{ij} q=q(p+A b_{ij})+q(p-A b_{ij})-2q(p)`$. Average over the grid. Along each coordinate line the sum of the second differences telescopes to the difference between two first differences, each of absolute value at most $2HA$. The average sum over all directions is at most $`4HAn/N=A/32`$. Choose a center with

```math
0\le\sum_{ij}\Delta_{ij} q\le A/32.
\qquad (5)
```

Each term is nonnegative. At this center $`\Delta_{ij}T=\Delta_{ij}q`$ since the target block hinges stay tied. The chosen center is common to **all** alternatives and sign probes for these masks. It can depend on $Q$.

**A collision has large slope change.** Take probes $p+z$ with independent signs $\pm1$ on the pivots and zero elsewhere. Suppose one alternative wins at $p+z$ and $p+z'$ for distinct signs agreeing on every block it hits. Let $`F_1,F_2`$ be the winning affine matching scores, $`v_1,v_2`$ their slopes, $`p_*`$ the midpoint and $d$ the number of differing signs. With $`\epsilon\le1/8`$ the error bound, midpoint comparison yields

```math
\begin{aligned}
\tfrac12(z-z')\cdot(v_1-v_2)
&=F_1(p+z)+F_2(p+z')-F_1(p_*)-F_2(p_*)\\[0pt]
&\ge T(p+z)+T(p+z')-2T(p_*)-4\epsilon\\[0pt]
&\ge d-4\epsilon\ge d/2.
\end{aligned}
\qquad (6)
```

The midpoint is integral. Each differing sign contributes one by the hinge formula, and $q$ contributes nonnegatively. Thus some differing block $i$ has $`|(v_1-v_2)_{i,j_i}|\ge1/2`$. It is a miss for the common alternative.

Decompose $`v_1-v_2=\sum_h u_h`$ over alternating components, including cycles. For a missed block and every component,

```math
|(u_h)_{i,j_i}|\le 3\sum_{j\ne j_i}|b_{ij}\cdot u_h|.
\qquad (7)
```

Indeed if the pivot magnitude is $a\gt0$ and every residual has magnitude below $a/3$, every active coordinate has magnitude strictly between $2a/3$ and $4a/3$, and every inactive coordinate has magnitude below $a/3$. Thresholding at half the block maximum then marks exactly $`m_i`$, a contradiction. The zero-pivot case is immediate. Summing (7) proves that the sum of absolute tangent changes over all directions and components is at least $1/6$.

**Switches force too much variation.** For each tangent direction separately, swap precisely the components needed to make every signed contribution nonnegative in that direction. The two matchings thus obtained are feasible in the same graph. Their combined affine score at the common center is unchanged. Comparing their scores at opposite neighbors gives

```math
G(p+A b_{ij})+G(p-A b_{ij})\ge
F_1(p)+F_2(p)+A\sum_h|b_{ij}\cdot u_h|.
\qquad (8)
```

To recenter the first score, use $`F_1(p)=2G(p+z)-F_1(p+2z)\ge2G(p+z)-G(p+2z)`$. Lipschitz continuity and the error bound give $`F_1(p)\ge T(p)-4gH-3\epsilon`$, and likewise for $`F_2`$. This needs no bound on the prices inside any graph. Substitute into (8), use the upper error at the neighbors and sum. By (5),

```math
\frac{A}{6}\ \le\ A\sum_{ij,h}|b_{ij}\cdot u_h|
\ \le\ \frac{A}{32}+n(8gH+8\epsilon)
\ \le\ \frac{17A}{256}\ \lt\ \frac{A}{6}.
\qquad (9)
```

This contradiction excludes the collision. The same assignment and averaging as in the exact proof give (3). Using just one exposed face without the shifted tangential tests would have missed the dependence on the width of $Q$.

## Formal boundary

[Charge.lean](Charge.lean) verifies uniqueness of the marked pattern, (7) and its aggregation for signed lists, the arithmetic in (6) and the recentering step, and the incompatibility of the selected pivot lower bound with the final upper bound in (9). For rational data clear denominators by a common positive multiplier $U$. In `incompatible` the list contains component projections to the chosen block only. Restrict the nonnegative sum in (9) to that block to meet its upper hypothesis. Lean does not construct the graphs, masks, exposed slice or grid, derive the midpoint and exchange hypotheses, or count alternatives. The proof for arbitrary real prices is the argument above. See [the finite checks](probes.py) for separate tests of the hypotheses.
