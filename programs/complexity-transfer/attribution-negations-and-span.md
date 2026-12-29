# A logarithmic interval saves a growing number of negations

Comparison for the [working draft](../../preprints/NegationsAndSpan.pdf), 29 December 2026.

## What the literature supplies

[Kardeş, v1, Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) is the closest comparison for saving negations by grouping consecutive weights. The general simulation permits any fixed additive saving. Applying its width-dependent polynomial degree directly would change the size budget as the desired saving grows. The fixed-degree estimate in this draft relies on the algebra of binary span with a fixed mark and the use of zero columns. It gives no similar simulation of arbitrary monotone predicates.

[Kashyap, On Minimal Tree Realizations of Linear Codes, equations (4) and (5)](https://arxiv.org/abs/0711.1383) supplies the classical split-state comparison. [Elias, Error-free coding](https://doi.org/10.1109/TIT.1954.1057464) and [Gopalan, Guruswami and Raghavendra, §1.1.1](https://arxiv.org/abs/0811.4395) provide product-code context. Changing one digit at a time is standard butterfly routing, as in [Pătraşcu, p. 5](https://arxiv.org/abs/1010.3783). The circuit needs enough common addresses to retain information across multiple changes of projection. It must work with positive flags when one site is silent and another can claim two different values. [Sipser and Spielman, Expander Codes, §V, Theorem 11 and Proposition 12](https://cs-www.cs.yale.edu/homes/spielman/PAPERS/expandersIT.pdf) treats parallel correction on a received word. The missing and conflicting flag cases need separate arguments here.

## What depends on the graph

The matching lower bound uses the earlier induced-expander packing and two inputs at a [specific revision of McGuire's lifting library](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG/PCProof). The Index alphabet has size $2^{32784}$. The rational connected Tseitin degree estimate controls the balanced boundary. The construction fixes the graph and charge before choosing the budget. The interval upper bound does not use these lower premises.

The [method comparison](sprints/shared-negation/runs/lift3-dec28/tickets/l3-joint-operands/sources.md) identifies overlapping work on scalar replies and grouped changes. The draft counts that contribution once. It uses the all-width hand argument reviewed at 51fcfb0739. The later recursive proposals and a literal degree of 7/2 have no verdict in that review. Some reviewers had prior exposure to earlier constructions. The reviews and library have different scopes.

## Scope of internal review

- [Arbitrary widths](../../programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-uniform/review.md)
- [Shared construction](../../programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-review-blocks/review.md)
- [Conditional lower bound](../../programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-uniform/review.md)

The linked verdicts apply to the versions they identify. Editorial assembly of the draft followed those checks. These comparisons are selective and do not certify priority or constitute external peer review.
