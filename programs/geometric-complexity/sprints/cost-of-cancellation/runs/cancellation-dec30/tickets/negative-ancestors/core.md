# A tractable control with unavoidable deep negative influence

This is an author derivation for the [signed model and notation](product.md). Height counts physical maxima including the gate itself. Work on the collected graph with an edge for each nonzero coefficient between hinges. Paths there lift to paths of at least the same length in the original graph. The claim is about **structural ancestry**, with no assumption that each incoming path has positive activation at the final price.

## A restriction rule for all compatible fractions

Start with a homogeneous graph computing $`h_P`$. At a price $u$ suppose the exposed face projects by $L$ exactly onto $P'$. Differentiate in directions $`L^\top v`$. The resulting graph computes $`h_{P'}(v)`$ because the first-order maximum ranges over **all** the winners at $u$. This follows directly by taking the positive gaps of the finitely many losing vertices. Replace strict gates by their selected affine slot and keep tied maxima. Collect coefficients. A tied first-layer comparison with identically zero derivative on the directions can also be removed, since both derivative slots agree and it has no incoming maximum. Here first layer means no nonzero incoming hinge coefficients before the restriction.

For each $v$, the signs on surviving gates are exactly those at $`u+\epsilon L^\top v`$ in the old graph for all sufficiently small $`\epsilon\gt0`$. Every compatible old choice induces a compatible choice on the new graph with the **same post-maximum influences on retained labels**. Indeed each gate equals its central value plus $`\epsilon`$ times its one-sided derivative there, by finite recursion. Strict eliminated gates propagate by their fixed linear choices. A removed zero source has no contribution from any retained label into it, regardless of its fractional choice. Affine substitution exactly sums the remaining paths. This also proves that any new edge lifts to an old path between the same labels. Removing arbitrary zero-valued interior gates with incoming paths would require an additional argument.

If every first-layer comparison was strict or removable in this way, each surviving label has old height at least two. Along a new path of $k$ gates the last label has old height at least $k+1$, by lifting the path and prepending a predecessor of its first label. Thus after $h$ such steps a remaining label has at least $h$ distinct proper old ancestors. A shortcut from raw inputs does not invalidate this count. Lift a terminal test back through the steps in reverse, choosing a sufficiently small positive scale at each step.

## The terminal obstruction

Suppose $P$ has ordinary real extension complexity $`\mathrm{xc}(P)\gt2B`$. Any homogeneous graph computing $`h_P`$ with at most $B$ physical maxima has a price where **every** compatible resolution gives a negative influence somewhere. This is the height-zero case of [partial padding](../uniform-cost/sensitivities.md#proof-by-partial-padding). Here is the argument independent of the particular target.

Use (1) of [the product proof](product.md) with a single input vector $x$, rows $`v_i`$ and linear readout row $`v_0`$. Use two inequalities per maximum,

```math
 0\le t_i\le U_i(t)=c_i+\sum_{j\gt i} A_{ji}t_j,\qquad
 \pi(t)=v_0+\sum_i t_i v_i .
```

The feasible set is bounded by backward induction. At every feasible point the difference $`h_P(x)-\pi(t)x`$ is $`\sum_i(U_i r_i-t_i z_i)\ge0`$ by expansion. If all $`\lambda_i`$ are nonnegative at a compatible resolution, $`t_i=s_i\lambda_i`$ is feasible with zero difference. Such a choice at every price would give a nonempty ordinary lift with at most $2B$ inequalities, by equality of support functions. This contradiction uses one simultaneous resolution at a price. Individual nonnegative choices for different gates need not agree.

The set where some mask is nonnegative on a prescribed set of labels is closed. Compatibility and the backward equations are closed conditions, with masks in a compact cube. Thus after lifting a bad test, there is an open set of tests with the same obstruction. It can be narrowed to a cell of constant signs, allowing persistent ties, and a unique winning vertex. A small perturbation in the full price space preserves the obstruction even if the original directional test was confined to a proper subspace.

## One fixed certificate despite fractional choices

At any bad test let $I$ be the set of all labels above the chosen height. It contains every successor along nonzero edges. There exist fixed nonnegative slot weights $`\alpha_i,\beta_i`$ on $I$ for which **every** compatible choice satisfies

```math
 \sum_{i\in I} \lambda_i \big(\alpha_i s_i+\beta_i(1-s_i)\big)\le -1 . \qquad (4)
