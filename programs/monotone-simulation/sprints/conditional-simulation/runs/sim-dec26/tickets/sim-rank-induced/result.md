# Counting edges among common neighbors still requires linear directional rank

**RANK · reuse · candidate hand proof.** The obstruction persists on native labelled HALF-CLIQUE. Even with the extra induced edge count, a bounded number of tests from a polynomial pool forces linearly many rank levels. Filtering **the counted edges themselves** by endpoint degree gives a two-level answer on the new examples, with a specific failure on the full cube.

## The claim

Use $`n=\binom v2`$ edge bits and threshold $`\lceil v/2\rceil`$. Take one increasing rank with $K$ levels. At the actual rank some enabled weight name on each yes must be at most its weight, and every enabled name on a no must be at least its weight. Entries use conjunctions of present edges. On each yes require up to $`b-1`$ true tests jointly implying the lower cut at that rank **everywhere**. Count the chosen guard as one further test and all entries in the pool size $N$.

Each test thresholds a sum over labelled pairs. At each pair allow an arbitrary graph-monotone real map of the central bit, the three full degree multisets of common and both exclusive classes, and the **number** of edges induced by the common neighbors. The functions can be different at every pair and in every test. [Theorem (10)–(11)](bound.md) gives

```math
Kb^2=\Omega(n)
\quad\text{for}\quad
2^{36}b^2\le24\left\lfloor v/(24\cdot2048)\right\rfloor,\qquad
b\ln(Nv)=o(v).
```

For fixed $`b\ge2`$ and polynomial $N$, weight as rank attains the order of this lower bound. No ordinary circuit premise enters the proof. Even free evaluation of the profile maps would leave the obstruction.

## Why the previous separator fails here

[The previous comparison](https://github.com/amcnamara/research-complexity/blob/33e95e6b328ac6adc353c9a37507778c22e7cc3a/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-exclusive/result.md#claim-and-scope) used an independent outside bank. An induced edge threshold gated by the central bit then detected the main deletion without gaining at the matching insertion. The replacement changes both the graph and the comparison.

* [Equations (3)–(4)](graphs.md#why-the-direct-edge-count-is-independent-of-slot) cancel the dependence on each main slot. Edges inside two list cliques compensate exactly for the changing intersections with the other rows. A dense bank with prescribed missing pairs matches this count without forming a half-clique. Shifted paths inside it supply the precise increase from earlier choices.
* [The local comparisons](comparisons.md) also cover observers far from the deletion who count the lost edge internally. For an incident pair losing a common neighbor, three helpers replace it. Reassigning the old internal edges under a degree cap makes it possible to realize **both** profiles on nested graphs while preserving the exact induced count.
* [One fixed permutation](bound.md#a-permutation-fixed-before-the-responses) then supplies a heavier no preserving all selected tests simultaneously. The weight pairs are fixed independently of the choices. The induction survives arbitrary omissions of whole pairs and fresh rank and test choices after those omissions.

## Costs and limits

[Price (14)–(16)](price.md) gives all induced thresholds at one pair for $`4n+2n^2`$ positive gates and charges the full pool at a fixed polynomial degree. The stated implementations cover arbitrary graph-monotone scores of the unfiltered row sizes, central bit, codegree and induced count, and increasing combinations with the earlier degree-filtered scores as specified in (15). The wider representation bound needs no polynomial implementation for all free profile maps.

[Price (17)](price.md#conditional-receiver-and-boundary) separately charges the actual rank cuts, the one-sided certificate terms, guard occurrences, ties and selection. Assuming ordinary size $`s_0\le n^A`$ eventually for fixed $A$ only in this receiver, a selector using $`\lceil\log_2 K\rceil`$ NOTs cannot obtain a growing saving with bounded certificates. For an arbitrary circuit with $q$ NOTs the bound $`2^q b^2=\Omega(n)`$ requires the analogous short certificates at the odd cuts of its negation transcript. **First missing implication.** No derivation of those certificates from polynomial cut size or small ordinary size is known here. General positive redesign and the conditional budgets for HC and K3 remain open.

**Next decision.** In [the paid control (13)](control.md) require both endpoints of an induced edge to meet a high degree threshold. The high common set at the main edge is complete, whereas the outside copies still miss a fixed matching. This extra observation gives two levels and $`O(n^3)`$ positive gates on the constructed promise, and fails at an isolated half-clique. An extension of the obstruction to this observation needs to address the distribution of the missing edges within degree classes. No new assignment is presumed.

## Evidence and comparison

[Verification and replay](checks.md) include nine new Lean declarations, three graph histories, fifteen nested realizations, 156 promise checks and exhaustive small comparisons for the price. Independent review should particularly check the degree capacity in the incident case, the timing of path additions and the quantifier on the single labelling.

* For a present central edge the added count equals the number of four-cliques through it. [Jain and Seshadhri, WSDM 2020, page 1](https://arxiv.org/pdf/2001.06784v1#page=1) define such per-edge clique counts. Here the central edge may also be absent. The question concerns simultaneous preservation across a deletion.
* [Barrus and Donovan, Theorem 3.3](https://arxiv.org/pdf/1507.08212v1#page=7), published in [Discrete Mathematics](https://doi.org/10.1016/j.disc.2017.08.027), connects graphs with identical neighborhood degree lists by switches. The comparison here uses one observed pair at a time and also controls its internal edge count.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7), [published version](https://doi.org/10.1016/j.ipl.2005.09.008), supplies the weighted threshold implementation. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) is the preprint baseline for each fixed saving under the ordinary-size premise. Neither external statement is needed in (11).

**Priority open.** Compared the program and historical records, semantic paper matches, primary statements, and available citation and reference lists under preprint and publication identifiers. Topics included common neighbors, induced edges, local clique counts, edge graphlet orbits, neighborhood degree lists, degree realizations and weighted thresholds. Coverage included S2AG CS v2 of 2026-11-10 with CS citations from 2020, Crossref links from July 2026 and arXiv metadata through December 25. Stale historical vectors, sparse references and differences between preprint and publication records limit the comparison.
