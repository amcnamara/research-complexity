# How far can a small span test vote correctly?

**Comparison candidate.** Keep the [assigned split family and gate model](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/shared-negation/SPRINT.md), including its [order, wiring, constants and first-core-vertex charge](https://github.com/amcnamara/research-complexity/blob/c060812c806717c8acbca153a2de1d39121b3dfc/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-28-034842-closeout.md#one-experiment-for-both-bounds). The graph on $v$ vertices is fixed before the budget. It is simple, connected and four-regular with edge expansion at least a fixed $`h\gt0`$ per vertex of the smaller shore. There are $P=16v$ ports. At vertex $i$ a port names a tuple of four incident binary addresses. We must accept all masks containing the tuples of any one coherent assignment of addresses to edges, and reject all submasks of any one legal table column. All other answers are free.

A trial draws its own binary vector at each port, constant vectors and a target. It answers whether the target is in the span of constants and enabled vectors. The rank limit $r$ bounds the dimension of all its vectors together including the target, on **each** draw. Randomness and description length are free here. The law can depend on the interval but is independent of the input mask. Success at least $`1/2+\rho`$ is required separately on **every** promised mask of every weight in an integer interval $I$. The trials can disagree on either class. The eventual physical separator has to be exact.

## Bound at a single weight

For each $`w\in I\cap[v,P]`$ set

```math
 k(w)=\left\lfloor\min\left\{\frac{w-v}{7},\frac{P-w}{8}\right\}\right\rfloor .
```

Write $k=k(w)$. There are positive constants $`c,C,\eta`$ depending only on $h$ such that

```math
\begin{aligned}
 \rho &\le 2^{-k}\sum_{j=0}^{r-1}\binom{k-1}{j} && (k\ge2),\\[0pt]
 \rho &\le C\exp(-\eta k) && (r\le c v).
\end{aligned} \qquad (1)
```

The second line can force **linear rank even for a single layer** with $`k=\omega(\log P)`$ much smaller than $v$. At $w=8v$ the first line gives $`r\ge v/2-O(\sqrt{v\log P})`$ for inverse-polynomial bias. Both bounds even allow the weight for free, any Boolean function of the resulting span, and bundles of labels within the rank limit. They hold by exhibiting a common law on promised masks for all trials. They charge no gates and give no extra NOT lower bound.

## The coupled test and its limit

The [earlier image and conjunction bounds](https://github.com/amcnamara/research-complexity/blob/0db962fa7345ec1a8e8b27016c9dbc098e153cca/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-span/images.md) distinguish a common representation from fresh labels. The [single-vector extension test](https://github.com/amcnamara/research-complexity/blob/00d6803926627c28b915eab8b6b64123d3484e2b/programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/reports/2026-12-28-234629-edges.md) gets $`2.9972v-O(\log P)`$ for some member of any polynomial exact conjunction with one vector per port on the original promise.

Indeed every legal column has, at each vertex, the enabled ports

```math
 \sum_{e\ni i}s_e a_e=b_i\pmod 2,\qquad \sum_i b_i=1\pmod 2 . \qquad (2)
```

Write the edge tables as $`p_e+s_e a_e`$. The sum of incident offsets plus the charge gives $`b_i`$. Conversely prescribe any odd $b$. Solve for offsets of incidence sum $b$ plus the charge by setting non-tree edges to zero and eliminating leaves of a spanning tree. The root holds by even total.

Take connected spanning slopes (the edges with $`s_e=1`$) and the resulting cut of weight $8v$. At vertices whose deletion preserves connectivity, inserting any one missing port makes a positive. Fix its incident addresses. The residual demand has even sum since the new tuple violates its local equation. Solve on the remaining connected graph as above. Use $`m\ge2`$ such extensions where the experiment includes both weights. On a rejecting draw any form annihilating the enabled span with value one on the target reads one on each inserted vector whose extension passes. With an exact AND, **all** these extensions must pass on that draw.

With pointwise bias, couple by using the same draw. Each extension now passes jointly with rejection of the cut with probability at least $`2\rho`$. This gives at least $`2\rho m`$ such readings in expectation counting zero on accepting draws. The union bound for forcing all gives only $`1/2+\rho-m(1/2-\rho)`$. In fact use one singleton OR per missing port under test, each with probability $`1/(2m-1)`$, and constant true with the remaining probability. The correct probability on the cut and on each extension is $`m/(2m-1)`$, yet each rejecting draw accepts exactly **one** extension. These are rank-one tests. This only solves that local experiment. The first failed premise is simultaneous acceptance on every draw rejecting a given cut.

## Independent choices of rows

Let $`n\ge1`$ independent fair bits each select one of two fixed subspaces to add to initial space $S$. Take any binary readout of the final sum. Suppose all choices and $S$ lie in a space of dimension at most $`\dim S+r`$. The absolute difference between the counts of accepted even and odd choices is at most

```math
 A(n-1,r)=\sum_{0\le j\lt r}\binom{n-1}{j}.
```

For $r=0$ the answer is constant. For one bit and positive $r$ the bound is one. Otherwise expose a bit. Identical updated spans cancel in the signed difference. If different, one has gained at least one dimension and neither has lost any. Use induction and the triangle inequality. Pascal's identity gives $`A(n-2,r-1)+A(n-2,r)=A(n-1,r)`$.

For even as positive the correct count is $`2^{n-1}`$ plus this signed difference. Reversing the signs negates the difference. Thus either orientation gives advantage at most $`2^{-n}A(n-1,r)`$. The same bound holds in expectation for any distribution over trials satisfying the rank limit. Two useful consequences follow.

* For $`r\le n/4`$ we have $`A(n-1,r)\le 2^r(3/2)^{n-1}`$ by weighting terms by $`2^{r-j}`$, giving exponentially small advantage.
* In general the advantage bound equals half the probability that $`X\sim\mathrm{Bin}(n-1,1/2)`$ is below $r$. For $`n\ge2`$ and $`t=(n-1)/2-r\gt0`$ this probability is at most $`\exp(-2t^2/(n-1))`$. The negative centered exponential moment is $`\cosh(\lambda/2)^{n-1}\le\exp((n-1)\lambda^2/8)`$ by the series. Apply Markov with $`\lambda=4t/(n-1)`$.

**Placement at fixed weight.** Choose any connected set $U$ of $`2\le n\le k`$ vertices. Put unit slopes on a spanning tree of $U$, zero elsewhere. Vary the right sides on $U$ as the $n$ independent bits. Use all eight satisfying tuples at every vertex of $U$. Elsewhere set right sides to zero and keep one tuple of a default coherent assignment per vertex. Add arbitrary exterior ports chosen independently of the bits to reach weight $w$. This works because

```math
 v+7n\le w\le P-8n .
```

Odd choices are submasks of (2). Even choices contain a coherent assignment obtained by changing only the tree edges from default and solving the even demands by leaf elimination. With exterior and constants fixed, each choice of a bit adds one of two row spans. Taking $n=k$ proves the first line of (1), since pointwise success implies success on this uniform cube.

## Use the exterior to reduce the remaining rank

For the second line we need one distribution working against **every** fixed trial. Sample independent fair default addresses on all edges. Independently take a stationary lazy walk of $k$ positions and use its visited set as $U$. Use fixed tie choices for its tree and exterior padding and fresh fair bits as above. For $`k\ge2`$ replace a singleton range by any fixed adjacent pair. Smaller $k$ will be covered by increasing $C$. This experiment uses no labels of the trial.

Fix constants

```math
 \gamma=h^2/64,\qquad a=\gamma/64,\qquad
 \beta=a/8,\qquad \mu=\beta/16,\qquad c=\mu/4096 .
```

**Sample all rows first.** Fix a trial of rank $`r\le cv`$. Start with its constants. At each vertex inspect the vectors supplied by the default tuple. If one lies outside the current span, add **one** such vector. Process every vertex once, including vertices later visited. Call the final span $S$ and the set of supplying vertices $J$. Thus $`|J|\le r`$. With one vector per port $S$ contains every sampled vector. Even with bundles, every default vector **outside** $J$ lies in $S$. No knowledge of the walk is used.

Let $E$ be the vertices with any port vector outside $S$. Except with probability $`\exp(-\mu v/1000)`$, the set $`D=E\cup J`$ has size at most $`\mu v`$. Indeed if $`|E|\ge\mu v/2`$, some linear form vanishing on $S$ is nonzero on some port vector at each of at least $`\mu v/4`$ vertices. Choose one outside vector per exceptional row and average over the annihilator, where each receives value one with probability half. This form can hit default vectors only at vertices of $J$.

For a **fixed** form with that many potential hits, choose an independent set of at least $`\mu v/20`$ hit vertices by greedily deleting closed neighborhoods. Their incident edge sets are disjoint, so their default tuples are independent and uniform. The number $Y$ of these vertices where a default vector is hit has independent indicators of means at least $1/16$. Hence

```math
 \Pr[Y\le r]\le e^r\,\mathbb E[e^{-Y}]
 \le \exp\left(r-\frac{(1-e^{-1})\mu v}{320}\right).
```

Union over at most $`2^r`$ forms on the trial space gives the claimed exception bound since $`r\le\mu v/4096`$. Add $`|J|\le r`$. This uses binary labels even though the row lemma works over any field.

**Walk estimates.** For any fixed $D$ of density at most $`\mu`$, outside a set of probability $`O(\exp(-\Omega(k)))`$ the original range has at least $ak$ vertices and visits $D$ at most $`\beta k`$ times. All constants are uniform in $D$ and $v$. Here are details to handle even walks much shorter than the mixing time.

Write $M$ for the transition matrix that stays with probability half and otherwise chooses a uniform neighbor. It is symmetric positive semidefinite, and its norm on the orthogonal complement of constants is at most $`1-\gamma`$. Indeed for nonnegative $f$ supported on at most half the vertices, summing boundaries of the superlevel sets of $`f^2`$ gives

```math
 h\sum_i f_i^2\le\sum_{ij\in E(G)} |f_i^2-f_j^2|
 \le\left(\sum_{ij\in E(G)}(f_i-f_j)^2\right)^{1/2}
    \left(8\sum_i f_i^2\right)^{1/2}.
```

For mean-zero functions subtract a median and apply this to the positive and negative parts. Their edge energies add to at most the original energy, and their squared norms sum to at least the original squared norm. The quadratic form of $`\mathrm{Id}-M`$ is edge energy divided by eight, proving the gap. The same energy is at most eight times squared norm, proving positivity.

For a set of density $z$ let $R$ be projection onto its coordinates. Splitting a unit vector supported there into its constant and orthogonal parts shows

```math
 \|R M^t R\|\le z+(1-z)(1-\gamma)^t.
```

The squared constant component is at most $z$. Thus the probability of hits at $`q\ge1`$ specified times separated by at least $t$ steps is at most $`z(z+(1-z)(1-\gamma)^t)^{q-1}`$, by multiplying the restricted transitions between the projected normalized constant vectors.

1. Put $`d=\lfloor ak\rfloor`$. If the range is too small it lies in a connected set of $d$ vertices by growing along edges. For $d=0$ this is impossible. There are at most $`v16^{d-1}`$ such sets by traversing a spanning tree twice, with four choices per step. Each contains the walk with probability at most $`(d/v)(1-\gamma/2)^{k-1}`$, since $`d/v\le a\le1/2`$. The union bound decays exponentially since $`a\ln16\lt\gamma/2`$.
2. Choose a fixed integer $`j\ge1`$ with $`(1-\gamma)^j\le\mu`$. If visits to $D$ exceed $`\beta k`$, some residue class of times modulo $j$ has at least a $`\beta`$ fraction of hits. For a nonempty class of length $m$ let $`q=\lceil\beta m\rceil`$. A union over choices of times costs at most $`\binom mq(2\mu)^q\le (2e\mu/\beta)^q=(e/8)^q`$. Sum over $j$ classes with $`m\ge\lfloor k/j\rfloor`$ to obtain the second estimate.

**Contract and count.** For $`ak\ge2`$ on the two good events the replacement rule is unused. Fix the bits at vertices of $`U\cap D`$. This leaves $`n=|U\setminus D|\ge(a-\beta)k`$ fair bits with a known parity sign. Put all exterior vectors, constants and fixed rows in a space $F$. All remaining row options lie in $S$ since their vertices avoid $E$. Every greedily selected vector except those from $`U\cap J`$ is already in $F$. Thus

```math
 \dim(F+S)-\dim F\le |U\cap J|\le\beta k\le n/7 .
```

Here the loss is bounded by the number of visited supplying vertices even with bundles because the greedy step retained just **one** vector at each. The row estimate with initial space $F$ gives exponentially small advantage in $n$ and hence in $k$. On bad events use the trivial bound. Their probability is exponentially small in $k$ since $`k\le v`$. Averaging over exterior samples, walk and fixed bits proves the second line of (1) for every fixed trial. Increasing $C$ covers the bounded range $`ak\lt2`$. Finally average over the independent trial law. A guarantee on each mask cannot exceed this average. The same calculation with the absolute signed gap bounds the correlation with either orientation.

## Formal scope

[Parity.lean](Parity.lean) proves the Pascal identity, base case and signed count estimate for the recursively defined gap of an arbitrary binary readout of a subspace sum over a field. The residual lemma bounds the remaining dimension when adjoining finitely many selected vectors suffices. Here take the upper space to be $F+S$ and the selected vectors from $`U\cap J`$. Lean 4.19.0 with `--trust=0 -DwarningAsError=true` reports only `propext`, `Classical.choice` and `Quot.sound` on all four theorems. The signed count interpretation follows by splitting on the next bit. Placement on the graph, the probabilistic estimates, trial averaging and cost implications are hand arguments.

The rank recursion is closely related to [Feldman, Kothari and Vondrák, Theorem 15](https://proceedings.mlr.press/v30/Feldman13.pdf#page=10) on decision tree pruning. The walk uses standard [expander hitting estimates](https://arxiv.org/pdf/1405.2349#page=8). The two placements, the dimension estimate after fixing exterior tuples and their combination are deductions here. Priority is open.
