# Price all alternative exits at once

**What changes for the signed control.** Let $r$ bits have third interactions. Vary the $m-1$ alternative exit prices on each of their third rows, so $D=r(m-1)$ real prices vary. Keep all other scores fixed. At two interactions the [bit cube construction](control.md) has a version with **zero** measured dimensions for this entire input, even for arbitrary fixed remaining scores. At three interactions there is a fixed test where, for $r=m$ an even square and polynomially many polynomial-order matching graphs, some graph needs

```math
h\ge m(m-1)-O(m^{3/2}\log m)
```

independent linear measurements beyond free affine vertex prices. This holds after **any** common convex addition. For a single graph a different test leaves a deficit only $O(m)$. One can charge these dimensions to residual edge rank plus physical max gates before matching. This is a restricted representation bound. A cheap bipartite matching summand already forces the same bound on both terms of a difference representing the easy two-port control.

The nonlinear measurement argument belongs to the [supervisor's shared price proof](../../reports/2026-12-29-190616-shared-prices.md) at `6398d231dad91e6669246507f8e01151770ee2cc`. I use it once. The [earlier rank proof](../../reports/2026-12-29-185116-edge-prices.md) at `e0f525851b3d3e122363a452c917007d5ad25067` and the [OBSTRUCT slices](../shared-ports/slices.md) at `bfeaf4c5b885cbd1e8a84aa80198a72831d23787` supply the cyclic masks, endpoint accounting and a two-branch matching comparison. Those tests varied one scalar per row. The change here is to vary the **other labels**, use all of their possible winners in a single price box, count how many fit in a given subspace, and test the measurement on different presentations of the same signed control.

## Two ways to pay for exactly the same graph choices

Use [the mixed projection](../../../../EXPERIMENT.md#the-intermediate-experiment) at `f912ae246ad7765b88905ca8f86444903dc6d1a4` with $m$ a positive multiple of four, $N=9m/2$ rows and the fixed disjoint ports. At two interactions all exits from the third rows are ordinary. Start with the full simple graph of [the construction](control.md) at `3e493a41da93a353bd049315c7d321267a191113`, before parity completion. Use **one optional private leaf per ordinary label per row**, instead of an ordinary menu going to one outlet. Leave the shared hub of each bit optional too. Every other vertex is compulsory. The four-case table and path argument still work. A hub not used by either port leaves only the private interiors of its paths to cover, uniquely. Each decorated configuration is still represented exactly once.

For $D$ variable coordinates $p$ above, put their coefficients on the private leaves. No residual edge term is needed. All other edge costs are fixed independently of $p$. This uses $`O(m^2)`$ vertices and edges and $`O(m^2\log m)`$ bits for sparse wiring. All ordinary exit prices could in fact vary this way. Add the same parity chain as before with one extra unused outlet if needed for parity. Now require every vertex covered. This preserves the full projected multiset but the rank of the affine edge map **modulo vertex prices** becomes exactly $D$.

Indeed the coverage of every vertex is constant on perfect matchings. On each probed row change the own exit to any one other label, holding all other rows, original bits and decorations fixed with no actual pairs. The $D$ differences of matching slopes obtained this way are the unit vectors. Every such difference is in the row span of any residual matrix after removing vertex contributions. Its rank is therefore $D$. This applies also to the original perfect graph with two-path menus. It prices this particular affine map. A control that counts the rank of a supplied presentation can give opposite answers before and after unique completion.

## The larger test

Take $r=gk\le m$, with $g\ge1$ and $k\ge2$. Use the first $r$ labels in $g$ cyclic blocks of length $k$. On third row $i$ (meaning the third port of bit $i$), index the other labels in increasing order by $1,\ldots,m-1$, using index zero locally for the own label. Vary $`p_{ij}`$, the prices for those other labels, in $`(-2,4)^D`$. Give the own exit price zero and product price two. Give one exit of an unused center row price one. This last fixed coordinate will also be used for the common summand.

For each block allow only the pairs from port two to the successor's port one. Allow only own exits at these first two ports. On all other rows allow all exits. Charge $-(4r+2)$ per forbidden choice and per squared disagreement of a first or second flag with its bit in the cyclic blocks. Charge $-1$ for the first bit of each block. All unspecified scores are zero. These are linear scores on the displayed coordinates, with the prescribed product terms. One violation loses more than the total possible gain, less than $4r+1$ before penalties. Zero violations are feasible with every cyclic bit zero, all links paired, and the third rows taking their own exits. Hence the two linked flags are equal and each block is constant. Both block values are feasible independently. Every third row is free to choose a label. These statements concern exposed configurations.

Let $F$ be the support value on this box. For each block choose any word of length $k$ over $`\{0,\ldots,m-1\}`$ except the all-zero word. There are $`m^k-1`$ choices. Let $s$ count nonzero symbols. For a nonzero symbol $j$ give that row price $2-1/s$ on alternative $j$. For a zero symbol give alternative one price three. Set every remaining variable price to $-1$. Conditional on bit zero a nonzero symbol takes its named alternative. Conditional on bit one it takes the own label. A zero symbol takes alternative one in both cases. All of these choices are strict and $s$ gains of $1/s$ exactly balance the unit bit cost.

Let $`v_B`$ have entry $-1$ in each named position of a nonzero symbol of block $B$, zero elsewhere. Its coordinates are disjoint from those of all other blocks. In a neighborhood of these prices $F$ equals an affine function plus

```math
\sum_B\max(0,v_B\cdot\Delta p).
```

Thus there is a relatively open patch of simultaneous ties with direction space $`V^\perp`$ for $`V=\mathrm{span}\{v_B\}`$. One may choose as anchor any nonzero position in each block, with **negative** unit direction to normalize the inner product to one. Each center has $`O(D\log(k+2))`$ bits and the fixed score list takes $`O(m^2\log(m+2))`$ bits. The masks change the test point, never the fixed coefficients, graph or order of labels.

## Model and count

For any finite convex $H$ on the box require an exact identity

```math
F(p)+H(p)=\max_{a\le L}\max_{M\in\mathcal M_a} \left[c_a\cdot p+\psi_a(T_a p)  +\sum_{uv\in M}\left((d_{a,u}+d_{a,v})\cdot p+\phi_{a,uv}(T_a p)\right)\right].
```

Each alternative uses one fixed loopless finite multigraph of order at most $n$ and all matchings covering its required vertices. Sharing, parallel edges, signed real affine vertex prices and independent redesign between alternatives are unrestricted. $`T_a`$ is fixed of rank at most $h$. The extra functions of those measurements may be arbitrary finite upper semicontinuous functions. No such restriction is put on the common convex addition. Real equality is required everywhere, or on a dense set for continuous scores. There is no randomness or error. Graph search, weights and preprocessing within a fixed measurement space are free in the lower bound.

For $`L\lt 2^g`$ put $`t=g-\lfloor\log_2 L\rfloor`$ and $`A=(2n+1)^2`$. Then

```math
(m^k-1)^t\ \le L\binom gt A^t \left(1+\frac{h+t}{kt}\right)^{kt} \sum_{j=0}^t\binom{kt(m-1)}j. \qquad (1)
```

**Input from the supervisor.** For each tuple of words, some graph and $t$ blocks have the following witnesses. For each chosen block there is a vector in $`V\cap(b+U)`$ nonzero on that block, where $U$ is the row space of that graph's $T$ and $b$ one of at most $A$ signed endpoint sums (including zero). This is [the supporting slope argument](../../reports/2026-12-29-190616-shared-prices.md#what-replaces-the-affine-tie-argument), with the changed anchor above. Its assumptions use only the local affine part plus the independent hinges. In detail, the common affine part can be absorbed into $H$. At a relative differentiability point along the patch, contact subgradients agree on $`V^\perp`$. On each fixed measurement fiber a winning matching has affine slope given by the vertex prices and offset, so a supporting slope agrees with that slope modulo $U$. Compare the limits from the $`2^g`$ anchor sign choices at that point. Upper semicontinuity keeps winners optimal at the center. The difference of the limiting slopes paired with the difference of the probes is at least twice their Hamming distance, by the hinges and convex monotonicity. Switching alternating components between two center winners of the same graph gives successive differences in $`V\cap(b+U)`$. With identical winners use $b=0$. If the graph has witnesses on only $q$ blocks it can therefore receive at most $`2^q`$ signs. This proves the stated use of that argument. No fixed common anchor position across words was needed.

**Counting labels.** Fix the graph, block subset and the $t$ endpoint sums. Restrict to those blocks and let $W$ be the projected $U$ plus the span of those sums. The dimension is at most $h+t$. A linear combination of the witnesses is nonzero on every selected block, by avoiding finitely many proper subspaces of coefficients. Within block $B$ the resulting vector has one entry $`\beta_B\ne0`$ in each nonzero row, at the indicated position, and zeros elsewhere.

Choose coordinate positions giving an injection on $W$, one per dimension. If row $i$ has $`d_i`$ such positions then it has **at most $`1+d_i`$ records** there. Either all are zero or we name one position. These records leave the nonzero values symbolic. The number of records is at most

```math
\prod_{i=1}^{kt}(1+d_i) \le\left(1+\frac{h+t}{kt}\right)^{kt}.
```

For one record all coordinates are fixed linear forms in the $t$ block values by linear reconstruction on $W$. The forms vanishing at the actual values are determined by a basis of their span chosen from those vanishing forms. Indeed every listed form in this span vanishes, and conversely. Choose up to $t$ of the $kt(m-1)$ forms. The resulting zero pattern determines the entire tuple on the selected blocks, since every block value is nonzero. This is the sum in (1). Count the graph, chosen blocks and endpoint lists, leave the other words arbitrary, and cancel their factor $`(m^k-1)^{g-t}`$. Counting an independent binary choice per determining coordinate instead would lose the near-quadratic estimate.

## Scaling and gates

Put

```math
\lambda=\log\left[L\binom gt\left(\frac{A e k(m-1)}{1-m^{-k}}\right)^t\right]
```

using natural logs. Bounding the binomial sum by $`(e k(m-1))^t`$ (expand $`(1+1/(k(m-1)))^{kt(m-1)}`$) and taking roots in (1) gives

```math
h\ge kt(m e^{-\lambda/(kt)}-1)-t \ge kt(m-1)-m\lambda-t. \qquad (2)
```

* For $r=m=g^2$ and $k=g$ even, $n,L$ polynomial in $m$, one has $t=g-O(\log m)$ and $`\lambda=O(g\log m)`$. This gives the bound at the start.
* For any fixed fractional saving $`h\le(1-\epsilon)D`$ with $`0\lt\epsilon\lt1`$ and $`n\le m^C`$, take the different family $`k=\lceil C'\log m\rceil`$, $`g=\lfloor m/k\rfloor`$, $r=gk$. If $`\log_2 L\le\epsilon g/4`$, then $`t\ge(1-\epsilon/4)g`$ and $`\lambda\le C''g\log m`$ for a constant depending only on $C$. Taking $C'$ sufficiently large in terms of $C,\epsilon$ makes $`m\lambda+t\le\epsilon D/2`$ for large $m$, contradicting (2). Thus $`\log L=\Omega_{C,\epsilon}(m/\log m)`$.
* **One graph.** Take $g=L=1$ and $k=r$. The witness condition puts each nonzero mask in $U$ plus the span of one of the $A$ endpoint sums. In the quotient by $U$ choose $d=D-\dim U$ linearly independent images of coordinate axes, with $`d_i`$ from row $i$. Sums selecting at most one from each row project to $`\prod_i(1+d_i)-1`$ distinct nonzero **lines** after discarding the empty selection. In independent coordinates different nonempty zero-one words are not proportional. Hence

```math
m^{d/(m-1)}\le\prod_i(1+d_i)\le A+1,\qquad h\ge D-(m-1)\log_m(A+1). \qquad (3)
```

The first inequality uses the chord of $`\log(1+x)`$ on $[0,m-1]$. This gives the linear deficit for polynomial order. The square, short-block and one-block tests have different fixed coefficients.

For an affine price map modulo free vertex prices of residual rank $`h_0`$ and $s$ physical binary max gates, use $`h\le h_0+s`$. This is the [shared signed circuit consequence](../../reports/2026-12-29-190616-shared-prices.md#consequence-for-a-shared-signed-circuit). Order the inputs at each max and take the second input plus the positive part of a difference. Each new positive part needs at most one new linear form of $p$ in addition to the earlier positive parts. Supply the residual row span as well. Fan-out, arbitrary direct offsets and signed affine operations are free. The matching primitives and final maximum are separate. Thus a zero-residual implementation needs nearly $D$ preprocessing maxima on the square test. When one input can feed a chosen edge directly, $D$ independent edge directions already cost only $D$ wires. Dense rational storage of $h$ forms can cost $`O(hDb)`$ bits at $b$ bits per entry. The rank bound does not force dense storage.

## A cheap addition that forces the same price at two

Use the original two-port coordinates, including the same center exit with price one and the same $D$ alternative exits. The following fixed polytope $S$ is a sum over blocks. For each block take a path through either branch zero or branch one. At each row of that branch choose a label among the $m$ local labels, recording a unit of its alternative coordinate if nonzero. In the center coordinate record one on entering branch zero, or two per zero label on branch one. Record nothing else. Take the convex hull in each block. This is a tractable auxiliary example, with no dependence on any hard objective.

On the box a block pays the sum of the chosen alternative prices plus one on branch zero, or those prices plus twice the number of zero labels on branch one. Comparing the two exposed block values above gives

```math
h_S=F-1+g
```

on this restriction, with the constant center contribution removed and one added per block. This equality is only about the chosen score slice. In particular, with $P_2$ the two-port hull and $B$ its bit cube, **both** terms

```math
P_2+B+S,\qquad B+S
```

satisfy the measurement lower bound individually. Their supports have the form $F+H$ with finite convex $H$. Subtraction gives the original two-port support. The first term's original optimizers are exactly the first factors in the Cartesian product of optimizing records. Multiplicities of the projected sums may change. In contrast, the pair without $S$ admits the private-leaf realization on the same probes, and the cube alone has constant support there.

Here is an explicit price for the addition. Use two disjoint chains of $k+1$ nodes between a source and a sink, with one entrance and exit arc per branch. Replace each transition by $m$ parallel length-two paths with distinct middle vertices. This directed acyclic graph has $`J=2(k+1+km)`$ internal vertices and $4+4km$ arcs. Use a left output and a right input copy of each internal vertex with a zero idle edge between them, plus only a source output and a sink input. Arcs join outputs to inputs. A perfect matching forces a unit path, since used internal nodes have one incoming and one outgoing arc and the graph is acyclic. Every path extends uniquely by idle edges. Put the one center term on the entrance of branch zero and split each doubled term over its two arcs. A nonzero label uses one priced arc. This is a simple bipartite graph of $2+2J$ vertices and $J+4+4km$ edges per block, with only original input wires or zero. Equivalently a unit path flow gives an ordinary lift by flow decomposition. Both descriptions take $`O(rm\log(m+2))`$ sparse bits and are uniformly printable. Each perfect matching graph's direct residual rank on its own probes is full by varying one choice at a time on branch zero.

A disjoint union with the graph for $P_2+B$ handles the first term. The second needs the bipartite graph and a cube (or one independent four-cycle per cube bit with one priced edge). Thus even a sum with a small ordinary lift can impose nearly maximal measurement demand on both terms. This extends the two-branch example in [OBSTRUCT](../shared-ports/slices.md#controls-on-exactly-these-prices) to a common addition on the entire easy family with all exit labels, no score-dependent graph and no nonlinear wiring. It rules out transferring this rank to a general lower bound on a pair of lifts. A useful further transfer would have to limit independent edge prices in **every** relevant representation or charge an operation absent from this bipartite example.

All claims concern the same score box under pullback. With singles retained, the product-to-XOR map in [the control](control.md#changes-of-coordinates-and-presentation) is invertible. The variable labels here are not multiplied by the probed bit, so they are unchanged. Pulling back the fixed scores and both summands preserves every value and every tie. A common polytope can never remove the lower bound since its support restricts to a convex function. The example shows why the measured rank of a particular numerator need not be invariant.

## Verification and status

Run `python3 -B prices.py` here. [Finite checks](prices.py) compute the rank increase from adjoining the $D$ prices to the vertex incidence matrix by integer elimination. On two bits and six rows it is $0,2,2$ for the private leaves, their perfect completion and the original full graph. At $m=4,N=18$ it is $0,12,12$. The small completion gives exactly the original full histogram of $7{,}984$ perfect matchings. The bipartite control enumerates $32,128,128$ paths at $(m,k)=(4,2),(4,3),(8,2)$ respectively, checks every projected multiplicity and the two tied paths giving each of $15,63,63$ nonempty mask directions. The face tests use fixed short cycles. These checks do not establish the counting or limiting argument.

This is author evidence with the shared measurement argument as an internal input. No independent review, Lean coverage of (1)–(3) or priority determination. See [the initial source comparison](control.md#reproduction-and-scope) and [the endpoint comparison](directions.md#checks-and-comparison). I also searched the local and semantic indexes for matching realizability, matching valuation, signed-graph and edge-price rank terminology. The academic graph snapshot described there resolved arXiv 2503.05548 (matching integer programs) with five local S2AG citations, but not its [ICALP DOI](https://doi.org/10.4230/LIPIcs.ICALP.2025.112). For arXiv 1303.2770 it gave seven Crossref links without an S2AG ID. Neither search is exhaustive. The classical alternating switch and signed contraction steps are prior machinery.
