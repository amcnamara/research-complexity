# Directional rank with one codegree filter

## Representation

Work on all labelled $v$-vertex graphs, with $`n=\binom v2`$ inputs and a yes exactly when the graph contains a clique of size $`h=\lceil v/2\rceil`$. Keep [the earlier rank and certificate conventions](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/bound.md#model-and-conclusion).

* There is one increasing rank $R$ taking values $`0,\ldots,K-1`$. Entries at each level have a guard requiring the presence of a specified set of input edges and name a weight in $`[0,n]`$. At the actual rank a yes enables some name at most its weight. On a no, every enabled name is at least its weight.
* At each yes of rank $i$, at most $`b-1`$ true pool tests jointly imply $`R\ge i`$ everywhere. Include the chosen entry as one more test, and count all entries in the shared pool size $N$. Its guard is a threshold on raw bits.
* A test can use any fixed integer $t$, chosen per test, to retain exactly the edges with at least $t$ common neighbors in the input graph. The test is a threshold on a sum of labelled pair maps. Each postprocessing map is increasing under additions on the entire graph cube and sees only [the pair data](profiles.md#profiles-before-labelling), all computed afresh in the filtered graph. In particular induced counts are allowed at all recomputed degree cutoffs. The lower bound grants these maps free of charge.

With the [scale (1)](blocks.md#starting-graph) and positive integers $b,N$, eventually

```math
\begin{aligned}
2^{53}b^2&\le d,\qquad b\ln(Nv)=o(v),\qquad
T=\left\lfloor d/(2^{53}b^2)\right\rfloor\\[0pt]
&\Longrightarrow\qquad K\gt(d/24+1)T,\qquad Kb^2=\Omega(n).
\end{aligned}
\qquad (7)
```

This is a structural claim independent of any ordinary circuit hypothesis.

## Fixing the orders

The argument even allows each summand its own fixed finite expression generated from the input by codegree filters on the current graph, edgewise intersection and edgewise union. The decisions and wiring must be fixed before the input. No vertex filters are needed here.

At each position compute an indicator from (3)–(4) of [the block proof](blocks.md#minimum-and-preservation). Start at one, AND with $`[t\le\tau]`$ at a filter, use AND at intersection and OR at union. An indicator of one gives identity on both graphs $X,Y$. An indicator of zero gives the old output contained in the new. Indeed each filter preserves inclusion, so it suffices to use (4) when its input branch is unchanged. Every branch is contained in the original input, so an unchanged branch absorbs a union or leaves the other branch at an intersection.

For each pool test order the labelled pairs in decreasing order of

```math
\Delta_{ij}=\eta_{ij}\max\{0,f_{ij}(U)-f_{ij}(V)\}.
\qquad (8)
```

Use a fixed tie order, the expression indicator $`\eta_{ij}`$, the pair's own map $`f_{ij}`$, and the **raw** [reference profiles](profiles.md#profiles-before-labelling). In the question all pairs of a test have the same indicator. For raw entries use the identity. Neither the reference profiles nor the indicators require knowing the history or which main edge will be removed. All these orders exist before one permutation of all labels.

## One permutation and all responses

Here are the changes of scale in [the original prefix argument](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/bound.md#one-labelling-before-the-answers). Use $`a=d/24`$, $`k=\lfloor d^2/(2^{13}b)\rfloor`$, $`q=k/(2n)`$. The matching insertions at centers in the permitted interval are $a$ disjoint pairs at each block parameter $r$. In a uniform permutation expose these slots one at a time. For the first $k$ pairs of any one order let $`g_i`$ count incidences at label $i$, so $`\sum_i g_i=2k`$. Let $Z$ be the sum of $`g_i/v`$ on the $`2a`$ exposed labels. Since $`v\ge64a`$, the chord bound on $`\exp(x)`$ for $`0\le x\le1`$ and successive conditioning give

```math
\mathbb E \exp Z\le
\left(1+\frac{2(\mathrm e-1)k}{v(v-2a)}\right)^{2a}
\le\exp(k/(8v)).
\qquad (9)
```

Touching more than half the prefix pairs at any stage thus has probability at most $`\exp(-3k/(8v))`$. Until then each next matching slot has conditional probability at least $q$ of hitting the prefix. Count all slots starting after that event as hits. For the resulting count $J$, iterating conditional expectations of $`2^{-J}`$ bounds the probability of $`J\le aq/2`$ by $`2^{aq/2}(1-q/2)^a\le\exp(-(1-\ln 2)aq/2)`$.

Here $`v\le65536d`$, $`n\le2^{31}d^2`$, and $`k\ge d^2/(2^{14}b)`$. Thus $`aq/2\ge d/(2^{52}b)\gt bT`$. Both errors are $`\exp(-\Omega(d/b))`$. A union bound over at most $NdT$ orders gives one permutation with more than $bT$ true prefix slots per order. The hypothesis $`b\ln(Nv)=o(v)`$ suffices because $`d=\Theta(v)`$. This is an existence argument. The circuits have no random inputs.

For any list of at most $b$ selected true tests at a step, there are more than $`(d/48)^2`$ crossing pairs of fresh eligible mains. Exclude their orders' prefixes, removing at most $`bk\le d^2/2^{13}`$ pairs. Delete a remaining crossing edge. Give each test a distinct unused matching center in its own prefix, possible since fewer than $bT$ centers have been used before each allocation. Only the center of an advance triple is in the eligible interval. Fill the lists to $b$ centers apiece, including the chosen main endpoints. Advance all lists as prescribed, with the deletion after the additions. This uses $`bT\le d/48`$ centers per list in a block.

At every summand with indicator zero the resulting graphs are ordered. Every summand with indicator one sees the raw graphs. [The direct comparison](profiles.md#direct-comparison-and-partner-payment) bounds the loss at the deletion by its (8), and the assigned insertion gains at least its own (8), which is at least as large. All remaining summands weakly increase by [the other pair comparisons](profiles.md#observers-disjoint-from-the-deletion). Thus the same heavier no preserves every selected test.

At an actual yes of rank $i$, select its certificate and a witnessing raw guard. The no has rank at least $i$. Equality leaves the same name enabled below its weight, a contradiction. Restoring the edge and completing a block use only additions. The $`d/24+1`$ blocks each force $T$ strict increases. This proves (7), since $`T\ge d/(2^{54}b^2)`$.

As before, one can retain an arbitrary subset of the weight pairs and fix a new pool and rank for that schedule before the permutation. Advance without deletion at omitted positions. For the retained index $i$ starting at zero it suffices to maintain rank at least $i$. On an overshoot just advance. At equality one only needs at most $b$ true tests forcing any preserving no at the paired weight above $i$. The resulting lower bound is strict above the number of retained pairs.
