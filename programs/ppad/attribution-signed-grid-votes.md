# What cancellation costs on a succinct grid

Comparison for the [working draft](../../preprints/SignedGrids.pdf), 29 December 2026.

## Distinguish the models

The signed sum uses all oriented triangles and the exterior has charge one. The square-box problem adds agreement and coverage. The rectangular relative-margin problem counts the actual full faces, including neutral pairs. A concentration of signed charge does not give a uniform sampler.

## Primary sources

- [Friedl, Ivanyos, Santha and Verhoeven, Definition 8 and Theorems 1–2](https://arxiv.org/pdf/quant-ph/0505185v1) give the signed boundary-flow framework. [Kontogiannis, Panageas, Pollatos and Yan, Section 4, Lemmas 4.3–4.5](https://arxiv.org/pdf/2609.23879v3#page=23) give individual signed endpoint correspondences. The underlying conservation law and sign-preserving embedding are prior work. The comparison here asks for a global decision with the exterior, side and encoded scale fixed.
- [Fenner, Fortnow and Kurtz, Gap-definable counting classes](https://cse.sc.edu/~fenner/papers/gaps.pdf) supply the GapP and SPP framework. The use of Definition 5.1 and Theorem 5.9 follows the [checked count proof](sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/maps.md). The source PDF did not give a searchable theorem match in this pass. A signed sum bounded on the image of every reducing input suffices for a total source language.
- [Hayakawa, Section 2.2 and Lemma 2](https://arxiv.org/abs/2612.31234) give a postselection presentation and amplification. The placement contributes zero variable triangles on discarded words. This is essential to the denominator of the vote.
- The [supplied-address comparison](sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-small-questions/comparison.md) and [unsupplied comparison](sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unsupplied-vote/comparison.md) credit bounded truth-table reductions, parallel NP-query levels and earlier selection work. The short branch charges physical gates and the choice precedes querying. An endpoint response in the unsupplied model can be arbitrary.

## Search limits

Checked signed Sperner flow, PPAD and index preservation, gap counting, bounded queries and postselection. The withdrawn analytic degree hardness claim is excluded. The draft gives the main constructions directly and cites the full separate reductions for the near-unanimity refinement. There is no ordinary query-class separation claim.

## Scope of internal review

- [Count review](../../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-seam/review.md)
- [Postselection review](../../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-margin/review.md)
- [Supplied budget](../../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-grid-budgets/review.md)
- [Unsupplied budget](../../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-unnamed-grid/review.md)

The linked verdicts apply to the versions they identify. Editorial assembly of the draft followed those checks. These comparisons are selective and do not certify priority or constitute external peer review.
