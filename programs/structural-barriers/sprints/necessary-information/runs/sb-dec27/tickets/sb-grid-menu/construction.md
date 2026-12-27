# A fixed menu of padded repairs

Use the [model](prediction.md) and the [two thresholds](scale.md). We obtain $`T/m\le K/2+O(1)`$ for all sufficiently small $`\eta`$ and then all sufficiently large $n$ depending on $`\eta`$. The second list may contain many unnecessary reads. This lets its index fit the menu.

## Lists and decisions

Take $`t=\lceil(K+C)/4\rceil`$ for a fixed positive constant $C$ to be chosen. In each grid use these first reads.

* Read each edge off the perimeter $t$ times, retaining all replies. This includes edges from the perimeter to an interior site.
* Read the upper left bit and each perimeter edge $`g=\lceil4L/c\rceil`$ times apiece, using majority decisions. Call these strong votes. Use deterministic tie rules throughout.

Compute a preliminary word on each grid consistent with the corner and perimeter decisions, minimizing disagreements with the retained off-perimeter replies. This is maximum likelihood for those replies subject to the constraints. For every interior site $z$, measure the increase $`D_z`$ in disagreements for flipping just that bit from the minimizer. Its four incident edges form its star. **Request that star if $`D_z\le h`$.** All of this depends only on first replies.

Pad the set of requests by the grouping rule below. Take a fresh strong vote on every edge of the padded stars, once per distinct edge. Specify edges and repetitions in a fixed order. Refit, minimizing the very same disagreement objective subject to the first constraints and all fresh decisions. Infeasible constraints at either fit give a default word on that grid, with no requests from a grid infeasible at the first fit. No further observations are needed.

Analyze accuracy with correct strong votes first. Preassign even the unused strong votes. Since $`\mathbb E3^{-S_g/2}=3^{-cg}`$, each can fail with probability at most $`\eta^4`$. The probability of any strong error in a given grid is at most $`(2B^2+1)\eta^4=O(\eta^2)`$. All probability bounds below charge unconditional events. In particular there is no independence assumption conditional on selection.

## What a fit can get wrong

