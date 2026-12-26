# Whole-neighborhood degree cutoffs still require linear directional rank

**RANK · reuse · candidate hand proof.** Yes. On native HALF-CLIQUE, adding a labelled degree cutoff on the **entire neighborhood of each endpoint** preserves the obstruction for bounded directional certificates. The cutoffs may differ from one another and from a simultaneous common-neighbor cutoff. The implementation below pays for every such comparison at a single fixed polynomial degree.

## Claim and scope

Let $`n=\binom v2`$ and $`h=\lceil v/2\rceil`$. Use one increasing rank with $K$ levels and a polynomial list of conjunction guards bearing weight names. At the actual rank some enabled name on a yes must be at most its weight, and every enabled name on a no at least its weight. At each yes require at most $`b-1`$ true tests from a shared pool that together imply the lower rank cut everywhere. Count the chosen guard as one further test and include all entries in the pool size $N$.

Each test thresholds a sum of increasing real pair values. Allow both endpoint degrees, the edge bit, codegree and [all three labelled counts (5)](proof.md). Monotonicity of each pair value is required on the graph cube. Maps can vary across all pairs and tests. Even arbitrary increasing maps of the bit and the three **multisets of full degrees** of common, first exclusive and second exclusive neighbors obey the lower bound. This last extension is a representation statement even with free scores.

[Theorem (6)–(7)](proof.md) gives

```math
Kb^2=\Omega(n)\qquad
\text{when}\quad 2^{32}b^2\le\lfloor v/512\rfloor,\qquad b\ln(Nv)=o(v).
```

No ordinary circuit assumption enters this claim. In particular fixed $b$ and polynomial $N$ require $`K=\Omega_b(n)`$. For fixed $`b\ge2`$ this order is attained by weight as rank, one always-enabled name equal to the rank at each level, and the positive prefix count table at cost at most $`2n^2`$. All names tie, so the active layer still needs an answer.

## Replacing the old payment

