# Scope, sources and replay

[Main result](result.md) · [Two optimizations](dual.md) · [Retained summand](survival.md) · Author work on the slack obligation, 31 December 2026 UTC. Priority and independent review remain open.

## Decision

The supplied positive lift is essential. At fixed coordinates, a new dual can be strictly better than an old optimal dual with the coordinate minima subtracted. Even the best new dual cannot eliminate the segment through each common winner in the coupled presentation. This gives no evidence against the equal-cost product replacement. The first missing implication for the unrestricted goal is a common witness after allowing **both** other embeddings and replacement of the supplied lift, or a direct price for lacking any such witness. A repeated-bit face explicitly discards the added motion.

## Comparison

Repository sources in this paragraph are pinned to `a67ea3e85d1a3e60fcef65454731b4c9cf0ede79`.

* [Common remainder, (3)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/cone.md) optimizes replacement column factors with fixed rows. [The equal-count comparison, (19)–(20)](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-remainder/lifts.md) couples split masses to force particular payments under every old optimal multiplier. The new calculation takes actual feasible preimages of the sum and reoptimizes on a different right side. It tests all rows of a coordinate copy through common winners. It does not claim the earlier model's entropy guarantee for arbitrary class labels.
* [Triangular review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-triangular/review.md) gives interval elimination and reverse padding. [Comparison refinement](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/common-box-rank/refinement.md) already uses cheap sorting and a positive support to preserve many comparisons. Here the reserve must survive shifts of **both** interval bounds induced by arbitrary columns. The capacity estimate in [Section 2](survival.md#2-padding-for-simultaneous-tightening) retains a specified summand in one copy through each column. It works even when the newly optimal multipliers were suboptimal on the old lift.
* [Repair review](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-repair/review.md) concerns movement between several endpoint columns and a variable-gap estimate. In the present test the new support changes by a row constant. The comparison uses no assertion about admissible cellwise errors.

The only specialized external result used for the asymptotic overhead is the established sorting network size theorem of Ajtai, Komlós and Szemerédi, [Combinatorica 3, March 1983, pp. 1–19, abstract](https://link.springer.com/article/10.1007/BF02579338). For $m$ inputs there is a fixed sorting network of $`O(m\log m)`$ comparators. Sorting with ties follows by continuity. The count is for physical maxima, with linear operations and sharing free. The [STOC record](https://doi.org/10.1145/800061.808726) was checked separately. No constants are inferred by equating editions.

* Goemans, [author copy, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [journal record](https://doi.org/10.1007/s10107-014-0757-1), turns a sorting network with $G$ comparators into a permutahedron lift with $2G$ inequalities. I used the author copy for the locator. The sorting readout here defines a required summand. The actual added polytope comes from the padded triangular representation.
* Hertrich and Loho, [v4, 28 May 2026, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) and [Theorem 4.7](https://arxiv.org/pdf/2411.03006v4#page=15), compare virtual size with network size and exhibit a cheap permutahedron with a costly summand. Those results do not specify what remains after one prescribed lift is tightened. [Journal identifier](https://doi.org/10.1137/25M180130X).
* Braun, Fiorini, Pokutta and Steurer, [v3, 16 May 2014, Theorem 1](https://arxiv.org/pdf/1204.0957v3#page=7) and [journal identifier](https://doi.org/10.1287/moor.2014.0694), compare nonnegative rank and nested-polyhedron extension complexity up to one. The comparison of feasible dual multipliers in this ticket uses finite LP strong duality directly. There is no appeal to the rank of the desired table to force the residual.

## Search limits

The programs, historical and public searches covered coupled lifts, slack tightening, common columns, triangular lifts, sorted comparisons, Minkowski summands, virtual extension complexity and nonnegative rank, including semantic searches. I checked the named primary statements online and used the [offline academic graph](../../../../../../../../graph/knowledge/README.md#academic-graph). Its sources reported S2AG CS v2 of 10 November 2026, citing years from 2020 and abstracts from 2018, arXiv release 316 with changes through 29 December 2026, July 2026 Crossref-to-arXiv links and selected later updates.

Both citation directions were queried with `scholar cite --all`. The S2AG slice had five incoming and zero outgoing matches for the AKS journal DOI, 89 and zero for the conference DOI, and 35 and zero for Goemans. The two Braun et al. identifiers resolved to 17 incoming and zero outgoing S2AG matches. Hertrich–Loho had 12 incoming and 45 outgoing there under the preprint, with the journal DOI missing from that slice. The supplementary OpenAlex records had 66 and 23 incoming matches for the respective journal identifiers. Counts can overlap. Missing references, partial mathematics coverage and unreconciled journal versions preclude a priority conclusion.

## Evidence boundary

| Revision | Evidence | Verification |
|---|---|---|
| `c3f7926a3a206a25ec45e7b6e0f550aa76aaacb8` | [Exact minima and controls](dual.md) | Hand proof and [finite interval tests](intervals.py) |
| `94442dfd92f38804d95d94796942c60d21b566e7` | [Triangular lemma](survival.md) | [Lean](Reserve.lean) checks the reserve, supports given balance, and scalar bounds. The geometric interpretation is by hand. |
| `c3dfcd59650631db6302cc35f2b9999437589010` | [Coordinate application and its escape](result.md) | Hand proof and [exact network and sign checks](comparisons.py) |

The two scripts use integer and rational arithmetic. Replay commands and counts appear in [the application](result.md#5-checks) and [the formal boundary](survival.md#4-formal-boundary). The checks are small constructive controls, with no scalability inference from their counts. The repository Markdown suite passed all ten tests after the application publication.