Here is the [grid likelihood argument](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/construction.md#one-list) for both fits. With correct strong votes the truth is feasible. The fitted word is correct on the whole perimeter. Draw a dual edge between neighboring unit faces for each erroneous fitted parity. Every such parity is off the perimeter and is unconstrained in that fit. The dual degrees are even, by the zero XOR of true and fitted parities around a face. Delete simple cycles successively to decompose the errors.

For each cycle $Q$ in the decomposition, toggling its edges preserves every face check and all constraints. The resulting parities integrate to a word with the fixed corner. Indeed integrate down the first column and along rows, then use each successive face to check the remaining vertical edges. Since all toggled parities change from wrong to right, optimality gives

```math
S(Q)=\sum_{e\in Q} S_e\le0,\qquad
\Pr(S(Q)\le0)\le3^{-ct|Q|} \quad\text{for fixed }Q, \qquad (11)
```

where $`S_e`$ sums the first $t$ correctness signs of edge $e$. The probability bound follows by the same exponential moment as for the strong votes.

For a fixed edge there are at most $`2\cdot4^\ell`$ cycles of length $`\ell`$ containing it. For a wrong site, at least one cycle crosses the row from the left boundary to the site an odd number of times. Such a cycle also crosses to the right, by closedness, so has a crossing within $`\ell`$ steps to the left. Starting there gives at most $`2\ell4^\ell`$ possibilities. This count is local even on an arbitrarily large grid. The shortest cycles have length four and enclose just one interior site. All others have length at least six. Summing (11) over either count for lengths at least six costs

```math
O(3^{-6ct})=o(\eta),\qquad 6ct/L\longrightarrow 3ac/2\gt1. \qquad (12)
```

This estimate applies equally to a preliminary error touching a given star and to a final error surrounding a given site.

## How often the procedure asks

Consider an interior star with all four fitted parities initially correct. Its observable gap equals its true score $`S=\sum_{e\text{ in star}}S_e`$, distributed as $`S_{4t}`$ before selection. A request in this case implies $`S\le h`$. An initial parity error touching the star needs an incident cycle as in (11). Counting from its four edges including length four costs $`O(3^{-4ct})`$. Thus (4) implies, uniformly in the grid and word,

```math
\Pr(\text{star requested})
\le A\,3^{-dC} R/\ln L+O(3^{-4ct})+O(\eta^2).
\qquad (13)
```

The last two terms are $`o(R/\ln L)`$ because $`ac\gt1/2`$. This step uses the fit to estimate the **relative signs** of the four margins. A test using each edge in isolation would have a different request frequency.

## When an unrequested star can still fail

Suppose the padded list covers every request. A wrong final site costs (12) unless a length-four error cycle surrounds it. That cycle is its own star, so $`S\le0`$ and the star was not requested. Consider the preliminary fit.

* If no incident parity was wrong, $`D_z=S`$. If all were wrong, $`D_z=-S`$. In either case $`D_z\gt h`$ forces $`S\lt-h`$. The cost is at most $`A\,3^{-dC}\eta`$ by (4).
* If some but not all were wrong, take a preliminary error cycle containing a wrong incident edge. A long one costs (12). A short one must be a **neighbor's** star, since the star at the site itself would require all four errors. Write its score as $`S'`$. We have $`S'\le0`$ as well as $`S\le0`$.

For two fixed adjacent stars the shared edge enters twice. The other six edges enter once. Thus

```math
\Pr(S\le0,\ S'\le0)
\le\mathbb E3^{-(S+S')/2}
=(3^{-ct})^6\,\mathbb E3^{-S_t}
=3^{-6ct}=o(\eta). \qquad (14)
```

Indeed $`(3/4)/3+(1/4)3=1`$. There are at most four neighbors. This handles a change of minimizer caused by new constraints, even if a preliminary mistake masked the very star that later fails. No union over the area of the grid enters (14).

## One list covers many request sets

Take

```math
u=\left\lfloor\frac{\ln L}{RL}\right\rfloor,\qquad
N=\lceil m/u\rceil,\qquad H=\left\lfloor\frac{mR}{8\ln L}\right\rfloor .
```

Partition the $m$ sites in a public order into $N$ groups of size at most $u$. Use the union of the groups containing requested sites. Include every interior star in that union. If more than $H$ groups would be needed, choose the empty second list and use a default report. The empty choice includes voluntary stops. The observer can distinguish them from aborts using the first replies.

This fixed menu has at most $`\sum_{j=0}^H\binom Nj`$ entries. For large $L$ and then large $n$ we have $`1\le H\le N/2`$ and $`N/H\le 40L`$, by the floors. The natural log of the entry count satisfies

```math
\ln\sum_{j=0}^H\binom Nj
\le H\ln(eN/H)
\le \frac{mR}{8\ln L}\ln(40eL)
\le \lfloor mR\rfloor\ln2 . \qquad (15)
```

The first inequality follows by weighting each term by $`(H/N)^j`$, bounding the sum by $`(1+H/N)^N`$ and dividing by $`(H/N)^H`$. Thus even very different requested subsets within the same groups incur a single choice. At most $`uH\le m/(8L)`$ sites are padded in or retained. All selected paths, including the longest, satisfy

```math
T/m\le 2t+\frac{(4(B-1)+1)g}{B^2}+\frac{4guH}{m}
\le K/2+O(1). \qquad (16)
```

Choose $C$ large enough for the leading constants in (13) and the unrequested error bound to be below $`1/128`$. For all sufficiently small $`\eta`$ the expected number of requests is then at most $`mR/(32\ln L)`$. The number of hit groups is at most the number of requests. Before grouping, the counts on distinct grids are independent and bounded by $`B^2`$. The variance of their sum is at most $`nB^4`$, uniformly over words. Chebyshev therefore bounds the abort probability by $`\eta/32`$ for all sufficiently large $n$ at fixed slack. A mean list length alone would not justify (16).

## Report and limits

Counting strong errors, (12), (14) and the negative tail in (4), the probability of a wrong estimate at any fixed site **and no abort** is at most $`\eta/32`$ for sufficiently small $`\eta`$. This is an unconditional bound for each input. The report now uses the [same covering argument](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/construction.md#one-fixed-report-and-existence-of-the-limits). Put $`p=1/3-\eta/4`$, $`j=\lfloor mp\rfloor`$. A binary cover of radius $j$ exists with at most $`\lceil (m+1)2^m/\binom mj\rceil`$ centers. That many uniform independent centers miss any fixed word with probability at most $`e^{-(m+1)}`$, so a union bound suffices. Its fixed index needs at most $`m(1-H_2(p))+O(\log m)`$ bits by Stirling. Since $`H_2'`$ is at most two between $p$ and $`1/3`$, this fits the report cap including rounding for large $n$.

Apply a fresh public cyclic shift and independent uniform XOR mask to the estimate before selecting the first covering center. Only its padded index is sent. Undo the transformations at the late site. Given the estimate, the shifted site is uniform independently of the transformed word. The extra error is therefore at most $p$ pointwise. An approximate uniform shift within total variation $`\eta/16`$ also suffices. Abort uses a fixed ordinary index without a flag. The total is at most $`p+\eta/16+2\eta/32\lt1/3`$.

For every fixed allowed slack, sufficiently many repetitions on a spanning tree and the corner followed by the same report give feasibility for all large $n$. Combining protocols on disjoint grids concatenates their first lists and then their second lists. Menu counts multiply, report lengths add, both floors fit and maximum costs are subadditive. Repeating any feasible tile and leaving a bounded remainder of feasible size proves convergence to the infimum of feasible per-site costs as $`n\to\infty`$. Together with [the converse](converse.md), (16) gives $`K/2+O(1)`$ for that limit as $`\eta\downarrow0`$.

**Early disclosure.** If the observer already knows the question, the menu does not restrict the [earlier two-list path procedure](https://github.com/amcnamara/research-complexity/blob/c5a1026cb78cc7ff5ece3a17f7dbf5fe66edfc28/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-grid-rounds/early.md). At fixed $`\eta`$ the path has at most $`s=2B-1`$ measurements before repetitions. Its second list is determined by a subset of this path, with abort also using the empty list. Even counting all $m$ possible questions gives at most $`m2^s`$ lists, eventually within the cap. The diagonal lower bound there still applies. Thus the early cost is $`(2+o(1))s\log_3 s`$, independent of $n$ once $n$ is large enough. The late price of the menu reflects having to prepare all sites at once.
