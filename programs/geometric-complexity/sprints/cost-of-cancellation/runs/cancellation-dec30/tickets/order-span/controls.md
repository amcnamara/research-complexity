# A full span in a small binary hull

**TENSOR · signed · author controls.** The [fixed surrounding maps](span.md) matter even when one minimum graph works on every price. Compare the [split graph of BRIDGE](https://github.com/amcnamara/research-complexity/blob/80d0df1767671facd1e319a1d6ae21d9fc8e574b/programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/ordered-residuals/controls.md) whose strict first layer followed by a tied readout misses almost all repeated maps. Here two strict layers before the tied readout can have **full order span**. We keep the same observation coordinates for the entire test.

## A product of boxes with exclusive options

Fix $`1\le k\le t`$ and divide $t$ options into $`b=\lceil t/k\rceil`$ nonempty groups of size at most $k$. Write $`d(i)`$ for the group of $i$. Independently for each $j$ among $q$ blocks, use $p$ data bits per group, one marker per option and one option bit per option. Denote their prices by $`x_{daj},u_{ij},Z_{ij}`$, respectively.

In a block the allowed words are zero, an option $i$ alone, or $i$ with its marker and any subset of its group's data. All unmentioned bits are zero. These are disjoint choices among points and ordinary cubes. The product is a tractable binary hull. The support on arbitrary real prices is exactly

```math
 S_{dj}=\sum_a[x_{daj}]_+,\qquad H_{ij}=[u_{ij}+S_{d(i)j}]_+,\qquad
 f=\sum_j \max\{0,\max_i (Z_{ij}+H_{ij})\}.                                \qquad (11)
```

Every tied option, either choice of a tied marker and all tied available data choices are retained. Take products of block winners and their convex hull. The graph uses

```math
                      G=q(bp+2t)
```

physical binary maxima, with unit coefficients, shared sums and $`O(G)`$ wires, and maximum depth at most $`t+2`$ with a chain readout. It is minimum even against signed redesign with the all-real ray error of [the graph argument](span.md#what-is-available-in-an-actual-signed-graph). Its dimension is $G$ since differences give each option, each marker, then each data unit vector. Apply the raw rank argument there. The grouping may use consecutive options and the graph is explicit.

## The two independently varying banks

On one open unit box of weights $X$, put $`x_{daj}=X_{aj}+2(2\alpha_{daj}-1)`$ with binary $`\alpha`$. Set $`u_{ij}=(3p+1)(2\beta_{ij}-1)`$ with binary $`\beta`$. The two banks are strict with those masks. Put $`Z_{ij}=-H_{ij}`$. Within a block every option and the baseline now tie. Increasing just one option price and decreasing all others, or decreasing them all for the baseline, gives true open continuations after generic perturbation. Use identical choices in unchanged blocks.

The raw option-minus-baseline vertex difference has marker coefficient $`\beta_{ij}`$ and data coefficients $`\beta_{ij}\alpha_{d(i)aj}`$ on the corresponding group, zero elsewhere. On the **fixed common data directions** $`dx_{daj}=dX_{aj}`$ these are the maps

```math
       (T_{\alpha,\beta}X)_{ij}=
               \sum_a \beta_{ij}\alpha_{d(i)aj}X_{aj}.                        \qquad (12)
```

Equivalently differentiate the baseline-minus-option score difference of endpoints from one test on prices of another. Differentiating $`-Z_{ij}`$ gives the current map, and the endpoint data give minus the other map, as in the order identity. Marker prices have zero derivative. Offsets need not cancel in values.

Allow at most one marked option ($`\beta_{ij}=1`$) per block and at most one such block per option. Every map (12) is then an original bipartite order map. In a selector with a marked block put all other right labels first, then the indicated data subset, the marked right label, and the remaining data. In an unmarked selector put all right labels first. Even the zero map and every individual coordinate map occur. For $`t=q`$ a fixed perfect pairing already gives $`2^{pq}`$ different maps by varying the data subsets independently. This family **omits** orders. For example two nonempty columns in one selector cannot occur under the mask restriction.

Here are the exact backward charges for the displayed graph. In a block write $`e_i`$ for the vector of contributions to destination $i$, padded by zeros outside that block. Use a readout chain starting at zero, adding the positive part of each new score minus the previous maximum. The baseline passes no readout hinge. The continuations for $i$ pass its hinge alone by decreasing all other prices. In [the notation of (7)](anchor.md) the pairs of vector rows are

```math
 \begin{array}{c|c}
 \text{physical gate} & \text{pair on all option differences in its block}\\[0pt]
 \text{readout }i & (-\sum_{l\ge i}e_l,\ e_i)\\[0pt]
 \text{marker }i & ((1-\beta_{ij})e_i,\ \beta_{ij}e_i)\\[0pt]
 \text{data }d,a & ((1-\alpha_{daj})b_{dj},\ \alpha_{daj}b_{dj})
 \end{array}
 \qquad b_{dj}=\sum_{i:d(i)=d}\beta_{ij}e_i .
```

Indeed a readout gap subtracts all preceding readout hinges. The coefficient passed down to a data sum is the sum of the marker contributions. Thus each data label has at most $`1+2k`$ joint pairs and its $`\Delta\delta`$ row spans at most $k$ directions. The other labels have at most two pairs each.

With $`k=t`$ the $tpq$-dimensional span costs just $`q(p+2t)`$ gates. With balanced sizes and $k$ of order $`n/\log n`$ the count is $`\Theta(n^2\log n)`$ despite $`o(n)`$ backward directions per label. This matches the scale $tpq/k$ from the dimension argument. Grouping changes the raw dimension of this control. Neither control covers all order maps or computes the correlation support. It rules out strengthening **span alone** by treating successive banks as one switch per fixed direction. The product count in [equation (2)](span.md#joint-changes-of-the-maps) tests more than span.

## A change of continuation with identical winning vertices

Even on a square a true vertex need not determine the signed adjoints. The exact all-real identity

```math
 [x]_++[y]_+=\max([x]_+,y)+[\min(x,y)]_+
```

follows by sorting the two numbers, taking the positive parts of the larger and smaller. On the right use four maxima, writing the minimum as $`-\max(-x,-y)`$. The comparisons are distinct. At $`(0,0)`$ test the edge from $`(1,0)`$ to $`(1,1)`$. The before continuation has $`x\gt0\gt y`$. The through continuation can have either $`x\gt y\gt0`$ or $`y\gt x\gt0`$. All four comparisons are strict in each case.

At the first $`[x]_+`$ gate the before coefficient $`\delta`$ is one. The two through coefficients are one and zero respectively. The second slot difference is therefore zero or minus one. At price $`(a,0)`$ for $`a\gt0`$ the same two vertices win but only the first type of through continuation is incident. The difference of gradients is fixed throughout. This is precisely variation invisible under the raw map in [equation (10)](anchor.md#a-single-simultaneous-choice-and-the-price-of-changing-continuations).

This graph is within two gates of minimum, also after adding independent cube coordinates. The two-gate minimum square graph on the left has no such ambiguity. Thus the example refutes automatic coherence for a supplied graph, leaving open a normalization theorem after redesign. Moreover one can take any real linear combination of the two sides with weights $`1-R,R`$, sharing the first hinge. The two possible differences at it now differ by $R$ even though its raw row has norm one and the support stays fixed. Large signed path gain needs its own control.
