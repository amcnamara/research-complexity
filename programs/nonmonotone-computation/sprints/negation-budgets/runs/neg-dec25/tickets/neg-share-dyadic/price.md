# The price of failing to split a law into thirds

**Result.** An increasing output with a small exact two-NOT circuit always admits a linear-size simulation with one NOT per draw at pointwise success $`2/3`$, using three equal choices. For the family below any other fixed finite source of randomness works at comparable cost **if and only if** its atoms can be partitioned into three sets of equal mass. For fair bits the gate lower bound below is simultaneous in the bit cap. These are nonuniform size comparisons under the [external sparse matching premise](#a-family-of-increasing-outputs). The extraction itself is unconditional.

Use the [model of the counting argument](capacity.md). There are increasing functions $F$ with exact two-NOT size at most $s$, at unbounded lengths $`n=s^{o(1)}`$, for which every simulation with one NOT per draw, pointwise success at least $`2/3`$ and at most $h$ independent fair bits on every run satisfies

```math
2^h(\bar u+1)\ \ge\ s^{2-o(1)}. \qquad (4)
```

Here $`\bar u`$ is the mean gate count, so the same lower bound holds with the usual cap $u$. In particular $`h=o(\log s)`$ preserves a near-square lower bound. For fixed $`0\lt\delta\lt1`$ and $`h\le (1-\delta)\log_2 s`$ the required size is at least $`s^{1+\delta-o(1)}`$. Every smaller fixed exponent fails even with an arbitrary polynomial factor in $n$. The asymptotic loss in (4) is independent of $h$. There is no restriction on how the circuits in the list are designed or how different they are.

There is a version for each fixed $`a\gt1`$ at infinitely many lengths $N$. Every bit can be essential, the source cap can be $`N^a`$, and then $`2^h(\bar u+1)\ge N^{2a-o(1)}`$. Thus at $`h\le c\log_2 N`$ with fixed $`0\le c\lt a`$, the lower exponent is $`2a-c`$, compared with a linear overhead in supplied size using a draw from thirds. We make no claim that these exponents are optimal.

## A test on three disjoint blocks

Take a nonconstant increasing bit $g$ with minimum positive size $`M(g)`$ and form

```math
F(x_1,x_2,x_3)=g(x_1)\lor g(x_2)\lor g(x_3).
```

For one trial with a single NOT let $`r_i`$ be its NOT input, or zero if absent, and $`y_i`$ its output. Both $`r_i`$ and the two cuts summing to $`r_i+y_i`$ are positive at cost $`O(u_i+1)`$ for a trial of size $`u_i`$. For example, the first odd cut is the OR of the NOT input with the output frozen at NOT value one. The second is its AND with the output frozen at NOT value zero. Thus all the following tests charge the shared DAG size.

For a finite law with positive masses $`p_i`$ put

```math
U=\sum_i p_i r_i,\qquad Y=\sum_i p_i y_i.
```

Only $U$ and $`U+Y`$ need positive comparisons. Starting at the all-zero input, process the blocks in order, always fixing past blocks at no points and leaving future ones at zero. On the next block $F$ equals $g$. Let $l$ be $U$ just before varying the block. The test

```math
[U+Y\ge l+2/3] \qquad (5)
```

accepts every yes point since $`U\ge l`$. If it fails to recover $g$ exactly, fix any erroneously accepted no point. Since $`Y\le1/3`$, it raises $U$ by at least $`1/3`$.

Three failures force $U$ to go from zero to one in steps of exactly one third. The NOT inputs are individually nondecreasing, so the sets of draws whose NOT input changes at the three steps partition all mass into **three exact thirds**. This conclusion needs the same draw indices throughout. A law admitting a subset of mass one third need not admit this partition.

Consequently, if there is no such partition, **one** of the restricted tests (5) computes $g$ exactly. For $H$ equal choices with $`3\nmid H`$, the test sorts $`2H`$ positive bits at a fixed threshold. We obtain

```math
M(g)\le O\left(\sum_{i=1}^H (u_i+1)+H\log^2(2H)\right). \qquad (6)
```

Equivalently each failed block costs at least $`H-2\lfloor H/3\rfloor`$ units in the unnormalized count when using the integer yes threshold $`Hl+H-\lfloor H/3\rfloor`$. Three failures are then impossible. The exact test (5) also works by the partition argument. No estimate of the form “approximate thirds” is sufficient for equality. The [Lean check](Dyadic.lean) treats the integer rule.

Suppose $`M(g)`$ exceeds the gate bound for each such test, including its strict variant. Every sequence of failures can then be extended through all three steps. On each of the three chosen no points the error probability is exactly $`1/3`$. On each of the same slices the strict comparison $`[U+Y\gt l+2/3]`$ rejects all no points, since a no point raising $U$ by more than one third would make the remaining failures impossible. It must miss some yes point. That point has $`U=l`$ and $`Y=2/3`$. Thus even unrestricted real weights cannot give uniformly better success on either side within that cost bound.

## Number of distinct circuits

Merge identical choices before applying (5). Write $t$ for the support size. If these masses do not split into thirds, then even for arbitrary real probabilities

```math
M(g)\le O\left(\sum_{i=1}^t(u_i+1)+t^2\log^3(2t)\right). \qquad (7)
```

Here is the gate count. A monotone weighted threshold on $`d=2t`$ indicator bits admits nonnegative integer coefficients and threshold of $`O(d\log(2d))`$ bits. For a nonconstant test, impose a unit positive margin between the two classes by scaling and placing the threshold in their gap. Use linear inequalities $`a\cdot x-T\ge1`$ on yes words, $`a\cdot x-T\le-1`$ on no words and $`a,T\ge0`$. The resulting nonempty polyhedron has a vertex, for example by minimizing the sum and selecting a vertex of the compact minimizing face. Cramer's rule on independent tight rows, clearing the common denominator, gives integers bounded by $`(d+1)!`$. This argument also handles the strict test.

Choose a power of two strictly larger than all integer weights and the threshold. Add the difference between this power and the threshold as a constant to the input sum. Process binary columns from low to high. Supply one copy of each bit having a one coefficient in the current column, the constant bit, and a unary vector of incoming carries. Sorting and taking every second output gives the unary carry to the next column. Each column has $`O(d)`$ wires because taking half keeps the carry bounded by $`d+1`$. The final nonzero carry gives the result. Binary sorting costs $`O(d\log^2(2d))`$ gates per column. This proves (7). See [Beimel and Weinreb, Claim 2.2 and section 2](https://www.cs.bgu.ac.il/~beimel/Papers/monoCCC.pdf#page=3) for the integer weight and power-of-two method.

With draw sizes $`u_i\le s^{1+o(1)}`$ in the family below, (7) requires $`t\ge s^{1-o(1)}`$ unless the masses split. Thus even a very long finite fair tape cannot suffice by merely changing the frequencies of a short list. If the original random source has atoms that cannot be split into thirds, neither can any merging of them. Conversely a partition permits the three-row construction of [the counting argument](capacity.md), with no new randomness. For example, weights $`(1/3,1/4,1/4,1/6)`$ allow a third but no partition. The law $`(1/3,1/3,1/6,1/6)`$ suffices. Both have maximum atom one third.

## Saturation on common input sets

In fact the equality is typical on suitable sets fixed **before** the simulation. Let $C$ bound the size of (5) and its strict variant on any slice and put $`\rho=(m+1)(C+1)/M(g)`$ on $m$ bits. Assume $`\rho\lt 1`$. There are sets $X$ of minimal yes points and $Z$ of maximal no points of $g$, independent of the simulation, with the following property.

Draw a uniform point of $X$ and one of $Z$ independently for each block. With probability at least $`1-24\rho`$ the following holds simultaneously for **every** choice of a block and of which other blocks are at their sampled no points, the rest at zero. Starting with that block at zero, inserting its sampled yes point leaves every positive-mass NOT input unchanged and gives exactly $`2/3`$ probability of output one. Inserting its sampled no point instead raises $U$ by exactly $`1/3`$ and gives exactly $`1/3`$ probability of output one.

Use [the common-set bound (9)](../neg-share-eliminate/restriction.md) at `b324db8a895f2e73ae287de5ba46b7959a931809`. For completeness, start with all maximal no points. As long as a positive upper approximation of size at most $C$ rejects a fraction greater than $`\rho`$, discard its rejections. If the set empties, AND all these upper approximations. The sum of the discarded fractions is bounded by the harmonic sum to $`2^m`$, at most $`m+1`$. Hence the cost, charging $`C+1`$ per approximation, is strictly below $`M(g)`$, impossible. The remainder gives $Z$. The dual procedure gives $X$ on which positive lower approximations accept at most a fraction $`\rho`$.

On each of the twelve slices, conditional on the other no points, (5) is an upper approximation. With total exception probability at most $`12\rho`$ it accepts all indicated no points. They then realize failures in every block order. On every reachable prefix the strict test is a lower approximation by the continuation argument above. Conditional on the no points, it misses all twelve indicated yes points with further exception probability at most $`12\rho`$. Equality for $U$ on a yes point now forces equality for each individual rank by monotonicity and positive mass. The exceptional samples may depend on the simulation.

## A family of increasing outputs

Use [the log-size comparison, (3)–(5)](../neg-share-eliminate/price.md) at `b324db8a895f2e73ae287de5ba46b7959a931809` with branching two. Its external input is [Cslib Frontier, degreeThree_lower_bound](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/LowerBound.lean#L81-L107). This uses nonuniform hosts with up to three edge slots per left vertex. See the [HOST audit](../neg-host/audit.md) at `bf6b132256758aaf731d17ec3d3ff73bc102461d`. We need the following output of that argument.

* For unbounded $K$ there is an increasing $g$ on $`m=K^{o(1)}`$ inputs with $`M(g)\ge K^{2-o(1)}`$ and a score $`2v+g`$ of width one whose cuts cost $`O(K)`$ each.
* Briefly, recursively bisect the $`m+1=2^j`$ weights of the sparse hard function. Clip it to zero below a given interval and one above. Along the path following the most expensive child, the logarithm of positive size floored at $`j^2`$ goes from at least $`cm`$ at the root to $`j^2`$ at the leaf. On one layer negated literals can be simulated by thresholds of all other bits, so the leaf cost is polynomial. The geometric mean of successive parent-to-child ratios of these floored logarithms is at least $`(cm/j^2)^{1/j}=2-o(1)`$. At a qualifying step take $`\log_2 K`$ equal to the child's floored log cost. The parent exceeds the floor. Its clipped function is $g$, the split threshold is $v$, and the two child functions are the odd cuts. This is also the simpler estimate in the [05:35:58 report](../../reports/2026-12-26-053558-budgets.md) at `39a749fa557adc6a4dbce8d6ce664a6619f52f52`.

On the three blocks take $`V=v_1+v_2+v_3`$. The even cuts of $`2V+F`$ are counts of the $`v_i`$. Its odd cut at $`2j+1`$ is

```math
\bigvee_{i=1}^{3}\left[(v_i+g(x_i))+\sum_{a\ne i}v_a\ge j+1\right].
```

The two odd cuts on the individual block count $`v_i+g(x_i)`$. Thus all seven cuts have cost $`O(K)`$ and width three gives the exact two-NOT source by bisection, at cap $`s=\Theta(K)`$. This also gives the three equally weighted one-NOT draws at cost $`O(s)`$. The source and all those draws may share an arbitrary amount of internal positive computation.

Now (6) proves (4). If $`H\ge s^2`$ the result is immediate. Otherwise the sorting factor is $`s^{o(1)}`$, independent of the varying bit cap. For the polynomial-source version discard irrelevant inputs by restriction and add fresh inputs required by conjunction until the length is $`N=\lceil(2s)^{1/a}\rceil`$. This adds $`O(N)`$ gates and preserves every remaining dependency. The old function is recovered by fixing all fresh inputs to one and ignoring discarded coordinates, so the lower bound is unchanged. The source cap is eventually at most $`N^a`$ and $`s=\Theta(N^a)`$.

Thus the three-block example separates the two cost models even though there are no falls of the target on **any** input chain. The general polynomial question at small bit caps is [equivalent to eliminating the last NOT](coins.md).
