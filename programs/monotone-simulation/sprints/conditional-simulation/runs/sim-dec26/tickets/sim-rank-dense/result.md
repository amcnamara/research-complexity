# Dense degree and codegree comparisons still require linear directional rank

**RANK · reuse · candidate hand proof.** On native HALF-CLIQUE the answer is **yes** for a bounded number of simultaneous tests from a polynomial pool. The [previous comparison](https://github.com/amcnamara/research-complexity/blob/ece20ba8850bb4984c5a028081451f21ff71c476/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-paired/result.md) left dense codegree scores open because a positive common-neighbor count distinguished the previous examples. Here outside edges start at exactly the degree and codegree of the proposed deletion. A separate argument pays for changes to the other pairs incident with either endpoint.

## Claim

Use $`n=\binom v2`$ labelled bits, target clique size $`h=\lceil v/2\rceil`$ and a common nondecreasing rank $`0\le R\lt K`$. At the actual rank a yes must enable a name at most its weight, and all names enabled on a no must be at least its weight. Use a polynomial list of raw conjunction guards, with repetitions permitted. For each yes at rank $j$ assume that at most $`b-1`$ true tests together imply $`R\ge j`$ on every input. Count the chosen guard as one further test and count the full list in the pool size $N$.

Each test thresholds a sum over **all** pairs. Each summand is an increasing real value depending only on the two endpoint degrees, their edge bit and the number of common neighbors. Allow arbitrary labelled maps, endpoint asymmetry and different choices in every test. The result even allows monotonicity only under adding edges to the two rows, [using the union size in addition to the intersection size](unions.md). There is no ordinary circuit premise for the obstruction.

[Theorem and proof](proof.md) give

```math
Kb^2=\Omega(n)\qquad
\text{when}\quad
2^{24}b^2\le\lfloor v/64\rfloor,\qquad b\ln(Nv)=o(v).
```

In particular $`K=\Omega_b(n)`$ for fixed $b$ and polynomial $N$. For fixed $`b\ge2`$ the order is sharp. Take rank equal to weight, one true guard named by that weight at every level, and the shared direct-bit counting table at cost at most $`2n^2`$ positive gates. One comparison certifies the lower cut. Every name ties, so the rank alone gives no answer on its layer.

## How one deletion pays all the tests

1. [Match the direct edge](graph.md#four-coordinates-at-a-step). A tripartite graph away from the residual clique has a supply of outside edges with common-neighbor count $`h+4r`$ at block $r$. Rank the direct differences of all labelled pairs at the shared tuple before assigning roles. A random matching supplies a large difference for each selected test. Delete a core edge below all the corresponding prefixes.
2. [Isolate the remaining losses](graph.md#all-remaining-incident-pairs). New helpers of opposite colors cover almost every third vertex. A fresh main row on the same side still loses a common neighbor. A companion starts with one fewer common neighbor with that row and gains exactly the missing one. This produces a gain at precisely the relevant cutoff.
3. [Use the same columns](split.md). For a nonnegative array of differences, expose a random half of the labels. If many endpoints are expensive, many of them are still unexposed with at least half their cost visible. The first positions in a common order would then have unusually few companions. Instead, after fixing a good split, two companion rows per chosen test suffice on each side, even through adaptive removals. This works for mass concentrated on one column.
4. [Return to the same yes chain](proof.md#a-simultaneous-response). Use one heavier no preserving every selected test and the chosen guard. Its rank must strictly increase at an equality. Restore the edge. Spend the same advances at omitted pairs and at overshoots. This proves the stronger scheduled statement through **arbitrary omissions of whole pairs**, numbering the surviving pairs anew and allowing fresh wiring at every leaf. It defeats [one actual surviving schedule](price.md#one-actual-surviving-schedule) in the moving-window construction.

For the broader monotonicity reading the first version of the graph loses neighborhood union size at future stage helpers. [Reserving one helper per triple](unions.md#one-failure-and-one-repair) fixes that failure. Take positive parts of the comparison differences, since the formal differences can now be negative.

## Consequence and limit

[The joint price](price.md) includes all local maps even for arbitrary real weights. There are at most $`2(v-1)^3`$ attainable tuples per pair. Given positive rank cuts of total price $S$, $Q$ raw entries and $D$ raw occurrences, **assume** eventual ordinary circuit size $`s\le n^A`$ with one fixed $A$ for the same-length receiver. The total price is $`S+D+2Q+2(n+1)s+O(n^3+K)`$ binary gates and at most $`\lceil\log_2 K\rceil`$ NOTs, including tie computation and the shared selector. Positive constructions need a fixed polynomial price for all their actual cuts. Short certificates on the stated yes inputs do not construct those cuts.

If the odd transcript cuts of a circuit with $q$ NOTs admit the specified $b$-test certificates then $`2^q b^2=\Omega(n)`$ in the same range. **First missing implication.** There is no deduction of the short certificates from polynomial ordinary size or even polynomial positive cut size. The unrestricted [scalar equivalence](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#why-arbitrary-ranks-are-the-core-difficulty) and the conditional budgets for HC and K3 are unchanged.

[The opposite control](boundary.md) uses counts of neighbors passing additional degree tests. Two fixed population sizes on the examples allow a positive circuit of size $`O(n^2)`$ to identify the residual core. This yields a two-level rank on both **promises**. It fails on the full cube at an isolated half-clique. The result makes no claim about arbitrary labelled pair functions of both full rows.

**Next decision.** Test a smaller addition to (9) before allowing the full masks of (14). Give each pair a count of common neighbors whose degrees exceed a specified cutoff. This sees other rows and one deletion can change the qualification of a common neighbor at pairs away from both endpoints. At issue is whether outside matches can supply this statistic and all the resulting changes can be paid simultaneously.

## Evidence and literature

[Checks and replay](checks.md) give ten new Lean lemmas, an inherited rank induction and finite Python controls. The proof of the probability tails, the graph realization and their joint use remain by hand. Independent review should test the order of the two exposures, the effect of previously spent companions, and all incident pairs in the union repair.

* [Bardenet and Maillard, Lemma 1.1](https://arxiv.org/pdf/1309.4029#page=2) restate Hoeffding's sampling comparison. The exponential moment used for the matching is derived directly. [De la Peña and Montgomery-Smith, Theorem 1](https://arxiv.org/pdf/math/9309211#page=1) compare tails of multivariate statistics with independent copies. The argument here needs a fixed prefix independent of its hidden colors and a supply after adaptive removals. No general decoupling inequality is assumed.
* [Ascolese et al., Problem 1.1](https://arxiv.org/pdf/2609.08803#page=2) concerns realizing a sorted codegree sequence. Our comparisons can give different weights to all labelled pairs. [Krajíček and Oliveira, Theorem 2](https://arxiv.org/pdf/1704.06241#page=3) impose locality and overlap on oracle rectangles for a clique separation. Here each summand has a restricted observation, while the test can sum over every pair.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) supply the positive weighted threshold implementation in (16). [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives each fixed saving under the ordinary-size assumption. The new restriction concerns the search for a growing saving.

**Priority open.** Compared program and historical records and the academic index under codegree, common neighbors, pair comparisons, monotone threshold circuits, clique, sampling and decoupling. Checked primary statements and available citation and reference records under preprint and publication identifiers. Coverage includes S2AG CS v2 of 2026-11-10 with CS citations from 2020, Crossref links from July 2026 and arXiv metadata through December 25. The historical vectors were stale. Some corpus identifiers and many reference lists were missing. The recent reconstruction and negation results were consulted as preprints. No priority inference follows from a missing match.
