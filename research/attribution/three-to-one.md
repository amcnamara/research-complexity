# Why three agreeing endpoints cannot cheaply become one

Comparison for the [working draft](../../preprints/UniqueEndpoints.pdf), 29 December 2026.

## Claim to compare

The quantitative claim is the inequality 4(p + 4q + e) ≥ 2^(k−2) + 1 on the exact-three agreeing promise, with no duties off that promise. The parameters charge setup, one whole target proposal and the decoder. The oracle assertion uses a common Boolean oracle, explicit gates and uniform machines.

## Closest sources

- [Ghosh, Goldberg and Hollender, v1, Open Problem 1](https://arxiv.org/pdf/2612.13114v1#page=3) ask about a black-box separation. Definitions 2.5–2.8 specify a promise-preserving reduction and a decoder usable on any target answer. The draft checks the disjunction of broken compositions as well as the mutual-edge convention. The result answers two precise deterministic formulations.
- [Goldberg and Hollender, Theorem 14](https://arxiv.org/pdf/1902.07657v3#page=29) reduce multiple-source End-of-Line given the list of sources. In the hard family only the initial source is named. Giving the additional source would already reveal the answer. Compare the [input-by-input analysis](../../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution/attribution.md).
- [Göös et al., Definition 4](https://arxiv.org/pdf/2205.02168v3) supply the decision-tree cost comparison. Concatenating the trees for one entire pointer explains why the width multiplies bit depth. A table probe here gives both proposals.
- [Drucker, Theorem 4](https://arxiv.org/pdf/0808.2662v3#page=9) uses globally incompatible certificates. The [earlier adaptation](../../branches/first-read-colors-for-adaptive-verifier-witnesses.md) with a path adversary already excludes a cheap full-domain deterministic reduction. The extra source on exact triples has a cheap unique certificate that can fail to exist on the controls. The exchange proof uses totality of the target there via local completions.
- The [two-party communication result](../../programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-eleven/review.md) uses another access model. It is background only. No transfer of its communication lower bound is used.

## Search limits

Compared the named definitions and theorem statements, the local full-domain deduction and search results for Unique-End-of-Line, UPPAD oracle separations and unambiguous table reductions. The most important outstanding comparison concerns other conventions for malformed targets and oracle access. Do not extend the conclusion to randomized reductions, ordinary classes or unrestricted printed input.

## Scope of internal review

- [Independent review](../../programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-three/review.md)

The linked verdicts apply to the versions they identify. Editorial assembly of the draft followed those checks. These comparisons are selective and do not certify priority or constitute external peer review.
