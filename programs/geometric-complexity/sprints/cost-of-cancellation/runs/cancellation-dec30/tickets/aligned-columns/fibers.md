# How much of the orders must off-column cancellation remember?

**Signed · stronger work bound.** This removes the sparsity assumption from [the common correction argument (5)](groups.md#a-common-correction-space). Corrections by any number of exceptional gates disappear between orders with the same exceptional signs. The independent orders still have many different column readings on any large set left by that restriction. This also gives a necessary dimension for the span of the **whole-gate** off-column matrices, even for graphs of arbitrary width.

## From one record to a work inequality

Take one graph and any compatible choices in [the scalar test](groups.md#responses-from-one-actual-graph). Use all independent orders from [ordered residuals (1)–(4)](../ordered-residuals/residuals.md) at `5c656217e2a859aea5b65923c7c8701a2c3900ef`, with $`t+p+q\le n`$, $`a=tp`$. Retain the literal right columns. A subfamily of $`(q+1)^a`$ orders suffices. Keep the right labels in the same order at each selector. Assign each left label independently a position $`u_{i l}\in\{0,\ldots,q\}`$, the number of right labels preceding it at selector $`i`$. Order equal positions by label. Then

```math
 A^j(u)_{i l}=\mathbf1\{u_{i l}\lt j\}, \qquad
 \lambda^j_u=(y')^\top A^j(u)x .
```

The powers-of-two probes distinguish all binary matrices in each column. At the matched block $`j`$ the total entry on an order pair $`(v,u)`$ is $`\lambda^j_u-\lambda^j_v`$. Every off-column entry vanishes in the total. Each individual slot is still a rank-one product or zero and vanishes on equal gate signs, even between different orders. The same graph and continuations are used at all columns.

Draw $`U`$ uniformly from this grid. Let $`Z`$ be **any** finite record of the order, chosen with knowledge of the graph, and $`h=H(Z)`$ in bits. For example use the signs of a subset of physical gates. On each nonempty fiber $`F_z`$ of the record take both row and column orders in $`F_z`$. Use any fixed linear groups of slot matrices on this fiber which reproduce the matched blocks. They may overlap, have arbitrary signed coefficients and change with $`z`$. They must work for every pair on the fiber. Define

```math
 B_z=\frac1G\sum_i c(s_i)
    \big(\mathop{\mathrm{rank}}K_i+\mathop{\mathrm{rank}}\mathrm{Off}(K_i)\big),
 \qquad c(s)=\max\{1,s(\log_2 3)/2\}.                                    \qquad (22)
```

Here $`K_i`$ is one group sum on this fiber, using $`s_i`$ physical gates. The ranks are joint over orders and columns. Gates whose signs are fixed throughout the fiber contribute zero and can be dropped. Then

```math
 \boxed{\displaystyle
 4G\,\mathbb E B_Z\ \ge\ a\big((q+1)2^{-h/a}-1\big).}                     \qquad (23)
```

At balanced sizes this forces $`G=\omega(D\log D)`$ if $`(1+\mathbb E B_Z)2^{h/a}=o(n/\log n)`$. If the product is polylogarithmic it gives $`G=\Omega(D^{3/2}/\mathrm{polylog}\,D)`$. More generally, if $`h\le (1-\epsilon)a\log_2(q+1)`$, bounded average cost forces $`G=\Omega(n^{2+\epsilon})`$ for fixed $`0\lt\epsilon\le1`$. A partition into groups with zero off-column sums has $`B_z\le 2\sum_i s_i^2/G`$. No grouping or extra readout is required of the graph. One can use any successful grouping as a proof about it.

## A projection bound on every fiber

Write $`\mathcal P_j(F)=\{A^j(u):u\in F\}`$ and take any nonempty subset $`F`$ of the grid. We claim

```math
 \sum_{j=1}^q\log_2|\mathcal P_j(F)|
       \ \ge\ \frac a4\big(|F|^{1/a}-1\big).                              \qquad (24)
```

For a random integer $`T`$ in $`\{0,\ldots,q\}`$ let $`S`$ be the sum of the binary entropies of $`\mathbf1\{T\lt j\}`$ for $`1\le j\le q`$. The vector determines $`T`$, so $`S\ge H(T)`$. For an integer median $`m`$, put $`M=\mathbb E|T-m|`$. The sum of the smaller probabilities of the two threshold outcomes is $`M`$, by summing the left and right tails at the median. Binary entropy dominates twice the smaller probability by concavity. Hence $`S\ge2M`$.

For $`M\gt0`$ compare the law of $`T`$ with the mass function $`r^{|k-m|}/(1+2M)`$ on all integers $`k`$, where $`r=M/(1+M)`$. It sums to one by the geometric series. Nonnegative relative entropy, directly from $`\ln s\le s-1`$, gives

```math
 H(T)\le \log_2(1+2M)+M\log_2(1+1/M)
             \le \log_2\big(\mathrm e(1+2M)\big).
```

Thus $`4S\ge 2^{H(T)}-1`$. Indeed up to four bits use $`2^x-1\le15x/4`$ by convexity on $`[0,4]`$. Above four bits use $`S\ge 2^{H(T)}/\mathrm e-1`$ and $`\mathrm e\lt3`$. The constant case follows directly.

Take $`U`$ uniform on $`F`$ for this paragraph only. Number its $`a`$ coordinates arbitrarily. By the chain rule for column entropy and by conditioning on all earlier positions instead of only their threshold outcomes,

```math
 \begin{aligned}
 \sum_j\log_2|\mathcal P_j(F)| &\ge \sum_j H(A^j(U))\\[0pt]
 &\ge \sum_{l=1}^a\sum_j H(\mathbf1\{U_l\lt j\}\mid U_{\lt l})\\[0pt]
 &\ge \frac14\sum_{l=1}^a\big(2^{H(U_l\mid U_{\lt l})}-1\big)
 \ \ge\ \frac a4\big(2^{H(U)/a}-1\big).
 \end{aligned}
```

The first exponential bound applies the scalar inequality for each history and averages by convexity. The second uses convexity over coordinates and the chain rule. This proves (24). For a box of consecutive intervals of length $`b`$ in each coordinate, even with different starting points, the sum on the left is exactly $`a(b-1)`$. Each coordinate is free at precisely $`b-1`$ thresholds. Thus the estimate is sharp within four for these sets. Such boxes can partition the grid when $`b`$ divides $`q+1`$. This is an adverse example for the projection estimate alone.

By [the code in (4)](groups.md#the-group-inequality), applied inside $`F_z`$ with no further exceptions, the left side of (24) is at most $`G B_z`$. The code at $`j`$ need only determine the column reading, so repeats in a column are harmless. Returning to the uniform grid, $`\mathbb E\log_2|F_Z|=H(U\mid Z)=a\log_2(q+1)-h`$. Average (24) and use convexity again. This proves (23).

On the repeated family (1), including the admissible dense bases and preimages, the same fiber argument instead gives $`G\,\mathbb E B_Z\ge q(a-h)`$ on uniform arrays. Each matched projection is injective there. A dense change need not preserve the zeros on the interleaved orders used in (23).

## A necessary dimension on whole gates

For gate $`g`$ define $`O_g=\mathrm{Off}(T_{g,1}+T_{g,2})`$ on the entire grid. Its entries have both column labels and both order labels. Let $`E`$ be **any** subset of gates with the following property. If two orders have identical ternary signs on $`E`$, then each $`O_g`$ is zero on all entries belonging to this ordered pair. It suffices to take gates spanning the $`O_g`$, since a gate with equal signs has zero crossed products in both slots. Even entrywise coverage of the nonzero entries by the supports of the $`O_g`$ in $`E`$ suffices. Let $`h_E`$ be the entropy of those joint signs.

On every fiber of these signs all exceptional slots vanish. Each remaining gate has zero off-column blocks in the sum of its two slots. The slots are disjoint on the forward side. If a slot has a nonzero forward factor then its sibling has zero forward factor at the same input. Thus the two slots vanish **individually** off the matched columns. Each slot is active in at most one matched column, by rank one. A nonzero forward entry at one column and a nonzero backward entry at another would give a forbidden off-column entry. [Fiber.lean](Fiber.lean) verifies this step for one slot, with the other following by swapping them.

Use each remaining slot as a separate group of one gate. This gives $`G B_z\le 2(G-|E|)`$ on every fiber. Consequently

```math
 \begin{aligned}
 8(G-|E|)&\ge a\big((q+1)2^{-h_E/a}-1\big),\\[0pt]
 |E|\log_2 3\ \ge\ h_E
     &\ge a\log_2\frac{q+1}{1+8(G-|E|)/a}.                              \qquad (25)
 \end{aligned}
```

In particular let $`b=\dim\mathop{\mathrm{span}}\nolimits\{O_g\}`$, taking $`E`$ to be any basis of gate labels. This counts independent **matrices** in the exact cancellation $`\sum_g O_g=0`$, distinct from the rank inside a matrix. If $`G=O(D\log D)`$, then

```math
 b\log_2 3\ \ge\ h_E\ \ge\ a\big(\log_2(q+1)-\log_2\log_2 q-O(1)\big).                             \qquad (26)
```

Almost all the information about the grid positions must be present on **every** such basis. The excess over counting cost follows whenever $`3^{b/a}=o(n/\log n)`$, or more generally $`2^{h_E/a}=o(n/\log n)`$. In particular $`b=O(D)`$ already forces cubic cost. These conditions need no restriction on the length, signs or magnitudes of the linear corrections. Applied to a basis of individual off-column slots, taking all gates represented there, this strengthens (5). In the repeated case it gives $`2(G-|E|)\ge q(a-h_E)`$ using the sign entropy in that experiment.

There is also a version for a partition of the gates into groups of at most $`k`$ gates each. Pick a basis of the **group** off-column sums, of size $`b'`$. Record the signs of all gates in these basis groups, of entropy at most $`k b'\log_2 3`$. On each fiber the other groups have zero off-column sums. Using them intact in (22) gives $`B_z\le 2k`$. Thus

```math
 k b'\log_2 3\ \ge\ a\log_2\frac{q+1}{1+8kG/a}.                         \qquad (27)
```

The partition is arbitrary, including one optimized after inspecting the graph. This argument permits large cancellations **inside** each group, hence does not require any bound on individual slot incidence or marked rank. Conversely, a graph may have a large independent set of off-column matrices. Equation (26) alone does not rule out counting cost.

## Coverage

The scalar sum in (24) uses the ordinal cumulative paired Shannon entropy, multiplied by the number of thresholds. See [Weiß, Entropy 24 (2022), 42, Section 2, cumulative paired Shannon case](https://www.mdpi.com/1099-4300/24/1/42) and [Klein, Mangold and Doll, Entropy 18 (2016), 248, Section 2.3](https://www.mdpi.com/1099-4300/18/7/248). The use here is a conditional lower bound on sizes of threshold projections followed by a physical gate charge. The entropy inequalities are derived above.

[grid.py](grid.py) checks (24) with integer arithmetic for all $`65{,}535`$ nonempty subsets at $`a=2,q=3`$, and the exact projection product on $`5{,}907`$ interval boxes. For two orders and two columns the script also enumerates the forward and backward support pairs with disjoint forward slots and zero off-column products. Of $`1{,}474`$ pairs, $`36`$ use two distinct matched columns across the two slots. These are abstract supports, with no claim that they all come from graphs. The factor two in passing from slots to gates accommodates this possibility.
