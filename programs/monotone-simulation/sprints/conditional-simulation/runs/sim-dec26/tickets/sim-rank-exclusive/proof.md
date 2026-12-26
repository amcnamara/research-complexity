# Simultaneous payment with whole neighborhoods

Use [the directional model](https://github.com/amcnamara/research-complexity/blob/c96282fde0e31d3c2f4b89f2f1a1432595fe79da/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-neighbors/proof.md) on native HALF-CLIQUE, where $`n=\binom v2`$ and $`h=\lceil v/2\rceil`$. Positive here means nondecreasing under adding graph edges. Write $`d_i`$ for vertex degree and $`x_{ij}`$ for an edge bit.

One test applies a lower threshold to a sum over all labelled pairs of increasing real values. In particular at pair $`i,j`$ a summand can use the two degrees, central bit, codegree and

```math
\sum_{z\ne i}x_{iz}[d_z\ge a_{ij}],\qquad
\sum_{z\ne j}x_{jz}[d_z\ge b_{ij}],\qquad
\sum_{z\ne i,j}x_{iz}x_{jz}[d_z\ge c_{ij}].
\qquad (5)
```

Allow different cutoffs at the two endpoints, a separate common cutoff, and different choices in each test and at every labelled pair. The first two counts include the other endpoint when adjacent. More strongly, the lower bound allows every summand to be an arbitrary increasing function of the bit and [three full multisets of degrees](profiles.md), even at no charge. This covers all counts in (5) and also allows omitting the other endpoint. Each map must itself be increasing on the graph cube. No symmetry across different pairs is assumed.

Use one increasing rank with values $`0,\ldots,K-1`$. At the actual rank a yes has some enabled name at most its weight and every name enabled at a no is at least its weight. Entries specify a rank, a conjunction of present edges and a name in $`\{0,\ldots,n\}`$. At every yes of rank $i$ at most $`b-1`$ true tests together imply the lower cut $`[R\ge i]`$ on the cube. Count the chosen guard as a further test by thresholding its edge sum. Count the entire entry list in the common pool size $`N\ge1`$.

**Claim.** Take $`d=\lfloor v/512\rfloor`$. With positive integer budgets satisfying

```math
2^{32}b^2\le d,\qquad b\ln(Nv)=o(v),\qquad
T=\left\lfloor \frac{d}{2^{32}b^2}\right\rfloor
\qquad (6)
```

we have, for all sufficiently large $v$,

```math
K\gt T\left(\lfloor d/3\rfloor-\lceil d/4\rceil+1\right),
\qquad Kb^2=\Omega(n).
\qquad (7)
```

No ordinary circuit premise enters (7). In particular fixed $b$ and polynomial $N$ require a linear number of rank levels.

## The scheduled statement

In [list (4)](graph.md#exact-weights) retain any nonempty subsequence of $p$ whole pairs. Give them new indices $`0,\ldots,p-1`$. Even after this choice, with fresh rank and pool, the following is impossible with $p$ levels. For each retained pair $`(w,w')`$ of new index $i$, each yes at weight $w$ and rank $i$ has at most $b$ true tests such that every no of weight $w'$ preserving them has strictly larger rank.

The directional conditions imply this statement's certificate requirement on the first $K$ pairs if there are that many pairs. A preserving no has rank at least $i$ by the cut and cannot tie because it would enable a name at most $`w\lt w'`$. Thus the scheduled impossibility gives the strict bound in (7). The number of blocks is linear in $d$, and $`T\ge d/(2^{33}b^2)`$, giving the asymptotic bound.

## One labelling

For every test, block $r$ and step $j$ fix the order of **all** unordered pairs by decreasing

```math
\Delta_{ik}=\max(0,f_{ik}(U)-f_{ik}(V)),
\qquad (8)
```

breaking ties by label. Here $`f_{ik}`$ is the summand at the pair. The two attainable [reference profiles](profiles.md#the-direct-profiles-before-the-step) have equal endpoint degrees and identical data on the two exclusive sides. Their entries are determined solely by $`r,j`$ and the size parameters. All orders are therefore fixed before assigning any roles to labels, even for adaptive choices within a block.

Randomly permute all $v$ labels once. Put $`k=\lfloor d^2/(128b)\rfloor`$. For each order we need more than $bT$ of its first $k$ pairs among the $r$ central matching slots of its block. These $r$ disjoint edges have uniformly sampled labels. The [matching exposure](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/proof.md#prepare-both-orders-of-payment-before-assigning-labels) applies with $r$ slots. Here are the estimates to fix all constants.

Let $`g_i`$ count edges of the prefix incident to $i$. For $Z$ the sum of $`g_i/v`$ over the $`2r`$ sampled labels, the sampling comparison and exponential chord bound give

```math
\mathbb E\exp Z\le\left(v^{-1}\sum_i \exp(g_i/v)\right)^{2r}
\le\exp(4r(\mathrm e-1)k/v^2)\le\exp(k/(8v)).
```

This uses $`\sum_i g_i=2k`$ and $`v\ge64r`$. The chance that these labels meet more than half the prefix edges is at most $`\exp(-3k/(8v))`$. Until such a violation, reveal the slots successively. Each next edge belongs to the prefix with conditional probability at least $`q=k/(2n)`$. Count every trial after a violation as a hit. For the resulting hit count $A$,

```math
\Pr[A\le rq/2]\le2^{rq/2}\mathbb E2^{-A}
\le2^{rq/2}(1-q/2)^r\le\exp(-(1-\ln2)rq/2).
```

Without a violation these are real hits. Since $`v\le564d`$, $`n\le2^{18}d^2`$ and $`k\ge d^2/(256b)`$, we have

```math
rq/2=rk/(4n)\ge d/(2^{30}b)\gt bT.
```

Both failure terms are $`\exp(-\Omega(d/b))`$. A union bound over at most $NdT$ orders succeeds by (6). Fix such a labelling. No independence between orders is required.

## One response and the rank induction

Each side has at least $`r-bT\gt d/8`$ fresh central main slots. With at most $b$ selected tests, exclude from the cross pairs the first $k$ pairs in each selected order. This removes at most $`bk\le d^2/128`$ possibilities. Choose one remaining pair $e$. For each selected test take an unused central matching edge in its prefix. This is possible even at the last choice since at most $`bT-1`$ central matching slots have then been used. The other two slots of every spent triple are outside the central interval.

Fill to $b$ central matching slots. On each main side fill to $b$ fresh central choices including the endpoint of $e$. Advance all their triples and update all supports as prescribed. Delete $e$. This gives a heavier no. For each selected test its loss at $e$ is at most $`\Delta_e`$. Its assigned matching edge gains at least its own entry in (8), at least $`\Delta_e`$. [All other pairs](profiles.md#a-switch-for-every-pair-except-the-deletion) keep at least their old values. Consequently every selected test, including the designated guard when present, is preserved on the very same no.

Start at the first synchronization in the list. Maintain a yes of rank at least the number of retained pairs already passed. At retained equality use the response, force a strict rank increase on the no, and restore the edge. At any overshoot or omission make the same numbers of fresh advances and support updates without deleting. Complete the remaining advances at each block boundary. The latter operations are monotone, and (3)–(4) give the required weights along every history. This reaches rank at least $p$ with only $p$ values, a contradiction.
