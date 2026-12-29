# Deleting one NOT and transferring a growing saving

Revision of the [working manuscript](../../preprints/NegationHierarchy.pdf), 29 December 2026.

The revision retains the finite description in Hypothesis H. The matching claim used for the auxiliary HALF-CLIQUE calculation has different quantifiers. It cannot replace the prescribed generator of the every-length example. The unrestricted one-deletion comparison uses neither premise.

## Earlier arguments and what is credited

- [Kardeş, v1, Theorem 3.2 and equations (1) and (6)](https://arxiv.org/pdf/2612.00464v1#page=6) supplies the recursive family. [Lemma 5.1 and Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) supply the interval method and an arbitrary fixed saving given ordinary polynomial size. The exponent can depend on the saving. Combining a diverging number of such savings would need a new size argument.
- [Fathi, v1](https://zenodo.org/records/25582128), Lemma 7 and Proposition 11 give the transcript comparison and use a common rank. Proposition 31 treats bands on a different set of blocks. The auxiliary function for one deletion must be increasing jointly in the raw inputs and every proposed prefix, even an inconsistent one. It can keep a suffix with a negation. Count the backward comparison once across the overlapping internal derivations.
- [Cruz, Theorem 2, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) supplies the deterministic OR extraction. [Andrades](https://arxiv.org/abs/2611.41792) and [Thompson, Lemmas 5 and 8](https://zenodo.org/records/25165298) address vertex costs and edge packing. The revision includes a direct elimination argument and the selector version of the integer accounting. The copies share vertices and require distinct variable edges. The repair OR reuses the positive signal feeding the eliminated NOT.
- [Artsemyeu, Theorem 1.5](https://hexagonmath.org/pdf/2612.06086v1) and the [HalfCliqueMatching declaration](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/HalfCliqueMatching.lean#L201-L221) are prior comparisons for the asymptotic native lower bound. The integer loss uses a three-slot matching premise. The separate matching analysis uses [Cslib Frontier’s graph ingredients](https://github.com/cslib-community/cslib-frontier/tree/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Monotone/MatchingExponential/Graph). For odd factors on a complete board see [Cavalar et al., v2](https://arxiv.org/abs/2507.16105v2).
- The [earlier comparison and source digests](../../metrics/2026-12-25-circuits/README.md) identify which results were checked in primary copies. The current live lookup did not supply usable full text for every ECCC, Zenodo and Hexagon document. For those comparisons the revision relies on the recorded versions and scoped reviews. The [Cslib transfer documentation](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.html) and the internal full-cube comparison have different hypotheses. Citation coverage is incomplete.

## Boundary between the manuscripts

The upper transfer uses one ordinary size bound eventually for the recursive family. It restricts to the native clique problem at every large vertex count, including the smaller orders needed for the seed verifier. In the opposite direction the transcript slots of both branches and the graph fit a common counter. Neither direction supplies an ordinary size premise. The [separate span draft](../../preprints/NegationsAndSpan.pdf) gives a growing saving for one decision with two graph promises. Its correctness in the gap is unrestricted, so that result does not answer the native clique question.

## Proof records used for this revision

- [Every-length generator and its premise](../../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md)
- [One deletion at arbitrary budgets](../../programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-check-adjacent/review.md)
- [K3 and HALF-CLIQUE upper transfer](../../programs/monotone-simulation/sprints/conditional-simulation/runs/sim-dec26/tickets/sim-check-transfer/review.md)
- [Native integer loss](../../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-native/review.md)
- [Separate matching input](../../programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-check-matching/review.md)

These are internal reviews of the recorded claims. The revised exposition has no separate external review. The literature comparisons are selective and leave priority open.
