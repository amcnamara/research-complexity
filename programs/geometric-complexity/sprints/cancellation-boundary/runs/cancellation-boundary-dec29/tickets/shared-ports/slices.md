# The same price probes on two and three interactions

We use the [mixed configurations at the starting revision](https://github.com/amcnamara/research-complexity/blob/f912ae246ad7765b88905ca8f86444903dc6d1a4/programs/geometric-complexity/sprints/cancellation-boundary/EXPERIMENT.md#the-intermediate-experiment) directly. No manifold, hardness or compiler premise is needed. Write $K$ for the hull of these configurations with the indicated products. A **probe** varies the price of one specified own-exit flag. Other coordinates get one fixed objective $\theta$. If $P$ inserts the prices on the chosen coordinates, the observed value is

```math
f(p)=h_K(\theta+Pp).
```

Here an alternative may maximize over all its own port choices. The [table test](exchange.md) prescribed every flag. A table bound alone does not imply a probe bound.

## Two ways to expose independent segments

We use $g$ equal-size blocks of $k$ probes, $u=gk$ prices in total. The letter $r$ counts displayed third interactions used by the test. Round the number of bit labels up to a positive multiple of four and give unused coordinates zero score. Rows and designated ports stay in their original positions. All conditions below are implemented by objective coefficients. In particular $`|x-y|=x+y-2xy`$ on flags.

**Disjoint triples.** Here $k=3$, $g=r$. Probe all three own-exit flags of each bit. Give the fixed score $`-\sum_{i,j}|x_i-y_{ij}|`$ where $`y_{ij}`$ denotes the own exit at port $j$ of bit $i$. Every word of probe flags is feasible independently. With $p$ near zero, each block has two tied choices at zero, all zero or all one. This is the price version of the table test. No row restrictions enter this slice.

**Chains.** Now $k$ is odd and at least three, $r=u=gk$. Probe **only** the third own-exit flag at each of the $r$ bits. These flags exist in both projections. Split the bits into chains of $k$ consecutive labels. On each chain link the second row of a bit to the first row of its successor. Linked rows are disjoint. For each linked row forbid every option except its own exit and the specified row pair. Give each forbidden indicator a penalty $r+1$, counting an edge once if both ends forbid it. Give the first two ports per bit penalties $`(r+1)|x_i-y_{ij}|`$ and the third a penalty $`|x_i-y_{i3}|`$. Subtract all penalties from the score.

Fix any third-flag vector $y$. The strong conditions can all hold with every bit zero, all links paired, unlinked first and second rows using other exits, and the third rows using own or other exits as requested. Spare rows can always exit. This costs at most $r$ independently of $p$. Hence any violated strong condition loses strictly even for unbounded signed prices. In the absence of strong violations, each link uses its pair or both own exits. The bit is therefore constant on each chain. Both choices extend to every $y$ by the same rule, using own exits on unlinked first and second rows for a one bit. This proves both inclusions, including ties after forgetting unused choices.

For **either** slice the exact value is a sum of independent block values

```math
f_i(p_i)=\max_{x\in\{0,1\},\ y\in\{0,1\}^k}
\left(p_i\cdot y-\sum_{j=1}^k |x-y_j|\right).
\qquad (1)
```

Writing the fixed objective requires $`O(r^2)`$ coefficients of $`O(\log(r+2))`$ bits in the mixed coordinates. Scan row pairs, exits, bits and displayed interactions once to print it. Mask prices below have constant-size entries before scaling. The identity $`2xy=x+y-(x\oplus y)`$ preserves the entire objective with the singles present. Equivalently use XOR itself for each disagreement. Pull back the price map as well as the objective under any change of presentation.

## Which tied directions can be requested?

A mask $`m_i`$ is a nonzero binary vector on block $i$ with an even number of zeros. For disjoint triples we need only the all-one mask. Chains admit all $`2^{k-1}`$ such masks. Set prices $`b_i`$ to zero on ones, $+2$ on half the zeros and $-2$ on the other half in index order. For fixed $x$, each zero-price position takes $x$, each positive position takes one and each negative position takes zero. The opposite pins ensure the same value for either $x$. Either choice is strict at each individual position given $x$, with margin at least one. Consequently for $`\|v\|_\infty\lt1`$, writing $`w_i`$ for the indicator of positive pins,

```math
f(b+v)=f(b)+\sum_i w_i\cdot v_i+\sum_i\max(0,m_i\cdot v_i).
\qquad (2)
```

Thus a price perturbation annihilating every $`m_i`$ preserves all independent ties. On the price coordinates the exposed face is a translate of the product of the segments $`[0,m_i]`$. Nonzero masks make all $`2^g`$ choices distinct. In (2), any $D\gt0$ may scale both $\theta$ and $b$ with perturbations of norm less than $D$, multiplying the constant by $D$ and leaving the two slope terms unchanged.

## Controls on exactly these prices

**Two interactions.** Delete the third disagreement from each fixed score. In the disjoint test the third flag is free, while the first two have the four-valued table of the [two-port control](exchange.md#the-table-and-the-allowed-witnesses). The optimizing response uses one matching with probe prices on vertex saturations. In the chain test all third flags are free and independent, giving $`\sum_i\max(0,p_i)`$ over the probed bits. One private edge per probe suffices, with the price paid on one endpoint's saturation.

There is a more general control for the chain probes. Fix *any* other signed objective on the two-product projection. Eliminate each bit at fixed exits as in the [opening calculation](https://github.com/amcnamara/research-complexity/blob/f912ae246ad7765b88905ca8f86444903dc6d1a4/programs/geometric-complexity/sprints/cancellation-boundary/EXPERIMENT.md#two-interactions-per-bit). Its two-flag table is independent of the third prices. Require all real rows covered, with ordinary pair edges, and private neighbors for exits. Add the constant and absorb the two unary terms into the designated exit weights $l,r'$. For their joint difference $\Delta$, set the two private prices to $`l+\min(0,\Delta),r'+\min(0,\Delta)`$, add one shared dummy at prices $l,r'$, and add the parallel pair option of weight $`l+r'+\Delta`$ decoded as both exits. Keep the actual row pair distinct. For one exit the dummy attains its unadjusted value. For two, the best of separate and joint edges gives precisely the desired sum. No other bit shares these two rows. Third own exits still use private leaves, so each variable price is just a saturation price on its leaf. This gives one graph with $`O(m_{\rm bits}^2)`$ edges and vertices for $`m_{\rm bits}`$ bit labels. Integer input coefficients of at most $B$ bits give $`O(B+\log(m_{\rm bits}+1))`$ bits including the summed constant. Tied original optimizers have optimal encodings and any winning matching decodes to an optimizer with a maximizing choice of the eliminated bits. Dummy multiplicities can differ.

**Arbitrary edge prices defeat the obstruction.** For (1) use one bipartite perfect matching per block, taking their disjoint union as one graph. On directed labels $s,t$ and $`v_{x,j}`$ for $`x\in\{0,1\}`$, $`0\le j\le k`$, put these arcs.

* Add $t\to s$, both $`s\to v_{x,0}`$ and both $`v_{x,k}\to t`$ at zero.
* Add a zero loop on every $`v_{x,j}`$.
* For $`1\le j\le k`$ add two parallel arcs $`v_{x,j-1}\to v_{x,j}`$, one for each $`y_j`$, priced $`p_j y_j-|x-y_j|`$ in this block.

Replace an arc by the edge from the tail's left copy to the head's right copy. A perfect matching is a directed cycle cover. It must use the return arc and exactly one whole chain, with loops on the other chain. Its parallel choices recover exactly one pair $(x,y)$ in (1), and conversely. This preserves all tied pairs and requires $4k+8$ vertices and $6k+7$ edges per block. Multiply only the fixed costs by $D$ for the scaled test. Each edge uses at most one probe. The graph, integer map and coefficients take $`O(u\log(u+D+2))`$ bits in sparse encoding. It works for the specified slices only.

The same escape gives a small ordinary lift of the score data on the slice. Keep the probabilities of the two branches, summing to one. For each branch and position split its probability into two nonnegative portions for the two choices. Any such marginals are realized by independent choices conditional on a positive-probability branch. Zero branches contribute nothing. Summing their weighted scores and flag contributions gives the convex hull of the affine forms in (1), using $O(u)$ inequalities. Hence a conversion of arbitrary cheap lifts to few vertex-priced graphs, even just on these test functions, would fail.

Adding a common sum of segments to both sides keeps this counterexample cheap. On the matching side use one disjoint optional edge for each segment, with the corresponding affine price difference and a translation in the constant affine term. On the lift side each segment costs one interval and its linear map. No assertion here constructs a pair on the full three-interaction hull.

**Why the change matters.** A single alternating cycle can change many priced edges, even if each edge carries only one probe. Every vertex remains saturated in the perfect-matching example. This is exactly where the endpoint argument loses the changed price directions. Even for the original [flag table](exchange.md), reading a word by a free affine map on chosen edges would allow one mandatory star center per triple with eight leaves labeled by the eight words and weighted by their values. Joining the stars disjointly realizes the table with one graph under that convention.
