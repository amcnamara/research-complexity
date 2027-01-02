# Local completions can agree and still miss the only negative cut

ADVERSARY · [transfer](../../../../../../OBLIGATIONS.md) · author candidate on the [binary promise](../../../../MODEL.md#the-registered-test). This is a failure of combining necessary tests. All the tests below can use the **same moments**, including overlapping entries, and every indicated local completion can be required simultaneously. There is still no genuine full law.

## Three neighboring arrays

Partition the $k=3r$ labels into $S,T,B$ of size $`r\ge4`$. Use $`J_A=|A\cap S|`$, $g(j)=(j-1)(j-2)/2$ and $`v_A`$ the pair indicator of mask $A$. For distinct $`a,b\in S`$ and distinct $`f,h\in T`$ use the two swaps $`f\to a,h\to b`$. Subscripts denote the swaps applied. Write

```math
 M=\delta_T-\delta_{T_1}-\delta_{T_2}+\delta_{T_{12}},\qquad
 \Delta=M[v_A]=e_{ab}+e_{fh}-e_{ah}-e_{bf}.
```

This preserves mass and every singleton. Write $`V=\sum_{J_A=1,2}v_A`$. For each $`8\le l\le dJ-k-2`$ let $`K=2^l`$ and use

```math
                  Y^0=KV,\qquad Y^\pm=KV\pm\Delta .
```

All entries are positive and all three arrays have the same mass $`m=K\#\{A:J_A=1,2\}`$ and singleton readings. Adding $M$ to the counting law of weight $K$ per tight mask gives a genuine law for the plus input. On $S$ the three unnormalized losses are $0,+1,-1$, so the normalized gap goes down to $1/m$. For example, start with fields $`(Y^0_e+2,2)`$ and increment the appropriate field once on each changed edge. Each neighbor has Hamming distance four from the tie. These fit since $`V_e\le2^k`$. All statements about decoded data hold with any cancellations.

Every other cut $U$ has positive loss on all three.

* If $U$ contains at least three labels outside $S$, include three of those in a one-hit mask.
* Otherwise if $U$ misses a label of $S$, take that label and $r-1$ outside $S$ avoiding $U$.
* In the remaining case $U$ contains $S$ and an outside label. Include two from $S$ and one such label.

Each gives a tight mask for $S$ with loss at least one on $U$. The change on $U$ has magnitude at most four by the [edge formula](views.md#one-unit-from-the-face).

## One set of moments for all tests

Start with the weight $K$ on each tight mask and subtract $M$. Add the following corrections. For each $`j=128i^2\le r`$, $`i\ge1`$, select $j$ distinct removals in $T$, $j$ distinct additions in $S$ and a bijection, independently uniform for the two sets and uniform conditionally for the bijection. Write $A$ for the result of all swaps, now indexed from one to $j$. Add the **average** of

```math
 a_j\left(\delta_A-g(j)\delta_T
                 +(j-2)\sum_i\delta_{T_i}
                     -\sum_{i\lt h}\delta_{T_{ih}}\right),\qquad a_j=16/j^3 .
```

For any fixed swaps the bracket kills every polynomial of degree at most two in the swap bits. On one and two distinct bits the readings are $1+(j-2)-(j-1)$ and $1-1$. On constants the reading is $`1-g(j)+j(j-2)-\binom j2`$. All vanish. Label indicators are affine in the swap bits. Thus the resulting signed measure $Q$ has mass $m$ and exactly the prescribed pairs $`Y^-`$. Divide by $m$ for normalized readings.

Its sole negative atom is $T$, of magnitude $`1+\sum_j a_jg(j)\le9/8`$, since $`\sum_j 1/j\le1/64`$ by summing the inverse squares. Every tight atom has weight at least $`K-1-\sum_j a_j\binom j2\ge128`$. Every high layer contributes $`a_j`$ times its uniform law of swaps. These are finite exact averages. Polynomial work to list the resulting masks is neither assumed nor required for this counterexample.

### Exact local completions

Choose **any** two legal swaps out of $T$ into $S$ as above, independently of the original choice, and denote their trade by $M'$ with pair vector $`\Delta'`$. Then $Q+2M'$ is nonnegative everywhere and has unchanged mass. Its pair array $`Y^-+2\Delta'`$ is integral and fits the fields. For **every** statistic $p$ with $M'[p]=0$ it gives exactly the same reading as $Q$. Thus an entire view of such statistics comes from a single genuine law. This includes all the following in one view.

* All singleton readings and all pairs outside the four changed edges. Keep the exact original bits on these pairs in the completion, even with cancellations.
* Every function on the labels avoiding the two labels of the first swap, and every function avoiding those of the second. This follows by differencing first in the ignored swap.
* All linear combinations of the above and any other function with zero mixed difference on these four masks.

For example, for each set of at most $r-2$ labels one can keep every incident edge at once, by choosing both swaps outside that set. The local laws may be different, but their displayed moments all coincide with the one $Q$. Even requiring agreement on all linear combinations common to two such views does not help. Requiring a **single nonnegative law** would fail, as the loss on $S$ shows.

Here is a quantitative consequence even for arbitrary nonlinear checks of visible bits. Fix $`\epsilon\gt0`$. Take a fixed menu of $`\exp(o(k))`$ views, each omitting at least $`\epsilon d`$ pairs entirely. Give every view the mass and all singletons. There is one placement of $S,T,B$ and one forbidden input on which every view has such a genuine completion. Thus a conjunction of checks accepting all genuine projections, even augmented by the shared moment checks below, cannot separate. The menu must have size $`\exp(\Omega_\epsilon(k))`$ in this model.

Indeed every omitted graph contains $`\Omega_\epsilon(k)`$ vertex-disjoint four-cycles. Deleting four vertices costs at most $4k$ edges, and a graph without a four-cycle has $`\sum_v\binom{\deg v}2\le\binom k2`$ by counting common neighbors, hence $`O(k^{3/2})`$ edges. Color each label independently with three equiprobable colors. Each cycle in cyclic order has probability $1/81$ of colors $S,S,T,T$, giving the four changed edges of a trade. These events are independent on the disjoint cycles within each graph. Conditioning on balanced sizes costs a factor at most $`(k+1)^2`$, since the balanced counts maximize the multinomial probability. A union bound proves the claim. The menu is fixed before placement. Joint computations reading different views together or selecting them from the entire array need a separate argument.

### Proper laws and recursive consistency

Every membership pattern on at most $r-1$ labels has nonnegative weight. If compatible with $T$, some unpinned label of $T$ and some unpinned label of $S$ give a compatible one-swap mask of weight at least 128. Otherwise the negative atom is absent. Uniformly ordering the signed masks therefore gives honest, exchangeable, consistent prefix laws through length $r-1$. Each distinct prefix has weight proportional to the weight of its inclusion event. In particular up to $r-3$ revealed labels all residual pair laws are nonnegative and have the required mass, degrees and averaging identities by linearity. Zero-weight histories need no conditioning.

The first missing operation in the [conditioning argument](../../../../MODEL.md#conditioning-and-a-terminal-cut-test) is certifying **safe** children. Along any prefix drawn inside $T$, the conditional loss on $S$ remains negative. Before the common ordering factor and normalization the negative contribution has magnitude at least one, and the high layers contribute at most $1/8$. All tight contributions vanish. At length $r-2$ the remaining two labels of $T$ already have negative joint weight given that prefix. These failures agree with the exact recursion.

### Conditional squares on mask labels

Fix $`0\le t\le r-2`$. For every cylinder $E$ pinning at most $t$ label indicators, and every real polynomial $p$ on the mask indicators, one has

```math
 Q[\mathbf1_E p^2]\ge0
 \quad\text{if}\quad
 \deg p\le 1+u,\quad u\in\mathbb Z_{\ge0},\quad
 128u^2\max(1,2t)\le r .                                             \qquad (1)
```

This includes covariance after any such pins, and square degree of order $`\sqrt r`$ at the root. It is simultaneous for all displayed polynomials, even chosen after seeing the entire input.

It suffices to consider $E$ containing $T$. At each node $`j=1,2,128i^2`$ for $`1\le i\le u`$, use uniform $j$ swaps conditioned to avoid the pins. The mean $P(j)$ of $p$ is a polynomial of degree at most $1+u$ with $P(0)=p(T)$. Indeed after writing the monomials in removal and addition bits, selecting $q$ specified labels in one pool of size $n$ has probability $`\binom jq/\binom nq`$. The two pools are independent. Both have room for the nodes. At nodes one and two the positive measure on $E$ dominates 128 times this law, since each available atom has that weight or more. At a high node the dominated weight is at least $`a_j/2`$ by the union bound $`tj/r\le1/2`$ on hitting a pin.

For interpolation at zero the absolute coefficients at one and two are at most four and two respectively. Indeed the extra factors have product $`\prod_i(1-x/j_i)^{-1}`$ for $x=1,2$, where $`j_i=128i^2`$ and $`\sum_i x/j_i\le1/32`$. At a high node the absolute coefficient is at most $`8/j_i^2`$ since it equals

```math
 \frac{2}{(j_i-1)(j_i-2)}
 \prod_{1\le h\le u,\ h\ne i}\frac{h^2}{|h^2-i^2|}
 =
 \frac{2}{(j_i-1)(j_i-2)}
 \frac{2(u!)^2}{(u-i)!(u+i)!}.
```

Apply weighted Cauchy to the interpolation and Jensen on each layer. With $`Q_+`$ the positive part this gives

```math
 p(T)^2\le
 \left(\frac{20}{128}+\sum_{i=1}^u\frac{8}{j_i}\right)
 Q_+[\mathbf1_Ep^2]
 \le\frac9{32}Q_+[\mathbf1_Ep^2].
```

Multiplication by $9/8$ still leaves a coefficient below one, proving (1).

## Scope and checks

The obstruction concerns tests necessary for every generating law on their displayed projections, plus [proper slot extensions](../../reports/2027-01-02-proper.md) and (1). It gives no universal bound for a lift that couples the views. Checking the particular $S$ directly would find this violation. The [proper-slice result](../../reports/2027-01-02-proper.md) transfers the entire grid and supplies uniform support, stronger in those respects. Here one signed extension additionally works for all the indicated completions and pinned squares at a unique unit violation. Compare the [interior correction failure](../cc-design/correction.md). The interpolation follows the square-spaced nodes in [the word-side stability argument](../cc-moment/stability.md) and [the rational argument](../cc-rational/blocks.md). Here the variables are **mask** bits, the input is forbidden, the pair readings must stay integral and the tests share one set of moments. No claim of priority for the interpolation method is made.

Run `python3 -B repairs.py`. At $r=4$ [the exact check](repairs.py) covers 4,096 cuts, 299 pin sets, the potentially signed affine moment matrices through two pins and 72 repairs. It also checks 902 interpolation identities through $u=40$ and the layer bounds by rational arithmetic. Full asymptotic reasoning is by hand. The test does not enumerate a high-dimensional moment matrix.
