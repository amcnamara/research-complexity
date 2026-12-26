# Linear directional rank survives recomputation after vertex filtering

**RANK · reuse · candidate hand proof.** Yes. For native HALF-CLIQUE on $`n=\binom v2`$ labelled edge bits, bounded directional certificates from one polynomial pool still require $`K=\Omega(n)`$ levels. Each test may choose its own [uniform vertex filter (15)](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/control.md#a-different-two-level-test) and recompute **all** pair observations on the result. The argument also covers repeated rounds, even with different fixed expressions per labelled summand. It assumes no ordinary circuit bound.

## Precise claim

The rank is increasing. At the actual rank a yes enables a present-edge conjunction naming at most its weight. Every such name enabled at a no is at least its weight. For each yes of rank $i$ at most $`b-1`$ true tests together imply $`R\ge i`$ on the cube. Count the selected raw guard as one more test and include all entries in the common pool size $N$.

Each test thresholds a sum over pairs. A postprocessing map must increase on the **whole graph cube** and sees only the central bit, the degree multisets of the common and the two exclusive classes, and the multiset of minimum endpoint degrees of edges induced by the common class. Every degree is measured in the graph being observed. The last multiset supplies all induced counts filtered by degree. In each preprocessing round retain the edges between vertices passing a common increasing predicate of their current degree and closed counts above all current degree cutoffs. Fixed edgewise unions and intersections of such branches are also allowed.

For $`d=24\lfloor v/(24\cdot16384)\rfloor`$ the [bound (13)](bound.md#model-and-conclusion) is eventual.

```math
2^{51}b^2\le d,\qquad b\ln(Nv)=o(v)
\quad\Longrightarrow\quad
K\gt(d/24+1)\left\lfloor\frac{d}{2^{51}b^2}\right\rfloor,
\qquad Kb^2=\Omega(n).
```

At fixed $`b\ge2`$ the weight rank attains the order with $`n+1`$ levels. There is no restriction on evaluation cost in the lower bound.

## Why the extra observations do not break the proof

1. The [previous obstruction](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/result.md) lost its examples to a two-round vertex test. [The replacement graph (1)–(5)](graphs.md) makes both endpoints of each potential deletion simultaneous minima at **every** threshold. Their closed counts and those of every other label weakly increase in the move to a heavier no.
2. For each expression, [the indicator (14)](bound.md#when-the-deleted-edge-survives) either certifies that the **entire** old and new graphs survive unchanged or that the filtered old graph is contained in the filtered new graph. Only the unchanged case requires any payment. This handles both observed pairs even when neighborhoods in the ordered case change substantially.
3. [The two reference profiles (6)–(8)](profiles.md) and every indicator depend on the position before any adaptive choices. [The local comparisons (9)–(11)](profiles.md#local-comparisons) bound the one loss by a difference of scores and guarantee a compensating gain at an insertion. Use zero difference in ordered branches. [One permutation (15)](bound.md#one-labelling-before-the-answers) then works for all orders before seeing any certificates. Each step answers the entire selected list with one heavier no. The proof also permits any retained subset of the weight pairs and a new pool fixed for that subset.

## Boundary and decision

[The earlier two-round control](https://github.com/amcnamara/research-complexity/blob/807a7bd6ea63fced0976bbfd851104892c861768/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-filtered/control.md#a-different-two-level-test) rejects an isolated half-clique and now also accepts the new no examples. In contrast, [one positive edge filter (16)–(19)](edges.md) retaining an edge by the number of its common neighbors, followed by a permitted induced-edge score, gives an exact two-level cut on this entire new promise. Four rounds of the four-clique support test preserve every yes and work on the same promise. Both accept balanced eight-partite no graphs. Neither gives directional names on the whole cube.

[Equations (20)–(24)](price.md) price the filters and recomputed tables with shared binary positive gates, give a polynomial class of postprocessing maps and separate certificate terms from exact rank cuts. Only the selector comparison assumes eventual ordinary size at most $`n^A`$ for a fixed $A$. Reducing the number of levels in this model cannot give a growing saving in its $`\lceil\log_2 K\rceil`$ selection budget at bounded $b$. No general negation bound, conditional improvement for HALF-CLIQUE or K3, or discharge of the reuse obligation follows.

**First missing implication.** [Arbitrary positive cuts or guards](price.md#first-missing-implication) have no established short preservation witnesses in one such pool. Reopen the lower bound for general circuits if those witnesses force preserving no inputs at the paired weights strictly above the current rank. For the next structural comparison, allow just the single codegree edge filter before recomputation. Any extension must overcome the exact promise cut in (18), for instance by matching both the surviving partner incidences and the remaining induced counts on a different family. No further assignment is assumed.

## Verification and attribution

[Checks and replay](checks.md) cover fourteen Lean declarations, three adaptive graph histories, the two directions of the incident comparison and the edge-filter controls. A test refuted the intermediate uniform internal-degree cap. The [corrected proof](profiles.md#incident-pairs) uses nine cyclic differences and the observing main to reserve ten incidences. Independent review should target the matching corrections in (7)–(8), the two nested realizations in (9)–(11) and the order of the choices in (15).

* [Batagelj and Zaveršnik, Theorem 2.1](https://arxiv.org/pdf/cs/0202039v1#page=2) treats repeated deletion by a monotone vertex property for a generalized core. See also the [related journal article](https://doi.org/10.1007/s11634-010-0079-y). Here the rule can change across rounds and the needed conclusion compares two incomparable graphs with a prescribed lost edge.
* [Sarıyüce, Seshadhri, Pınar and Çatalyürek, Definitions 1–2](https://arxiv.org/pdf/1411.3312v2#page=3), [conference record](https://doi.org/10.1145/2736277.2741640) and [journal record](https://doi.org/10.1145/3057742), give the clique incidence degrees used by nucleus decompositions. On present edges (16) uses the $`(2,3)`$ and $`(2,4)`$ counts. Our control uses a bounded number of rounds without maximality or connectivity. The exact count on these examples is derived here.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) supplies the positive weighted threshold price. [Kardeş, Theorem 5.2, v1](https://arxiv.org/pdf/2612.00464v1#page=10) gives the conditional baseline for each fixed saving on increasing families in $`\mathrm{P/poly}`$. A polynomial exponent depending on the saving does not yield one exponent for growing savings.

**Priority remains open.** Compared program and historical records, semantic matches, primary statements, available references and citing records under preprint and published identifiers for vertex peeling, generalized cores, clique support, pair profiles and positive threshold costs. The local comparison included arXiv metadata through December 25, S2AG CS v2 of 2026-11-10 with CS citations since 2020, and Crossref links from July 2026. Stale semantic vectors, sparse references, incomplete recent coverage and unchecked differences between editions limit this comparison.
