# A directional rank bound with edges inside the common neighborhood

Let $`n=\binom v2`$ for labelled HALF-CLIQUE at threshold $`\lceil v/2\rceil`$. A test thresholds a sum of arbitrary real functions, one per unordered pair. Each function must increase weakly on the full graph cube and use only [the profile](comparisons.md) at its own pair. The profile includes the **count** of induced edges, with no list of their endpoints. No invariance across labelled pairs or across tests is required. A raw conjunction of present edges is a special test obtained by thresholding a sum of central bits.

Use one increasing rank $R$ with values $`0,\ldots,K-1`$. Each entry gives a rank, a raw conjunction guard and a weight name from zero through $n$. At the actual rank, every yes has an enabled name at most its weight and every name enabled on a no is at least its weight. Assume that at each yes of rank $i$ some at most $`b-1`$ true tests jointly imply $`R\ge i`$ **on the whole cube**. Include all entries in the shared pool size $N$, counting the selected guard as one further test in the budget $b$.

**Theorem.** With $d$ as in [the construction](graphs.md) and $`N,b\ge1`$, suppose

```math
2^{36}b^2\le d,\qquad b\ln(Nv)=o(v),\qquad
T=\left\lfloor\frac d{2^{36}b^2}\right\rfloor .
\qquad (10)
```

Then for all sufficiently large orders,

```math
K\gt (d/12+1)T,\qquad Kb^2=\Omega(n).
\qquad (11)
```

This bound allows even free scores and free rank computation. In particular for fixed $b$ a polynomial pool requires linear rank. No premise on ordinary size is used. This extends [the previous rank proof](https://github.com/amcnamara/research-complexity/blob/33e95e6b328ac6adc353c9a37507778c22e7cc3a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-exclusive/proof.md) with a different graph and simultaneous local comparisons.

## Stronger scheduled claim

Retain any nonempty subsequence of $p$ whole pairs in (5) and number them anew from zero. Allow a fresh rank and pool for that subsequence. With $p$ levels it is impossible to meet even the following condition. At each retained pair $`(w,w')`$ with new index $i$, every yes of weight $w$ and rank $i$ has at most $b$ true tests such that every preserving no of weight $`w'`$ has strictly larger rank.

Indeed, the directional model would meet this requirement for the first $K$ pairs if $K$ were at most their available number. Preserve both the lower cut certificate and a guard with name at most $w$. Rank cannot decrease, and a tie on a no would force its weight at most $w$. Thus the scheduled claim implies (11) using $`T\ge d/(2^{37}b^2)`$ and $`v\le4096d`$.

## A permutation fixed before the responses

For every test, block and step, order all pairs by decreasing

```math
\Delta_{uv}=\max(0,f_{uv}(U)-f_{uv}(V)),
\qquad (12)
```

with fixed ties. Here $`f_{uv}`$ denotes this test's summand at that labelled pair. The [two reference profiles](comparisons.md#reference-profiles) including (6) are attainable and known before permuting the labels. They do not depend on any earlier choices. The first $`k=\lfloor d^2/(128b)\rfloor`$ pairs in each order must supply more than $`bT`$ central matching slots in its block.

Permute all labels uniformly once. Fix one order and expose its $r$ disjoint central matching slots in sequence. Write $`g_i`$ for the number of prefix pairs incident to label $i$, so $`\sum_i g_i=2k`$. For $Z$ the sum of $`g_i/v`$ over the $`2r`$ labels exposed, condition at each individual draw. The chord bound on the exponential gives

```math
\mathbb E e^Z
 \le \left(1+\frac{2(\mathrm e-1)k}{v(v-2r)}\right)^{2r}
 \le \exp(k/(8v)),
```

since $`v\ge64r`$. The probability that exposed labels ever touch more than half the prefix pairs is at most $`\exp(-3k/(8v))`$. Until this happens the next slot hits the prefix with conditional probability at least $`q=k/(2n)`$. Count all slots starting after a violation as hits. For the resulting total $J$,

```math
\Pr[J\le rq/2]\le 2^{rq/2}\mathbb E2^{-J}
 \le 2^{rq/2}(1-q/2)^r
 \le \exp(-(1-\ln2)rq/2).
```

Without a violation these are genuine hits. Here $`n\le2^{23}d^2`$, $`k\ge d^2/(256b)`$, so $`rq/2=rk/(4n)\ge d/(2^{35}b)\gt bT`$. Both errors are $`\exp(-\Omega(d/b))`$. There are at most $NdT$ orders. By (10) there is a single permutation meeting every requirement. This uses only existence, with no random choice in the representation.

## Preserving all selected tests on one no

At each step at least $`r-bT\gt d/8`$ central choices remain on each side. From the available cross pairs discard the first $k$ of each of at most $b$ selected orders. At most $`bk\le d^2/128`$ pairs disappear. Choose a remaining deletion $e$. For each selected order take a distinct fresh central matching slot in its prefix. Fewer than $`bT`$ central slots can already have been used at any such choice. The noncentral shifts in (2) never consume central slots.

Fill all three lists to $b$ fresh choices, including the endpoints of $e$ and the selected matching slots. Perform the step with deletion. For each selected test its loss at $e$ is at most (12). Its assigned insertion gains at least the corresponding (12), hence covers the loss. By the [disjoint and incident comparisons](comparisons.md#disjoint-observation), every other summand is preserved or increased. Thus this one heavier no preserves all selected tests.

Start at the first synchronization with a yes. Its rank is at least zero. At every retained position with rank equal to the number of retained positions already passed, use the claimed certificate and this common response. The no has strictly larger rank. Restoring $e$ returns to a yes with at least that rank. At an omission or an overshoot advance the same numbers of slots without deletion. Every synchronization and restoration only adds edges. Formula (5) holds at each position including after skipped pairs, so the induction reaches rank at least $p$ with just $p$ values. This proves the stronger claim.