At [the earlier construction's cutoff](https://github.com/amcnamara/research-complexity/blob/c96282fde0e31d3c2f4b89f2f1a1432595fe79da/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-neighbors/result.md#price-and-boundary) $`s+14d`$, the two kinds of fresh endpoints differ by $`2d+1+r`$ high neighbors in its notation. Matching just the common degrees therefore misses the whole-row requirement.

1. [Spend three slots per choice](graph.md#three-slots-per-choice). Prior matching partners have changing degrees. The three shifts make exactly one spent slot fall in each of the two relevant windows of every remaining candidate. On the core, two prefixes of opposite slopes make every other main row see precisely one of the two new boundaries. Adjustable support edges calibrate the degrees.
2. [Exchange equal-degree labels](profiles.md#a-switch-for-every-pair-except-the-deletion). For any pair incident with the deletion choose a boundary of the same degree as the opposite endpoint and with the same adjacency to the other observed vertex. A two-edge switch gives a supergraph of the original yes with the profile seen on the heavier no. A separate switch covers each disjoint pair. This eliminates all the earlier incident payments.
3. [Pay the single remaining loss](profiles.md#the-direct-profiles-before-the-step). The two reference profiles differ by the central bit and one extra ordinary degree in each exclusive class outside. Three new private neighbors cover the two departures and this extra entry. The same labelled orders work through all prior histories. One permutation supplies a matching payment for every selected test on one common no.
4. [Retain arbitrary whole pairs](proof.md#the-scheduled-statement). The weight cost is $`263b`$ per step and $`129d+20r`$ per completed block. The induction survives omissions, renumbering and fresh wiring at each schedule. It defeats one actual retained leaf of the moving-window receiver.

## A positive comparison price

[The degree-order lemma](degrees.md) characterizes increases by graph edge additions interleaved with changes of realization preserving each labelled degree. Compare each degree and also the number of edges avoiding that vertex. Degree increases alone would allow a matching on four labels to become a star.

[The positive table argument](tables.md) covers any fixed number of internal degree bins. Six suffice for the three unrelated cutoffs. Delete internal edges while preserving all bins until vertices above their own bin floors form an independent set. On the other side, balance the numbers of neighbors in that independent set among equal-degree vertices. Only constantly many distinct loads remain, so constantly many bipartite inequalities and count tables suffice. The circuit checks a proposed smaller degree pattern using positive comparisons on the actual graph. The order lemma makes this sound even if the pattern is realized on a different graph. [One shared cutoff](adjacent.md) also has a smaller direct construction.

[Price (17)](price.md) counts all the comparisons, including arbitrary real weights. [The receiver](price.md#the-remaining-cuts-and-selector) separately charges the actual positive rank cuts of joint size $S$, the $Q$ entries and $D$ raw bit occurrences. **Assume** ordinary size $`s_0\le n^A`$ eventually at fixed $A$ for this receiver. Including ties and selection costs $`S+D+2Q+2(n+1)s_0+O(n^3+K)`$ binary gates and at most $`\lceil\log_2 K\rceil`$ NOTs. A circuit with $q$ NOTs whose odd transcript cuts admit the specified $b$-test certificates must have $`2^q b^2=\Omega(n)`$ in the stated range.

[The opposite control](control.md) gives two levels and $`O(n^2)`$ positive gates on every relabelling of these examples using further population counts. On an isolated half-clique it gives rank zero and only name $n$, which is too large. **First missing implication.** No argument supplies the short certificates from general positive cut size or ordinary size. [Unrestricted common ranks](https://github.com/amcnamara/research-complexity/blob/83b013d98e1c1963e6bd3293fcd0208432484bdb/programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-rank-covers/diagonal.md#why-arbitrary-ranks-are-the-core-difficulty), arbitrary positive redesign and growing conditional savings on HC and K3 remain open. In particular the [projected level tests](https://github.com/amcnamara/research-complexity/blob/5209422955b2c07b2fd943ffcd7e1af8b507d87a/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-native-reuse/rank.md) may depend on the projection and need not provide directional guards.

**Next decision.** Test one additional count of edges induced by the common neighbors. With $`c=h+2d+4r`$, the old main pair sees at least $`\binom{s}{2}+s(c-s)+\binom{H-2}{2}`$ such edges. The new matching pair sees exactly $`\binom{s}{2}+s(c+4-s)`$ since the residual bank is independent. The former exceeds the latter for large $d$. A positive threshold between them conjoined with the central bit exposes the direct payment. It costs $`O(v^4)`$ binary gates per pair by counting the conjunctions for all candidate induced edges. This is a specific gap in the present proof.

## Evidence and attribution

[Checks and replay](checks.md) record eleven new Lean declarations, inherited lemmas, full profile fixtures and small exhaustive tests of the pricing argument. Independent review should target the switch when the observed vertex is a new helper, the order of fixing the payment arrays and the graphicality check for the unrelated cutoffs.

* [Blitzstein and Diaconis, Proposition 6.2](https://www.internetmathematicsjournal.com/article/1494.pdf#page=14) gives the forced-edge criterion for a single increment. The degree-order argument also selects an increment preserving the budget for all remaining labels. [Czabarka et al., Lemma 4 and Corollary 5](https://arxiv.org/pdf/1302.3548#page=5) balance a joint degree matrix by switches. Here one balances just the loads into the independent set while preserving full internal degrees.
* [Barrus and Donovan, Theorems 2.1 and 2.4](https://arxiv.org/pdf/1507.08212#page=3) treat neighborhood degree lists and state the bipartite criterion. Their [Theorem 3.3](https://arxiv.org/pdf/1507.08212#page=7) preserves whole lists by switches. Our switch preserves one pair observation, including the exclusive classes. [Bardenet and Maillard, Lemma 1.1](https://arxiv.org/pdf/1309.4029#page=2) states the sampling comparison used in the matching estimate.
* [Beimel and Weinreb, Theorem 3.1](https://www.cs.bgu.ac.il/~beimel/Papers/monoIPL.pdf#page=7) supplies the weighted positive threshold. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives each fixed saving under the ordinary-size assumption. The obstruction limits this certificate route to an unbounded saving.

**Priority open.** Compared the program and historical indices, primary sources and academic records on neighborhood degrees, common and exclusive neighbors, graphic sequences, forced edges, joint degree matrices and monotone thresholds. Checked available references and citations under preprint and publication identifiers. Coverage includes S2AG CS v2 of 2026-11-10 with CS citations from 2020, Crossref links from July 2026 and arXiv metadata through December 25. Historical vectors were stale. Missing identifiers, sparse reference lists and reliance on some preprint versions limit the comparison.
