# Filtering the counted edges still forces linear directional rank

**RANK · reuse · candidate hand proof.** Yes. On native labelled HALF-CLIQUE with $`n=\binom v2`$ edge inputs, a shared polynomial pool and bounded directional certificates still require $`K=\Omega(n)`$. The proof allows every pair of every test to see the induced counts at **all** full-degree cutoffs simultaneously. One labelling works before any adaptive choices. The bound concerns the specified representation. General positive guards and the conditional negation budgets for native HALF-CLIQUE and K3 remain open.

## Exact scope

Take one increasing rank with $K$ levels. At the actual level a yes must enable some raw edge conjunction with weight name at most its weight. Every name enabled at a no must be at least its weight. Each yes of rank $i$ has at most $`b-1`$ true tests together implying $`R\ge i`$ everywhere. Count one more test for the chosen guard and include all entries in the common pool size $N$.

A test thresholds a sum of arbitrary labelled pair maps, each nondecreasing under additions on the whole cube. A map observes the central bit, the three full-degree multisets of common and both exclusive neighbors, and the minimum of the two full degrees on each induced common edge as an **unlabelled multiset**. The tail counts of this last multiset are exactly the filtered counts.

With $`d=24\lfloor v/(24\cdot2048)\rfloor`$, [the rank theorem (11)–(13)](bound.md) gives

```math
2^{36}b^2\le d,\qquad b\ln(Nv)=o(v)
\quad\Longrightarrow\quad
K\gt (d/12+1)\left\lfloor\frac{d}{2^{36}b^2}\right\rfloor,
\qquad Kb^2=\Omega(n).
```

The conclusion is eventual. It uses no ordinary circuit premise and grants free pair maps. At fixed $`b\ge2`$ weight as rank attains the order with $`n+1`$ levels.

## What repairs the earlier examples

1. [The earlier filtered test](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/control.md) detected missing edges inside the stationary high set. [The new construction (1)–(5)](bank.md) makes that set complete. Every variable misses a different stationary neighbor, which still excludes a half-clique. Opposite prefix lengths cancel the dependence on earlier choices even inside the promoted classes. Offset triangular joins in the other component give exactly the requisite $`198m^2-3m`$ edges there before each response.
2. [The local comparisons (6)–(10)](local.md) realize nested profiles separately at each observation, always comparing the same old yes and heavier no. For two observers seeing all active labels, simply adding an edge puts one minimum at the wrong degree. A two-edge switch repairs that minimum. At incident pairs, independent candidates supply the replacements. The first row must have exactly the old number of links. Splitting its links across the two degree classes preserves the whole new histogram. [The direct bound (14)](capacity.md) keeps every old edge on the remaining common set fixed.
3. The two old profiles used to order losses are now independent of the history. [The permutation and induction](bound.md#why-the-labelling-can-be-fixed-first) give a single no preserving all selected tests. The schedule also survives arbitrary omissions of whole weight pairs and fresh comparisons chosen for the retained schedule. This supplies the same obstruction at the new indices for the [moving-window application](https://github.com/amcnamara/research-complexity/blob/fde986beaa9a3b7d6ae1824e2b8c05c4417a69c0/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-induced/price.md#a-surviving-schedule).

## What is paid and what is open

[Table (19)](price.md) buys the added counts at all cutoffs on the entire cube for at most $`2v(v-1)^2+n(v+1)(6n+2n^2)`$ binary positive gates jointly. [Equations (20)–(23)](price.md#paid-combinations) price several classes of comparisons, the certificate terms, actual cuts, guard occurrences, ties and selection. [A seven-vertex example (24)–(28)](tie.md) shows that positive postprocessing of the old pair data and new thresholds alone misses some graph-monotone pair maps. An explicit positive implementation on the original inputs covers the example and a larger class. There is no blanket polynomial upper bound claimed for all free maps.

Only for the conditional receiver assume eventual ordinary size $`n^A`$ at fixed $A$ as an upper bound. With bounded certificates, using $`\lceil\log_2 K\rceil`$ NOTs for selection cannot save a growing number over logarithmic selection by weight. **First missing implication.** An arbitrary small positive cut circuit need not come with the short certificates assumed in this proof. No derivation of those certificates from the ordinary hypothesis or a general negation transcript is supplied. The general reuse obligation remains open.

**Next decision.** Permit the pair tests to operate once on a graph produced by the uniform positive vertex filter (15). [Recomputing degrees on that graph](control.md) gives an exact two-level test on every new example with $`O(n^2)`$ positive gates, including the rank cut. It fails on the full cube at an isolated half-clique. For the obstruction to extend to this operation the first new issue is controlling which neighbors survive the first round at both reference pairs. The present matching of full degrees and induced minima does not ensure this. No further assignment is assumed.

## Checks and attribution

[Verification and replay](checks.md) include fourteen new Lean declarations, three graph histories, 18 nested pairs, 17 tests of the switch, 156 evaluations of the two-round promise and a truth-table comparison through seven vertices for the price test. Independent review should target (2)–(4), the simultaneous upper and lower constraints in (9), and the order of quantifiers in the permutation proof.

* [Czabarka, Dutle, Erdős and Miklós, Theorem 8, v2](https://arxiv.org/pdf/1302.3548v2#page=7), [published record](https://doi.org/10.1016/j.dam.2014.10.012), connects realizations with a fixed joint degree matrix by restricted switches. [Barrus and Donovan, Theorem 3.3](https://arxiv.org/pdf/1507.08212v1#page=7), [published record](https://doi.org/10.1016/j.disc.2017.08.027), gives connectivity with fixed neighborhood degree lists. Here one compares nested realizations at an observed pair, with degrees measured in the full graph and edge minima measured inside its common set. The old and new profiles can differ.
* The related [fixed-degree construction](https://github.com/amcnamara/research-complexity/blob/7f01d61be8768e1849c3a9ac2d8af9bce11d7778/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees/fibre.md) and [neighborhood list extension](https://github.com/amcnamara/research-complexity/blob/7f01d61be8768e1849c3a9ac2d8af9bce11d7778/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-global-degrees/lists.md) concern readers of the actual transcript of a chosen circuit, with free global data. Here the rank can be redesigned, subject to the stated certificate rule. No reader bound is invoked.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7), [published record](https://doi.org/10.1016/j.ipl.2005.09.008), supplies the weighted threshold price. [Valiant, 1986](https://doi.org/10.1137/0215037) gives the classical monotone simulation on a slice. Equations (24)–(28) use the elementary omitted-input implementation on a local vector of incidences. [Kardeş, Theorem 5.2, v1](https://arxiv.org/pdf/2612.00464v1#page=10) gives the conditional fixed-saving baseline. These circuit results are separate from the rank proof.

**Priority remains open.** Compared the program and historical records, semantic matches, primary statements and available citation and reference lists for joint degree matrices, neighborhood degree lists, common neighborhoods, filtered edge counts, slice circuits and weighted thresholds. The local search included arXiv metadata through December 25, S2AG CS v2 of 2026-11-10 with CS citations since 2020, and Crossref links from July 2026. Preprint and DOI lookups overlap. Stale local vectors, sparse references, partial recent coverage and unchecked differences from published editions limit this comparison.
