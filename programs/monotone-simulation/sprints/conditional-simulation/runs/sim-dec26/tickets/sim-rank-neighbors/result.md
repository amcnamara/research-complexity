# Counting high-degree common neighbors still requires linear directional rank

**RANK · reuse · candidate hand proof.** Yes, the obstruction survives one degree cutoff per labelled pair summand. It also survives access to the **entire multiset of degrees of the common neighbors**, under the same requirement that each summand is nondecreasing under graph edge additions. The latter statement is a representation bound even with free scores.

## Exact claim

For native HALF-CLIQUE on $`n=\binom v2`$ labelled edges, use one nondecreasing rank with $K$ levels. At the actual rank require some enabled weight name at most the weight on a yes, and all enabled names at least the weight on a no. Each raw guard is a conjunction of present edges. On each yes require a certificate of the lower rank cut on the whole cube using at most $`b-1`$ true tests from a fixed pool. Include the selected guard as one more test and count all entries in the pool size $N$.

A test thresholds the sum over pairs of individually increasing real summands. Each can use both endpoint degrees, the central bit, the codegree and the number of common neighbors of degree at least its own cutoff. The maps and cutoffs can change with the test and the labelled pair. One cutoff applies to all third vertices in that summand. The proof even permits any increasing map of the bit, the two endpoint degrees and the unlabelled common-degree multiset.

[Theorem (6)](proof.md) gives

```math
Kb^2=\Omega(n)\quad\text{if}\quad
2^{24}b^2\le\lfloor v/256\rfloor,\qquad b\ln(Nv)=o(v).
```

There is no ordinary circuit assumption for this obstruction. For fixed $b$ and polynomial $N$ this requires $`K=\Omega_b(n)`$. The order is sharp for fixed $`b\ge2`$. Use weight as rank with one always enabled entry at each level named by that level. Single weight thresholds certify the cuts. All cutoffs together use at most $`2n^2`$ positive gates. On the active layer every name ties.

## Why the extra observation matters

In [the earlier dense construction](https://github.com/amcnamara/research-complexity/blob/e7e98b8845b2cbc5ffb1d1559edadf53a1676420/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-dense/graph.md#four-coordinates-at-a-step), take the cutoff $`s+2d+1`$ in its notation. Even after insertion a matching pair has only $s$ common neighbors passing it. Each common bank vertex has residual degree at most $`2d`$. A fresh cross-main pair has at least $`s+H-2`$ passing, from the universal vertices and the rest of the core. Multiplying the central bit by the indicator of more than $s$ passing distinguishes the old direct loss from its proposed matching gain. This is a failure of that payment step.

1. [Mirror all common degrees](mirror.md). Independent vertices provide adjustable degrees to an ordered bank outside the core. Anonymous copies follow the numbers of advanced core rows. Named stage copies follow the exact growth of two stage helpers. The direct profiles agree apart from the bit before every step, independent of earlier choices. The weight increments are $`20+53b`$ per step and $`51d-10`$ per completed block.
2. [Compare the old yes directly with the heavier no](profile.md). Every labelled degree increases weakly, even at both deleted endpoints. For a disjoint pair a two-edge exchange gives a supergraph of the yes with both observed rows unchanged from the no and every labelled degree equal to its degree in the no. For incident pairs the new helper has at least the lost degree. The remaining losses to fresh main rows are bounded by comparisons against companion rows missing a higher-degree helper.
3. [Select one response](proof.md#orders-fixed-before-the-roles). Apply the earlier split estimate on each side and the matching exposure separately to the reference arrays for every test **and step**. A single labelling works after adaptive removals. Two companion rows per test on each side cover the remaining losses on exactly the same columns. A single heavier no preserves all selected tests and the guard.
4. [Keep the prescribed advances](proof.md#passing-omissions) through arbitrary omissions of whole pairs. Number the retained pairs anew. The argument defeats one actual surviving schedule of the moving-window receiver even if wiring can be fresh at each leaf.

## Price and boundary

[The one-cutoff order](order.md) includes the external union in addition to the two external row counts, intersection, bit and filtered count. Nested graphs realize every comparison of attainable tuples in that order. Thus at most $`2(v-1)^4`$ tuple choices per pair suffice for a fixed polynomial implementation of an entire polynomial pool. [The price](price.md) includes the filtered tables and the weighted thresholds. Arbitrary nonlinear maps of a full degree list need a separate implementation bound.

For the conditional receiver **assume** ordinary size $`s_0\le n^A`$ eventually with one fixed $A$. Pay the joint positive cost $S$ of the actual rank cuts, $Q$ raw entries and $D$ raw bit occurrences. Including ties and selection gives $`S+D+2Q+2(n+1)s_0+O(n^3+K)`$ binary gates and at most $`\lceil\log_2 K\rceil`$ NOTs. The certificates alone do not construct these cuts. A circuit with $q$ NOTs whose odd transcript cuts have the specified $b$-test certificates must satisfy $`2^q b^2=\Omega(n)`$ in the same range.

[The paid control](control.md) uses further counts across rows to recover the core under every relabelling of the new examples. It has two levels and $`O(n^2)`$ positive gates on that promise. At an isolated half-clique its only name is $n$, too large on this yes. **The first missing implication** is a reason for arbitrary positive cuts to have short certificates of the prescribed kind. [Unrestricted ranks](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#why-arbitrary-ranks-are-the-core-difficulty) and the conditional simulation budgets for HC and K3 remain open at a growing saving.

**Next decision.** Test a count over an endpoint's entire neighborhood at one label-dependent degree threshold. Already at $`s+14d`$ a fresh main vertex sees $`s+2d+3+5r`$ high vertices while a fresh matching endpoint sees only $`s+4r+2`$. Their common high counts agree. This larger observation exposes a difference in the exclusive neighbors. A replacement for the direct payment would be needed.

## Evidence and closest comparisons

[Checks and replay](checks.md) record eleven new Lean declarations, inherited lemmas, exhaustive small orders and finite labelled fixtures. Independent review should check that the bank tracks every history, that the profile realizations permit arbitrary graph-monotone summands, and that the union bound is taken before adaptive selection.

* [Barrus and Donovan, Theorem 2.1](https://arxiv.org/pdf/1507.08212#page=3) treats realizability of neighborhood degree lists. [Theorem 3.3](https://arxiv.org/pdf/1507.08212#page=7) relates whole-list realizations by switches preserving that information. Our exchange for one observed pair preserves every vertex degree and two specified rows. Our order lemma prescribes a single common-neighbor count in nested graphs.
* [Bardenet and Maillard, Lemma 1.1](https://arxiv.org/pdf/1309.4029#page=2) gives Hoeffding's sampling comparison used in the earlier matching calculation. [Krajíček and Oliveira, Theorem 2](https://arxiv.org/pdf/1704.06241#page=3) uses locality and overlap conditions on oracle rectangles. Here a score may sum over all labelled pairs with a restriction on what each summand observes.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) gives the positive implementation of the outer weighted threshold. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives each fixed saving under the polynomial ordinary-size assumption. The result here limits one proposed route to an unbounded saving.

**Priority open.** Compared program and historical records, the academic graph and primary sources under common-neighbor degrees, neighborhood degree lists, graphical realizations, switches, monotone clique tests and weighted thresholds. Checked available reference and citation records under preprint and publication identifiers. Coverage includes S2AG CS v2 dated 2026-11-10 with CS citations from 2020, Crossref links from July 2026 and arXiv metadata through December 25. Historical vectors were stale, and some identifiers and reference lists were unavailable. The recent negation result was compared in its preprint version.
