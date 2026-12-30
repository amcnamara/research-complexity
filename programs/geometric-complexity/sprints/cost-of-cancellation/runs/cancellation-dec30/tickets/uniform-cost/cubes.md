# One moving facet represents a scalar circuit

**Structural claim, pending review.** Fix a nonempty polytope $`P\subseteq\mathbb R^D`$ containing zero. Let $`G_*(P)`$ minimize the number of physical binary maxima for $`h_P`$ with arbitrary signed real affine operations, fan-out, bypass wires and depth. Require equality on all real inputs. By [scaling](audit.md#failure-tests) the minimum is unchanged for bounded absolute error there.

Let $`k_*(P)`$ minimize the positive integer $`k`$ for which $`P+Q=R`$ with the following two extensions. Use the **same** linear projection, same strictly lower triangular $`k\times k`$ matrix $`A`$, and the same vector $`b`$ except that $`b_k`$ changes from $`1`$ to $`2`$. Use one pair of inequalities per variable,

```math
0\le t_i\le U_i(t)=b_i+\sum_{j\gt i} A_{ji}t_j,\qquad
\pi(t)=\sum_{i=1}^k t_i v_i,\quad v_i\in\mathbb R^D. \qquad (1)
```

Require $`U_i\ge1`$ at every suffix satisfying the later inequalities, for both instances. The two images are $`Q`$ at $`1`$ and $`R`$ at $`2`$. Then

```math
G_*(P)\ \le\ k_*(P)\ \le\ G_*(P)+1. \qquad (2)
```

This applies to every redesigned scalar graph, with no real-lift converse outside this class. In particular, under **either** forward uniform compilation premise in the [audit](audit.md), a uniform polynomial pair for $`C_n`$ entails a uniform polynomial pair of this restricted kind with **integral data**. Conversely such a uniform construction already supplies the requested pair. Thus an obstruction can restrict both lifts to this class if it defeats all polynomial sizes. For real physical work, a lower bound on $`k_*`$ costs at most one maximum to translate. The price of the positive lift in (1) is $`2k`$ inequalities, so a lower bound phrased in inequalities translates with the factor two.

## Support and all ties

For any (1) with *nonnegative* widths on feasible suffixes, the set is a nonempty compact polytope by backward induction. At price $`w`$ define $`u_i=v_i\cdot w`$ and

```math
z_i=u_i+\sum_{j\lt i} A_{ij}r_j,\qquad r_i=\max(0,z_i).
```

The exact gap identity is

```math
\sum_i b_i r_i-\pi(t)\cdot w
=\sum_i\big(U_i(t)r_i-t_i z_i\big). \qquad (3)
```

The two double sums cancel. For **any** feasible $`t`$ each summand is nonnegative. Equality requires and suffices to use $`t_i=U_i(t)`$ if $`z_i\gt 0`$, and $`t_i=0`$ if $`z_i\lt 0`$. For a zero all feasible choices are allowed. With suffix nonnegativity these choices can always be extended backwards. Thus the support is $`\sum_i b_i r_i`$. This proves the first inequality of (2) since subtraction gives exactly $`r_k`$. Both graphs of values use the same $`k`$ gates even when their maximizing points differ.

For strict widths every specification lower, upper or free per coordinate is realized with exactly those tight inequalities, by taking interior fractions for the free coordinates. Its active rows are independent by triangularity, and specifying both ends is impossible. Every face arises by imposing tight inequalities. Thus the lifts are full dimensional simple combinatorial cubes with the same normal fan, since corresponding active normals agree. This remains true throughout the interpolation $`1\le b_k\le2`$ by suffix inclusion in the larger cube. Their **images** also have identical normal fans. Indeed two prices give the same exposed image face exactly when their maximizing lift faces agree, by pulling back under the common projection. The sign rule above is identical for both cubes. Simplicity need not descend to the images.

## From a signed graph

Set biases to zero by scaling if needed. Process a finite graph in topological order, writing $`\max(a,b)=b+\max(0,a-b)`$. Store one hinge per old maximum, and collect affine forms in the raw inputs and the previous hinges, with no expansion of a hinge. For $`G`$ maxima the output is

```math
f(w)=v_0\cdot w+\sum_{i=1}^G c_i r_i .
```

Nonzero hinge dependencies follow paths of the old graph. Append one final hinge with row $`c`$ and input vector $`v_0`$. Its output equals $`h_P`$ since $`0\in P`$. This gives $`k=G+1`$ and at most one additional maximum level. For $`i\lt k`$ choose, backwards from $`M_k=2`$,

```math
S_i=\sum_{j\gt i}|A_{ji}|M_j,\qquad b_i=1+S_i,\qquad M_i=1+2S_i.
```

In both systems $`0\le t_j\le M_j`$ on each feasible suffix implies $`1\le U_i\le M_i`$. The support calculation now proves $`h_R-h_Q=h_P`$ and hence (2). Without padding, even $`0\le t_2\le2`$ with $`0\le t_1\le 1-t_2`$ loses the nominal endpoint $`t_2=2`$. The last-coordinate price would give support one instead of the prescribed two.

The condition $`0\in P`$ is essential for this nested form since $`Q\subseteq R`$ implies $`h_P\ge0`$. For an arbitrary $`P`$, first translate by a known point and pay for the linear term separately.

## Encoding and quantitative limits

After collecting linear terms there are $`O(kD+k^2)`$ coefficient slots and as many wires including inputs to sums, with each hinge counted once. In the original real model this statement has no bit implication. For a rational DAG of total explicit length $`L`$ the collected entries have polynomial bit length. Indeed each coefficient is a sum of products along paths in an affine DAG cut at the hinge outputs. Each path uses a wire at most once, the product of the wire denominators clears all terms, and the logarithm of the path count is at most linear in the number of wires by encoding a path by its edge subset. Apply the same bound to the backwards affine recurrence for the $`M_i`$, including the factors two. Computing in topological order with reduced rationals takes polynomial bit time. No multiplication of two input-dependent values occurs.

For a binary $`(\max,+,-)`$ DAG of $`s`$ operations with zero, $`k\le s+1`$, the collected coefficients are integers of $`O(s+1)`$ bits by at most a constant number of doublings in magnitude per operation. Bounding each recurrence step by $`1+2k\max(1,\max|A_{ji}|)\max_{j\gt i}M_j`$ gives $`O((s+1)^2)`$ bits per entry including padding. Dense encoding is polynomial in $`s+D`$. In reverse, (1) gives the hinges with explicit linear combinations and depth at most $`k`$. For integer data each coefficient can be wired with a number of additions and subtractions linear in its bits by doubling. Nothing bounds those bits just from $`G`$ for arbitrary real graphs.

A polynomial size restriction to simple extensions **of the two terms** is therefore warranted after encoded redesign. It does not give a simple extension of $`P`$. A lower bound on arbitrary real lift pairs is stronger than the corresponding exclusion within (1). The audit explains why polynomial lower bounds inside (1) alone cannot settle uniformity.

## Comparison and verification

[Hertrich and Loho, v4, Theorem 4.1 and Proposition 4.2](https://arxiv.org/pdf/2411.03006v4#page=12) ([journal](https://doi.org/10.1137/25M180130X)) give the linear virtual-size bound via monotone networks. [V3, Propositions 6.3–6.4](https://arxiv.org/pdf/2612.21167v1#page=35) and [V4, Proposition 10.2, equations (32)–(33)](https://hexagonmath.org/pdf/2612.00451v1#page=23) already control bit size. In particular V4 already varies dual right sides in one triangular construction with a common projection. [Aydinoglu et al., § on ReLU complementarity](https://arxiv.org/pdf/2011.07626v1#page=7) ([HSCC](https://doi.org/10.1145/3447928.3456651)) already use triangular complementarity with one variable per neuron. The proposed refinement here uses the signed matrix directly, strict widths at **all** suffixes, a single unit displacement, and the reverse bound with shared physical gates. The order of the unrestricted size conversion is prior work. Priority of this more restrictive form remains open.

[Widths.lean](Widths.lean) proves (3), nonnegativity and the exact equality test for arbitrary finite systems given hinge equations and feasibility, and the shared cancellation identity. Existence by the triangular recursion, cube geometry, graph conversion, bit bounds and the external implications are hand arguments. The four printed declarations use `propext`, `Classical.choice` and `Quot.sound` at trust zero on Lean 4.19.0. From the checkout root with the sibling math workspace built, run

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/uniform-cost
(cd lean && LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Widths.lean")
```
