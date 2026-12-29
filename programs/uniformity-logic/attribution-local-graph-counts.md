# Small components preserve every two-step neighbourhood

Comparison for the [working draft](../../preprints/LocalGraphCounts.pdf), 29 December 2026.

## Two statements with separate predecessors

A rooted induced ball remembers collisions, short cycles, edges among boundary vertices, colours and degrees. Replacement preserves the record at each original vertex. It can change connectedness. In the second result the coefficients count the original labelled graphs by joint vote totals. Counting only the reconstructed graphs would give wrong multiplicities.

## Structural comparisons

- [Esselstein and Winkler, Theorems 3.6–3.8](https://doi.org/10.37236/433) use balance equations for neighbourhood sets. Doubling or passage to a cover can alter the required histogram.
- [Bordenave and Caputo, Lemma 4.9](https://arxiv.org/pdf/1308.5725v2#page=27) and [Bordenave and Coste, Theorem 3](https://arxiv.org/pdf/1712.03520v1#page=4) treat trees and universal covering data. A pair of distinct walks can agree at its endpoint in the actual graph. That is why the length-five closed-walk test enters.
- [Fichtenberger, Peng and Sohler, Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol040-approx-random2015/LIPIcs.APPROX-RANDOM.2015.786/LIPIcs.APPROX-RANDOM.2015.786.pdf#page=6) handle rewiring at high girth. [Adler and Harwath, Lemma 13](https://eprints.whiterose.ac.uk/126769/8/LIPIcs-STACS-2018-6.pdf#page=9) start with a treewidth bound. The original subcubic input here may contain short cycles and have arbitrarily high treewidth.

## Counting comparisons

- [Kůla et al., Theorem 3.2](https://arxiv.org/abs/2511.09174) use bounded-treewidth binary evidence. [Sun et al., Theorem 2](https://arxiv.org/abs/2605.03391) allow counting and modulo quantifiers. [Kuang et al., CSL 2026](https://doi.org/10.4230/LIPIcs.CSL.2026.7) handle component and cardinality constraints. The comparison still needed is a translation that retains all singleton choices on one graph and permits both variables to be reused. Marginals do not by themselves give the middle coefficient.
- The [enumeration argument](sprints/exact-balance/runs/logic2-dec27/tickets/l2-count-contacts/count.md) uses ordinary inclusion-exclusion and labelled generating series. The proposed distinction is normalization of the multiple choices of folds on a singly anchored component.

## Search limits

Compared graph realization, radius-two local profiles, disc preservation, bounded-treewidth spectra, domain liftability and weighted first-order model counting. The manuscript invokes separately reviewed short-walk counting and logical criteria. It makes no unrestricted logic or counting-quantifier claim.

## Scope of internal review

- [Replacement review](../../programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-balls/review.md)
- [Logical criterion](../../programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-split/review.md)
- [Short-walk count](../../programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-peel/review.md)
- [Joint count](../../programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-contacts/review.md)

The linked verdicts apply to the versions they identify. Editorial assembly of the draft followed those checks. These comparisons are selective and do not certify priority or constitute external peer review.
