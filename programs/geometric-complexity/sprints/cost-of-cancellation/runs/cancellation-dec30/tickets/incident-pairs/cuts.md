# How much one tied face already costs

**Signed · author comparison.** Requiring the four individual endpoint inequalities on **all** incident full-dimensional gradients forces a dense minimum-cut value computation inside the gates tied at a single price. The converse for one group uses the classical fractional pair relaxation. This comparison has no assumption on which activation patterns can be realized together.

## Costs

Take $`b\ge2`$. For a graph of real affine operations and binary maxima, count only its physical binary maxima, once each, allowing signs, skips, biases, unlimited sharing and any depth. All computations below are deterministic and exact. Define

* $`M(b)`$ as the least cost to give the minimum directed cut **value** from $s$ to $t$ on $b$ nonterminal vertices and two terminals, with every ordered arc available, on arbitrary nonnegative real capacities. No cut or flow needs to be returned.
* $`C_b`$ as the convex hull of the vectors of binary singles $x_i$ and products $`z_{ij}=x_ix_j`$. Let $`B_b`$ consist of the unit singles and the four [McCormick inequalities per pair, equation (2)](https://arxiv.org/pdf/1702.04813v3#page=2),

```math
0\le z_{ij},\qquad x_i+x_j-1\le z_{ij},\qquad z_{ij}\le x_i,\qquad z_{ij}\le x_j.             \qquad (1)
```

* $`J(b)`$ as the least all-real support cost of **any** polytope $K$ with $`C_b\subseteq K\subseteq B_b`$. This is a minimum over integer costs, independent of descriptions or witnesses. Write $`g(K)`$ for the minimum support cost at a specified $K$.

Then

```math
M(b)\ \le\ J(b)\ \le\ g(B_b)\ \le\ M(2b)+\binom b2+b .                \qquad (2)
```

The quantities refer to scalar circuits. A list of inequalities or a running time with comparison-based branching is a different resource. In particular [Hertrich and Sering, v5, Theorem 2, p. 4](https://arxiv.org/pdf/2102.06635v5#page=4), [journal](https://doi.org/10.1007/s10107-024-02096-x), give an exact network of size $`O(m^2 n^2)`$ for a maximum flow on a fixed topology with $n$ vertices and $m$ arcs. By summing the source flow and using flow-cut duality this gives a polynomial upper bound $`O(b^6)`$ here. If antiparallel arcs are excluded, orient each internal pair once. The difference of the two opposed crossing indicators is $`x_i-x_j`$, so the reverse capacity can be transferred to the forward one plus unary terms. Combine those at each node and absorb them with a constant and nonnegative terminal capacities as below. This retains the dense polynomial estimate.

## A compulsory subproblem

Fix a test price in the [parent experiment](../permutation-masks/local.md#1-a-tractable-binary-reference) at `afd67fedbbd6468ca39437bf49dc89e11bb2c117`. There are $b$ selectors and $b$ bits on each of the left and right. At one selector $i$, take its matched left label if present and otherwise no left label. **Every** right subset is a true winner, including the empty set. Consider any global support $`h_P`$ retaining those words on the exposed face. Require (1) on the right coordinates of every incident full-dimensional gradient. An incident gradient means a gradient on an open affine region whose closure contains the test price.

Every vertex of the exposed face is such a gradient. A linear direction exposing just that vertex on the face still does so among all vertices after a sufficiently small step in that direction. A generic perturbation avoids any nonpersistent gate equality. Conversely any such gradient is a maximizer by continuity. Projecting the entire face to the right singles and right-right pairs therefore gives a $K$ as in (2), even if the gradients are fractional or the original retained points are no longer vertices. Linear inequalities survive convex combinations.

For a direction supported on just these coordinates, the one-sided directional derivative of $`h_P`$ is $`h_K`$. This follows by keeping the maximizers in a finite maximum. Differentiating the **supplied graph** in order uses the winning derivative at strict gates and a maximum of derivatives at tied gates. It uses at most one maximum per tied label, even with arbitrarily many downstream consumers. This works at every weight, including boundaries of the box. At least $`J(b)`$ distinct gates must tie there.

There is a disjoint cost on any nonempty open weight patch with fixed ternary comparison record at a partial permutation. Suppose $P$ contains all original words, so it is full-dimensional by the empty, singleton and doubleton words. Write each maximum as one affine input plus the positive part of a gap. After affine substitution the vector of gaps satisfies

```math
s=Lw+c+N[s]_+,
```

where $N$ is strictly lower triangular and $L$ has one raw price row per gate. A direction in the kernel of $L$ gives only an affine change of the final value along every line in that direction. That would give zero support width, so $L$ is injective. The $`b^2`$ weight directions are independent in raw prices because their left-right block is the identity. The gap derivatives on this patch have rank $`b^2`$ since subtracting $N$ times the positive-part derivatives recovers those raw readings, and the positive-part derivatives are obtained by zeroing rows. Tied gaps have zero derivative on the patch. Hence at least $`b^2`$ **strict** gates coexist with the tied ones, giving

```math
G\ \ge\ b^2+J(b)\ \ge\ b^2+M(b).                                    \qquad (3)
```

The argument prices a single graph after any redesign. It adds disjoint sets on **one** patch. It does not sum the tie count across patches or even across the two endpoint groups. For bounded global absolute error on all real scores, one first takes the recession graph by dropping the biases. The record assertion then concerns that limiting graph.

## Why the cut value is compulsory

Take $`x_s=1`$ and $`x_t=0`$. Evaluate an internal ordered arc from $i$ to $j$ by $`x_i-z_{ij}`$, with $z$ indexed by the unordered pair. For arcs incident on terminals use the true affine crossing value, for instance $`1-x_i`$ on $s$ to $i$ and $`x_i`$ on $i$ to $t$. At a binary word these are the outgoing cut indicators. By (1) each internal expression is at least $`[x_i-x_j]_+`$.

Use one common level, uniform on the unit interval, and include an internal vertex when its single exceeds the level. Its arc crossing probability is exactly $`[x_i-x_j]_+`$. Equivalently use a finite distribution with the lengths between successive distinct levels as weights. Thus at any point of $K$ the capacitated sum of the linear readings is at least the average cost of these cuts, hence at least the minimum cut. Every binary cut is present. Negate the readings and take support to obtain the negative cut value with just affine input and output operations, proving the first inequality of (2). This direction only needs the two upper inequalities and unit endpoints. It also proves the same lower bound under that weaker interpretation of the implications.

## The established fractional control

Here is the exact comparison with roof duality, with the gate overhead explicit. The doubled variables follow [Kolmogorov, v2, (12a)–(12c), p. 7](https://arxiv.org/pdf/1005.2305v2#page=7), [journal](https://doi.org/10.1016/j.dam.2011.10.026). The target in this direction is only the tractable relaxation $`B_b`$.

For singleton prices $`h_i`$ and unordered pair prices $`w_{ij}`$, put $`p_{ij}=[w_{ij}]_+`$, $`n_{ij}=p_{ij}-w_{ij}`$ and $`\mu_i=h_i+\frac12\sum_{j\ne i}w_{ij}`$. For fixed singles, each pair independently chooses its upper or lower endpoint. Using the absolute value expressions for these endpoints, the support equals the maximum over the unit cube of

```math
\frac12\sum_{i\lt j}n_{ij}+\sum_i\mu_i x_i-\frac12\sum_{i\lt j}\left(p_{ij}|x_i-x_j|+n_{ij}|x_i+x_j-1|\right).                       \qquad (4)
```

Introduce two independent unit variables $`r_i,s_i`$ per index, with $`x_i=(r_i+1-s_i)/2`$. In (4) replace the two absolute values respectively by

```math
\frac{|r_i-r_j|+|s_i-s_j|}{2},\qquad \frac{|r_i-s_j|+|s_i-r_j|}{2}.
```

By the triangle inequality these quantities dominate the original penalties, and equality holds at $`r_i=x_i,s_i=1-x_i`$. The maximum is unchanged. Common threshold rounding preserves each variable and each absolute difference in expectation. The maximum is therefore attained on binary literal sides. These two sides per index may be inconsistent as complements.

Each negative absolute difference with nonnegative coefficient is minus the cost of two opposite arcs of that capacity. A unary term $`\nu r_i`$ equals $`[\nu]_+-[\nu]_+(1-r_i)-[-\nu]_+ r_i`$, giving a constant and two nonnegative terminal capacities. The two unary coefficients at each index are $`\mu_i/2`$ and $`-\mu_i/2`$, so both positive parts cost just one maximum. Counting one more for each original pair sign gives the final inequality of (2). All remaining operations are signed affine. This accounts for a fixed dense topology, including edges of capacity zero.

**Fractional obstruction.** On a triangle take all singles equal to $`1/2`$ and all pairs zero. This satisfies (1) and is a vertex, since the three zero pair bounds and the three lower sum bounds force those coordinates. Its sum of disagreements $`\sum_{i\lt j}(x_i+x_j-2z_{ij})`$ is three, whereas every binary triangle cuts at most two edges. For $`b\gt3`$ fix the other singles at zero. This witnesses the gap even for an exposed fractional gradient. Conversely if the projected face had only binary vertices satisfying (1), it would be exactly $`C_b`$. Requiring that stronger property would already impose the original smaller support by directional restriction.

## Checks and scope

[cuts.py](cuts.py) verifies 165 one-arc triples on the eighth grid, 625 doubled literal tuples on the quarter grid and the triangle obstruction. On three internal labels it compares all 729 prices from $`\{-1,0,1\}^6`$ on the half grid with all 64 doubled cuts per price. [Cuts.lean](Cuts.lean) checks the arc inequality, crossing identity from nested indicators and prescribed means, averaging step, and both triangle inequalities for doubled literals. The four lemmas use `propext`, `Classical.choice` and `Quot.sound`. The finite distribution, face restriction, rank count, support rewrite and network accounting are hand arguments.

This proves no superquadratic cut lower bound. In particular, a lower bound on a supplied maximum-flow implementation does not by itself bound $`M(b)`$. The reduction from the full test family back to two independent fractional blocks is a separate step.
