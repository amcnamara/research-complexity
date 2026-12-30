# A counting budget for all gates that can be assigned

**Signed · author control.** In [the original product](product.md), the gates that can ever be assigned across **all** references include $et$ unary hinges. Here all possible assignments and their active common computation fit inside $`O(D\log D)`$ physical maxima even at balanced sizes. The best advantage is still $`\Theta(1/\sqrt l)`$. The rest of the graph is essential to the example and costs $`\Theta(n^4)`$ at these sizes. This separates what is visible on the assigned gates from the cost of correcting all the other entries of [(8)](advantage.md).

The construction uses the dyadic interpolation of a quadratic. Compare [Yarotsky, Proposition 2 and proof](https://arxiv.org/pdf/1610.01145v3#page=7) for the iterated fold, and [Beach, Hildebrand and Huchette, Theorem 2](https://arxiv.org/pdf/2011.08823v2#page=13) for the reflected Gray code on intervals of the mixed integer formulation. We need the adjoint on **each switched comparison**, including after simultaneous changes, and an exact all-price identity for the product. Here is a direct derivation.

## One integer multiplier on an open region

Use the margin, markers and shared offsets of [(5)](product.md), retaining $`r_a,s_b`$ but replacing both lists of unary hinges. For count cap $t$ let $M$ be the smallest power of two at least $t$. For input $y$ define a function $`F(y)`$ by the following triangular graph, visiting $`h=M,M/2,\ldots,1`$ once in order. Start with $`y_M=y`$.

```math
       z_h=[y_h-2hL]_+,\qquad y_{h/2}=y_h-2z_h,\qquad
       F(y)=\sum_h(2h-1)z_h.                                                \qquad (40)
```

The final update is unused. For $`L\gt0`$ this is the piecewise linear function $`\sum_{j=1}^{2M-1}[y-2jL]_+`$. Indeed folding about $`2ML`$ gives the sum with breakpoints strictly below the fold on the left. The slopes on the right are $`2M-1`$ minus the reflected left slopes, and the value is continuous. Induct from $`M=1`$.

For an offset $r$ representing $RL$, with integer $`0\le R\le t`$, use the signal

```math
    y^0=(2M-1)L+2r,\qquad
    H_t(r,x)=F(y^0+x)-F(y^0)-(M-1)x .                                      \qquad (41)
```

The interval of $`y^0`$ has slope $`M-1+R`$. Thus $`H_t(r,x)=Rx`$ for every $`|x|\lt L`$. The two lists of hinges in (41) have identical strict signs there. All reverse contributions to the common offset and to $L$ cancel, including the contributions from every threshold in (40), because both evaluations use identical linear pieces and the same source signals.

In (5) take $`y_{ab}=H_t(r_a,x_{ab})`$ and $`z'_{ab}=H_q(s_b,y_{ab})`$, with the appropriate power of two for each cap. Whenever $`\mu\gt0`$, both uses of (41) meet the strict margin since $`t|x_{ab}|\lt L`$. Hence $`W'=W`$ there. The clamp remains equal to $W$ on all prices. This preserves all the original support, tie, penalty and actual-continuation guarantees of [(1)–(5)](product.md). Baseline evaluations $`F(y^0)`$ can be shared for each column within each bank. Define $`d_t=1+\lceil\log_2 t\rceil`$ and likewise $`d_q`$. The **total** count is

```math
       G=3de+e(d_t+d_q)+O((t+q)m+e+d+t).                                   \qquad (42)
```

The second term counts every data-dependent fold comparison. The error term includes the shared baselines, markers, margin, clamp and address readout. The first term pays for all the tetrahedra. The common computation $`W'`$ and all its ancestors cost only $`O(D\log D)`$ at balanced sizes. Data-independent helpers continue to use the same signals in the two evaluations. The statement here concerns the displayed wiring with free affine fan-out. The separate [rewiring theorem](rewiring.md) holds for the original modified unary graph.

## The unique assignment and the joint reading

On the grid $`y=(2j+1)L`$ for $`0\le j\lt 2M`$, let $`\theta_h(j)`$ be the strict activation in (40), and $`d_h(j)`$ the incoming adjoint of that hinge in the evaluation of $F$. They are unchanged under a perturbation of magnitude less than $L$. Two facts follow by induction.

* Two successive intervals with common boundary $`2jL`$ differ in exactly the bit $h$ equal to the largest power of two dividing $j$. The first fold changes at $`j=M`$, with the two neighboring grid points folding onto the same point. Elsewhere the next boundary index is $j$ on the left and $`2M-j`$ on the right, with the same power of two dividing it.
* Every $`d_h(j)`$ is an odd integer between one and $`2h-1`$. Indeed it is $`2h-1`$ minus twice the slope of the remaining folded sum in its own input. That slope is between zero and $`h-1`$. At the two neighbors of a switch of bit $h$, the next folded input lies in the last interval of the smaller problem, so the slope is $`h-1`$ and the adjoint is **one**. At $`h=1`$ use zero for the empty slope.

As in [the actual calculation](advantage.md#slots-and-mixed-changes), only the first data bank can calibrate. The second bank depends in reverse only on the right count and transmits $`T_b`$ to the first. Baseline copies have zero forward slope. Local tetrahedra still have zero own calibration at every address, and their other calibrations vanish because one of the two rows is missing. The reverse contributions of interior helper ties vanish. Every actual backward slot still lies on one fixed line.

For fixed $ab$ write $`R=R_a^0`$, $`j_0=M-1+R`$, and let a matched left bit change its count by $`\delta\in\{1,-1\}`$. The only assignable label is the switching $h$ from $`j_0`$ to $`j_0+\delta`$ in (40) for $ab$. Before this hinge every fold has derivative of absolute value one in $`x_{ab}`$. Its calibration is $`\tau_p=1-2C^0_{jb}`$ in destination notation, since the incoming adjoint of the switched hinge is one times the right count. Its forward row is consequently $`-\delta e_{ab}`$ by (8). The two possible count neighbors, if present, give different hinges by the power-of-two rule.

Thus the entire union of assignable gates over all references, matchings, subboxes and incident words uses at most $`ed_t`$ physical labels. On a joint subset of size $s$ in one such group of assignments, put

```math
       I_\delta(s)=
       \mathbf1_{\{\theta_h(j_0+\delta s)\ne\theta_h(j_0)\}} .
```

By the selected slot rule, the actual mixed reading in every coordinate is

```math
           I_\delta(s)d_h(j_0+\delta s)\sum_{p\in S}\tau_p .
```

In particular the positive odd multiplier has no effect on the threshold. The auxiliary section obtained by resetting unused rows again gives perfect readings at the same single-pair calibrations. All these differences are in the common raw kernel as before.

## Optimizing every choice

In a group of size $k$ with $r$ positive right signs, let $`a,b`$ count the selected positive and negative signs. For a feasible group write

```math
 \begin{aligned}
   w_{ab}&=2^{-k}\binom{r}{a}\binom{k-r}{b} I_\delta(a+b),\\[0pt]
   D_\delta(k,R)&=\max_{0\le r\le k}
        \left\{
        \left|\sum_{a\gt b} w_{ab}(2a-r)\right|
        +\left|\sum_{b\gt a}w_{ab}(2b-(k-r))\right|
        \right\}.                                                        \qquad (43)
 \end{aligned}
```

Use $`D_\delta(0,R)=0`$ with no neighbor required. The sums range over the two binomial supports. The two terms are the advantages summed over each sign class. Indeed for a uniform bit $X$ and binary prediction $Y$ the advantage is $`\mathbb E[(2X-1)Y]`$. By symmetry all predictions in a sign class have equal advantage and reversal negates it, explaining the absolute values.

The exact best average is

```math
        \Gamma_l^{\rm fold}
             =\frac1l\max_{\substack{0\le k\le l\\[0pt] l-k\le R\le t-k}}
                  \big(D_+(k,R)+D_-(l-k,R)\big).                          \qquad (44)
```

All indices are integers. There are $k$ zero left bits among the matched positions and $`l-k`$ ones. Unmatched positions realize every displayed $R$. Use the maximizing split, count and right signs in every column, which is possible because matched right rows are distinct. This realizes the upper bound simultaneously at all data positions.

For any sign class of size $r$ the common prediction or its reversal contributes at most half the mean absolute value of $`2a-r`$, since that variable has mean zero. Its second moment is $r$, so the bound is $`\sqrt r/2`$. There are at most four classes including both directions. Cauchy–Schwarz gives an upper bound of $`\sqrt l`$ in the numerator. Conversely take $`R=0`$ and all left flips positive. The first fold switches and stays switched on every nonempty subset. The threshold is exactly the one in [(10)](advantage.md), so

```math
                F_{\rm score}(l)/l\le\Gamma_l^{\rm fold}\le 1/\sqrt l ,
```

where $`F_{\rm score}`$ denotes the binomial score $F$ of [(7)](advantage.md). This proves the claimed order. [The exact checks](checks.py) give $`81/512`$ at $`t=l=8`$, compared with $`3/16`$ for the unary graph.

## Why the cost outside the test matters

There is an independent span check on the accounting. For **any** graph with [(8)](advantage.md) and one fixed affine line per participating slot modulo separate terms, the anchored differences in that slot span at most one dimension. The full observed span is $de$ by the single-pair units. Thus $`G\ge de`$ in this subclass, as in [the parent dimension test](https://github.com/amcnamara/research-complexity/blob/c4af289580a0276041083cf577ecb2ca30b82225/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/two-changing-banks/crossed.md#charges-that-survive-arbitrary-redesign). In the folded example all first-bank assigned labels together can span at most $e$ dimensions in (8), since they share the all-ones output direction. The other labels must pay at least $`(d-1)e`$. At balanced sizes (42) is within a factor $`3+o(1)`$ of optimal among graphs with this single-line property.

The optimized reading obstruction and the small size of the assigned part use no span argument. The last comparison explains why keeping only this part misses the cost. A polynomial number of possible lines allows far larger individual spans. The full balanced counting question for those graphs remains open.
