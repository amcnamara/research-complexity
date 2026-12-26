# Bounded directional certificates with a filtered induced count

Take $`n=\binom v2`$ labelled edge bits and HALF-CLIQUE at threshold $`\lceil v/2\rceil`$. Use one increasing rank $R$ with values from zero to $`K-1`$. Each entry is a level, a conjunction of present edges and a weight name from zero to $n$. At the actual rank some enabled name on each yes must be at most its weight. Every enabled name on each no must be at least its weight.

A test thresholds a sum over labelled pairs. At each pair allow an arbitrary real function of the bit, the full degree multisets of common and both exclusive neighbor classes, and [the minimum degrees on induced edges (6)](local.md). The function at each pair must be nondecreasing on the full graph cube. Pair functions and cutoffs may differ across tests and pairs. The minimum-degree multiset supplies all filtered edge counts simultaneously, including the unfiltered count.

At each yes of rank $i$ require at most $`b-1`$ true tests from a common pool that together imply $`R\ge i`$ on the entire cube. The selected guard counts as one further test, by thresholding a sum of central bits. Include every entry in pool size $N$.

**Theorem.** Let $`d=24\lfloor v/(24\cdot2048)\rfloor`$. For positive integers $N,b$ satisfying

```math
2^{36}b^2\le d,\qquad b\ln(Nv)=o(v),\qquad
T=\left\lfloor\frac{d}{2^{36}b^2}\right\rfloor ,
\qquad (11)
```

we have for all sufficiently large $v$

```math
K\gt (d/12+1)T,\qquad Kb^2=\Omega(n).
\qquad (12)
```

There is no ordinary circuit hypothesis in this claim. It holds even granting all these scores and the rank for free. At fixed $b$ and polynomial $N$ the number of levels must be linear in $n$ or greater.

## Why the labelling can be fixed first

The old [one-permutation estimate](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/bound.md#a-permutation-fixed-before-the-responses) used only a fixed weight schedule, two old reference profiles per position and a matching of $r$ central outside slots. All three are available here.

In [the modified construction](bank.md) let $`w_r`$ be the weight at synchronization $r$. The old yes and temporary no at step $j$ have respective weights

```math
w_r+2999bj,\qquad w_r+2999b(j+1)-1,\qquad 0\le j\lt T .
\qquad (13)
```

The starting weight is fixed before labelling. Block increments and costs are independent of the chosen slots. For each block, step and test, order **all** labelled pairs by decreasing

```math
\Delta_{uv}=\max(0,f_{uv}(U)-f_{uv}(V)),
```

breaking ties by label, with $U,V$ from [the direct comparison](local.md#direct-and-disjoint-pairs). By (1)–(6) these profiles, even with all cutoffs, are independent of the actual history. The orders therefore precede the permutation.

For completeness, let $`k=\lfloor d^2/(128b)\rfloor`$. In a uniform permutation, expose the $r$ disjoint matching slots in sequence. For the first $k$ pairs of one order let $`g_i`$ count the incidences at label $i$. If $Z$ sums $`g_i/v`$ over the $`2r`$ exposed labels, successive conditioning gives

```math
\mathbb E\exp Z\le
 \left(1+\frac{2(\mathrm e-1)k}{v(v-2r)}\right)^{2r}
 \le\exp(k/(8v)).
```

Use the chord bound on $`[0,1]`$, $`\sum_i g_i=2k`$ and $`v\ge64r`$. Touching more than half the prefix pairs ever costs probability at most $`\exp(-3k/(8v))`$. Until that happens a fresh slot hits the prefix with conditional probability at least $`q=k/(2n)`$. Treat every slot starting after that event as a hit. For the hit count $J$, iterating the conditional bound on $`2^{-J}`$ gives

```math
\Pr[J\le rq/2]\le 2^{rq/2}(1-q/2)^r
\le\exp(-(1-\ln2)rq/2).
```

Here $`v\le4096d`$, $`n\le2^{23}d^2`$, $`k\ge d^2/(256b)`$, so $`rq/2\ge d/(2^{35}b)\gt bT`$. Both errors are $`\exp(-\Omega(d/b))`$. A union bound over at most $NdT$ orders gives one labelling with more than $`bT`$ genuine prefix slots for each order. This is an existence argument for the witness graphs.

## One no and the retained induction

Given any selected list of at most $b$ tests, consider the cross pairs of remaining central mains. There are more than $`(d/8)^2`$ since each side has at least $`r-bT`$ choices. Excluding the first $k$ pairs of each order removes at most $`d^2/128`$. Delete a remaining pair. For each selected order allocate a different fresh central matching slot in its prefix. Fewer than $`bT`$ central slots were spent before each allocation, and the shifted slots never consume central ones. Fill to $b$ choices per list, including the deletion endpoints and all allocated slots.

The [local comparison](local.md) bounds the loss at the deletion by its own $`\Delta`$ for each selected test. Its assigned insertion gains at least that much, by prefix order and monotonicity at the insertion. Every other summand is preserved or increases on the **same** heavier no. This preserves all selected tests, including the chosen guard.

Retain any nonempty subsequence of $p$ whole weight pairs (13), with new indices starting at zero. Even with a fresh rank and pool after this choice, $p$ levels cannot suffice if at a retained equality every yes of that weight and rank has at most $b$ true tests forcing all preserving no graphs at the paired weight to have strictly higher rank. Indeed maintain a yes with rank at least the number of retained pairs already passed. At equality on a retained pair take the common no and then restore the deleted edge. On an omitted pair or an overshoot advance without deletion. Complete blocks as specified. All restorations, fills and completions are increasing. This reaches rank at least $p$.

The directional conditions would supply exactly that strict increase on the first $K$ pairs if available. The tests force the lower cut and a tie would enable a name strictly below the no weight. This proves (12), since $`T\ge d/(2^{37}b^2)`$. In particular the [surviving schedule argument](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/price.md#a-surviving-schedule) still applies at the retained indices, using the increasing weights (13) for the anchor bins. The rank and comparisons can be chosen after the schedule, and the permutation is then fixed before any slot choices.