```

To see this, take the convex hull of the vectors $`(s_i\lambda_i,(1-s_i)\lambda_i)_{i\in I}`$ for binary compatible choices. It contains every fractional vector by separate affinity, since $`\lambda_i`$ is independent of $`s_i`$ and paths are acyclic. If some mean vector $`(a_i,b_i)`$ were nonnegative, use $`s'_i=a_i/(a_i+b_i)`$ when the denominator is positive, and any compatible choice otherwise. Strict signs are respected. Taking means in (2) of the product proof gives $`a_i+b_i=c_i+\sum_{j\gt i}A_{ji}a_j`$ on $I$, summing only over successors. Backward induction gives $`\lambda'_i=a_i+b_i\ge0`$, a contradiction. Strictly separate the compact hull from the closed nonnegative orthant. A separator bounded below on the orthant must have nonnegative coordinates, and scaling gives (4).

Thus one fixed injection into the incoming slots has a uniformly negative coefficient. At least one label in its support is negative under each choice. The certificate does **not** swap the quantifiers to one particular label negative for all masks. It works throughout any cell of constant signs. After lifting through a restriction it still works on the same physical slots of the retained labels, since their masks and influences transfer.

## Two new price coordinates per step

For integers $`h\ge2`$ put $`b=8\lceil\log_2 h\rceil`$, $`M=2^b`$, $`B=6bh^2`$. Take a base polytope $`P_0`$ in $`m\le h`$ coordinates with $`g(P_0)\le h`$ and $`\mathrm{xc}(P_0)\gt2B`$. Assume $h$ large enough that $`M\gt (3h+1)B`$. At each step let $P$ be the previous polytope, in $p$ coordinates. Introduce two new prices $y=(t,z)$ and a homogeneous piecewise linear vector $T(y)$ such that

```math
 T(i,1)=(i^2,i^3,\ldots,i^{p+1}) \qquad (0\le i\lt M,\ i\text{ integral}). \qquad (5)
```

Here is an explicit signed realization. In descending bit order $`j=b-1,\ldots,0`$, begin with $a=t$, form $`d_j=(a-(2^j-1)z)_+-(a-2^j z)_+`$, and replace $a$ by $`a-2^j d_j`$. At the test points $`d_j`$ is exactly the corresponding bit by integer remainder induction. From $`V_1=t`$ form

```math
 V_{k+1}=\sum_{j=0}^{b-1}2^j\min(V_k,M^k d_j)\qquad (1\le k\le p).
```

Each minimum takes one maximum with a sign change. Since $`0\le i^k\le M^k`$, these formulas give $`V_k=i^k`$ there. Set $`T=(V_2,\ldots,V_{p+1})`$ using the same formulas on **all** real prices. No interpolation property away from the grid is required. The cost is $(p+2)b$ binary maxima.

Choose one scalar padding function $q(y)$ on these same maxima so that $`q+\theta\cdot T`$ is a polytope support for **every** $`\theta\in P`$. For detail, collect the graph of $T$ into hinges with matrix $A$ and write $`\theta\cdot T=\ell_\theta+\sum_i c_i(\theta)r_i`$. Bound $`|c_i(\theta)|\le C_i`$ uniformly. In reverse order set

```math
 L_i=C_i+\sum_{j\gt i}|A_{ji}|N_j,\qquad
 q_i=1+L_i,\qquad N_i=1+2L_i,\qquad q(y)=\sum_i q_i r_i(y).
