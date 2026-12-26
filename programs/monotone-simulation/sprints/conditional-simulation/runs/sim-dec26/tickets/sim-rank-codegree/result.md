# Linear directional rank after codegree filtering

**RANK · reuse · candidate hand proof.** Yes. The obstruction extends to one uniform codegree cutoff chosen separately by each test, followed by full recomputation on the resulting graph. On native HALF-CLIQUE with $`n=\binom v2`$ labelled edge inputs, bounded directional certificates from a common polynomial pool still force $`K=\Omega(n)`$. The proof uses no ordinary circuit assumption.

## Scope and argument

Take an increasing rank with $K$ levels. At its actual rank a yes enables some present-edge conjunction naming at most its weight. Every name enabled on a no is at least its weight. For a yes of rank $i$ require at most $`b-1`$ true tests jointly implying $`R\ge i`$ on the cube. Include one more test for the selected guard and count all entries in the common pool size $N$.

Each test filters the original graph by retaining a present edge if its endpoints have at least $t$ common neighbors. It then thresholds a sum of labelled pair maps. Each map increases on the entire graph cube and sees the central bit, the three degree multisets of the common and exclusive neighbor classes and all degree minima on induced common edges as a multiset. All degrees and neighborhoods are recomputed. The proof even allows each summand its own fixed expression of codegree filters, unions and intersections, with uniform cutoff within any one filter.

At $`d=24\lfloor v/(24\cdot32768)\rfloor`$, [the rank theorem (7)](bound.md) gives, eventually,

```math
2^{53}b^2\le d,\qquad b\ln(Nv)=o(v)
\quad\Longrightarrow\quad
K\gt(d/24+1)\left\lfloor\frac{d}{2^{53}b^2}\right\rfloor,
\qquad Kb^2=\Omega(n).
```

1. [The previous promise test (18)](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/edges.md#exact-counts-and-failures-away-from-the-promise) stripped the common prefixes from the partner rows. [Twenty fixed tripartite blocks (1)–(4)](blocks.md) now raise the support of the peripheral edges while keeping the deletion at minimum codegree. Every persistent edge has at least its old codegree. A cutoff either leaves both graphs unchanged or gives ordered graphs.
2. [The raw comparison (5)–(6)](profiles.md) uses equal increments on old nonsupply labels and symmetric exclusive lists. A new block column always misses a chosen candidate. A new block observer seeing the opposite endpoint has four visible boundaries whose incidences suffice for the first row. These are the two extra requirements beyond the [prior local proof](https://github.com/amcnamara/research-complexity/blob/130336b17eb41dca57a89066423c218affb3a764/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-recompute/profiles.md).
3. [The masked order (8)–(9)](bound.md#fixing-the-orders) uses only the position, fixed pool and raw reference profiles. One permutation works before adaptive responses. A single heavier no preserves the entire selected list, forcing a strict rank increase. The argument survives arbitrary omission of schedule pairs with a new pool fixed before that permutation.

## Control and decision

[The partner check (10)–(11)](control.md) shows why the old separator accepts the new no inputs. At the old cutoff the inserted partner gains sixteen common labels. Its induced count remains above threshold despite the main deletion. Even a single block with the joined clique suffices for a false positive. This preserves the earlier exact result on its original promise.

[Equations (12)–(14)](control.md#exact-binary-gate-cost) price shared binary positive filters, recomputation, paid maps, guards, actual cuts and selection. Fixed $`b\ge2`$ admits the matching order by weight rank. Only the conditional selector assumes eventual ordinary size at most $`n^A`$ for fixed $A$. Reducing this level count cannot save a growing number of NOTs in that selector. The general reuse obligation and the conditional budgets for native HALF-CLIQUE and K3 remain open.

**First missing implication.** A general positive guard or rank cut need not come equipped with a short witness from this pool. For an arbitrary circuit, take the inputs of its NOT gates in topological order as a binary rank $R$, most significant first. It increases on comparable inputs since prior NOT values agree at the first difference. For output $F$ a sufficient reopening condition is that every relevant yes of rank $i$ has at most $b$ true tests from one such pool forcing $`2R+F\ge 2i+1`$ everywhere. Even forcing all preserving no inputs at the paired weight above $i$ suffices. With $q$ NOTs that would imply $`2^q b^2=\Omega(n)`$. No such transfer is proved.

**Next structural test.** Let a single filter use different cutoffs for different input edges. Even cutoffs zero and $v$ allow an arbitrary fixed edge mask. Keeping the deletion but discarding one other present edge makes both alternatives in (4) fail. A pool of the $n$ masks each discarding a single edge includes such a mask for every labelling. This refutes the local dichotomy for that operation alone. To extend the argument one would need simultaneous profile comparisons on the partially retained graphs or a replacement for (4). No further assignment is assumed.

## Evidence and attribution

[Verification and replay](checks.md) cover seven Lean declarations, 26 graph snapshots, 208 new observer cases, 2,288 block-column tests and thirteen moving partners. The construction, incidence argument and permutation proof remain hand derivations. Independent review should target the supply and block coverage in (3)–(4), the two allocations in (5)–(6), and the labelling quantifiers in (8)–(9).

* [Wang and Cheng, Definitions 1–2, p. 813](https://vldb.org/pvldb/vol5/p812_jiawang_vldb2012.pdf#page=2), [published record](https://doi.org/10.14778/2311906.2311909) and [preprint](https://arxiv.org/pdf/1205.6693#page=2) identify triangle support with the common-neighbor count and define the truss using a minimum support condition, crediting Cohen. Our one simultaneous round can differ from the iterated truss. The proof needs a common support floor and edgewise comparisons across two incomparable inputs.
* [Sarıyüce, Seshadhri, Pınar and Çatalyürek, Definitions 1–2](https://arxiv.org/pdf/1411.3312v2#page=3), [conference record](https://doi.org/10.1145/2736277.2741640) and [journal record](https://doi.org/10.1145/3057742), treat clique incidence counts. The old control uses their $`(2,3)`$ and $`(2,4)`$ supports on present edges without maximality or connectivity.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) supplies the positive weighted threshold bound. [Kardeş, Theorem 5.2, v1](https://arxiv.org/pdf/2612.00464v1#page=10) supplies the fixed-saving conditional baseline. Neither supplies the short-witness premise here.

**Priority remains open.** The comparison used the scoped and historical indexes, semantic search and primary texts with available references and citing records under preprint and DOI identifiers. Terms included codegree, common neighbors, triangle support, truss decomposition and clique incidence. The local snapshots include arXiv metadata through December 25, S2AG CS v2 of 2026-11-10 with CS citations since 2020 and Crossref links from July 2026. Sparse reference lists, stale vectors, overlapping editions and incomplete recent coverage limit this check.