```

The same triangular inequalities as in the terminal argument, now with offsets $`q_i+c_i(\theta)`$ and the linear part $`\ell_\theta`$, have widths in $`[1,N_i]`$ on every feasible suffix. At every price choose the upper endpoint for positive difference, lower for negative and any feasible fraction for a tie. The gap identity proves exact support. This is the [strict-width construction](../uniform-cost/cubes.md) applied uniformly to the readout coefficients.

Define the next support function by

```math
 h_{P'}(x,y)=q(y)+h_P(x+T(y)). \qquad (6)
```

It is the support of the convex hull over vertices $`\theta`$ of $P$ of the sets $`\{\theta\}\times K_\theta`$, where $`K_\theta`$ has support $`q+\theta\cdot T`$. This verifies convexity on all real inputs, including outside the grid. At

```math
 u_i=(-T(i,1),i,1)
```

every old vertex ties, so projection of the full exposed face onto the old coordinates is exactly $P$. A nonzero linear first-layer difference on $`u_i`$ is a nonzero polynomial in $i$ of degree at most $p+1$ by (5), since the powers range from zero through $p+1$ without duplication. In any homogeneous graph of size at most $B$, at most $(p+1)B$ indices have some such zero. An identically zero first comparison is removable. Choose a remaining index. The restriction rule kills a layer while retaining $P$.

Iterate (6) $h$ times, obtaining $`P_h`$ in $m+2h$ coordinates. The displayed graph uses at most $`h+h(3h+2)b\le B`$ maxima, computing the previous support just once per step. In **any** homogeneous exact graph of at most $B$ maxima for $`P_h`$, descend through the $h$ exposed faces chosen after seeing the graph. Apply the terminal obstruction at $`P_0`$ and lift back. Every compatible mask on an open set needs some negative label of height **strictly greater than** $h$. The set of all such high labels admits (4). No assumption on extension complexity of an intermediate negative summand is needed. This argument counts labels even if the directional graphs are far from minimum.

## Parameters and sources

For the application let $`P_0`$ be the ordinary **all-matchings** hull of the complete graph on even $n$ vertices, $`m=\binom n2`$. Its face of cardinality $n/2$ is the perfect matching hull. Restricting an ordinary lift to this face costs only an equation. [Rothvoß, arXiv v4, Theorem 1](https://arxiv.org/pdf/1311.2369v4#page=3) ([JACM](https://doi.org/10.1145/3127497)) gives $`\mathrm{xc}(P_0)=2^{\Omega(n)}`$ as a lower bound. Use **EXTERNAL-PREPRINT** [Kolman, Koreček and Tiwary, v1, Corollary 1.3 and its proof](https://arxiv.org/pdf/2612.21167v1#page=4) for polynomial signed circuits on all real matching prices. This is the only external upper-bound premise. Take $`h=n^a`$ for a sufficiently large fixed integer $a$ to dominate both $m$ and that polynomial. Then both budget inequalities hold eventually. The abstract result needs just the stated base gap.

The lower bound allows arbitrary real data, free affine arithmetic and sharing. The upper graph uses only the tractable matching control, linear operations and the displayed maxima. The extra data may be taken integral with polynomial bit length. For example use an upper bound $`W\ge1`$ for all previous coordinate magnitudes and take $`C_i`$ from the sum of absolute readout coefficients times $W$. Before padding, all coefficients after collection in a step have polynomial bit length in $h$ by the path expansion of a polynomial graph with input coefficients of polynomial bit length. Backward induction or the same expansion bounds $`N_i`$ by $`(1+W)2^{\mathrm{poly}(h)}`$. The projected coordinates in (6) satisfy that same form of bound, using the triangular intervals and the readout linear part. Thus the log bound grows additively over $h$ steps, starting with $W=1$. Dense affine collection needs at most quadratically many entries in the number of inputs and gates. No bound on bits of a minimizing graph is assumed.

The depth method is related to the [reviewed square restrictions](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) and the [earlier sensitivity argument](../uniform-cost/sensitivities.md) at `4448b49025b64b90868e8493df51e546f64e0346`. Here a new tractable family supplies the deep obstruction. The two-coordinate moment tests enforce loss of height directly on a scalar graph with all fractional influences retained. The original correlation support is not replaced by this family in any lower bound.
