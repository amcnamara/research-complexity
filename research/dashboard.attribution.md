# Attribution review for the December 26 preprints

This review compares the central claims with the closest statements located in the project records and targeted searches of primary papers, preprints and public proof sources. It records what a reader should credit before using each result. The mathematical reviews are internal. A reviewed draft can still have unresolved priority.

## Ordering principle

[Potechin and Zhang, ICALP 2024, Question 2](https://drops.dagstuhl.de/storage/00lipics/lipics-vol297-icalp2024/LIPIcs.ICALP.2024.117/LIPIcs.ICALP.2024.117.pdf#page=13) ask both for a superpolynomial lower bound and for an improvement to the exponential upper bound. Their Definitions 5–9 and 30 determine the charge. Both literal polarities are allowed and the side equations have exempt multipliers. Their [long version](https://arxiv.org/abs/2205.03577v1) and [Zhang’s thesis](https://doi.org/10.6082/uchicago.3908) include the winnerless restriction and small instances. These precedents matter for the choice of domain and for the dual method.

The [comparison of conventions](../programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-ordering/decision.md) gives both directions between multipliers and refined tournament indicators. It is an equality of minima. A particular expanded list may overpay. The two checks concern the [signed integer recursion](../programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-two/review.md) and the [unrestricted real bound](../programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-thirteen/review.md). Their sandwich gives the leading coefficient 1/2 for the logarithm of the minimum mass. It does not give exact finite minima or the same asymptotic for support.

## Approximate certificates

The triangle and star columns and the restriction to winnerless tournaments come from the same ordering literature. [Göös et al., Section 4](https://arxiv.org/abs/2205.02168v3) already study approximate Nullstellensatz with uniform error. [Bardenet and Maillard](https://arxiv.org/abs/1309.4029) supply background on sampling without replacement. The approximation model and concentration arguments have prior sources.

The [statement reviewed here](../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-approx/review.md) uses a single signed measure of total weight one, norm arbitrarily close to one and exact zeros on local tests. It gives separate superpolynomial lower bounds for support and absolute mass, even with unbounded real coefficients, for each fixed uniform tolerance below one. The exact ordering mass lower bound alone gives neither approximation conclusion. The construction takes the local order fixed before the tournament grows. The graph-orientation extension and access to auxiliary outputs lie outside this review.

## Observation channels and Born machines

Credit the support predicate to the zero-undetected-error literature. [Bunte and Lapidoth](https://www.isiweb.ee.ethz.ch/papers/docu/buch-alap-2012-1.pdf#page=1) describe Forney’s observation. [Bunte, Lapidoth and Samorodnitsky](https://arxiv.org/abs/1309.4930) discuss the Sperner criterion. [Carbone and Jenčová](https://arxiv.org/abs/1905.00857) cover quantum channel periodicity. The upper proof uses standard finite-dimensional phase reduction and [tensor train factorization](https://doi.org/10.1137/090752286).

[Glasser et al., end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) motivate the approximation comparison. [Adhikary et al.](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) treat homogeneous processes. [Li et al.](https://arxiv.org/abs/2605.11471) study matrix product operators. For the different error and consistency conditions in [Zhang’s working paper](https://doi.org/10.5281/zenodo.25520229), see the [previous attribution review](../metrics/2026-12-24-preprint-attribution.md). These distinctions determine which lower bounds carry over.

The [fixed-channel comparison](../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-observations/review.md) concerns an independently applied readout on the original leaves, scalar amplitudes and one total variation tolerance on the whole word. Its converse uses the [earlier rotation test](../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-segments/rotation.md) and [tree amplification](../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md). These dependencies are part of the proof. The reviewed exponent is eight. The proof supplies no uniform bound for channels changing with length.

## Algebraic proof mass

[Braulov, Filmus and Smal, Theorems 3.4 and 4.1](https://arxiv.org/pdf/2612.37676v1#page=12) connect Signed and Weighted Hitting to unary and binary integer Nullstellensatz. Their [December 22 announcement](https://arxiv.org/pdf/2612.37676v1#page=14) credits the separation to Cavalar, Göös, Riazanov, Sofronova and Sokolov by personal communication. The conclusion was known to us before this construction.

The [preprint](../preprints/AlgebraicProofMass.pdf) makes a qualified claim about the first publicly available complete proof. The [source comparison](../programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-synth-attribution/sources.md) and the literature check through December 26, 2026 found no earlier public proof. Discovery credit remains with the five researchers. The [independent internal review](../programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-check-seventeen/review.md) verifies the bounds for this construction, including unrestricted real coefficient mass and all routing variables. The earlier argument was unavailable, so no quantitative improvement over it is claimed.

## Draft awaiting further comparison

- **Negation hierarchy.** The [circuit comparison](../metrics/2026-12-25-circuits/README.md) identifies Kardeş’s interval construction, Cruz’s disjoint-copy extraction, Fathi’s transcript and grouping arguments, and Artsemyeu’s HALF-CLIQUE transfer. The presented uniform family needs the explicit finite graph description as well as the separation. The [review](../programs/nonmonotone-computation/sprints/negation-budgets/runs/neg-dec25/tickets/neg-check-uniform/review.md) checks the implication under these premises. Reconcile the manuscript with the ongoing lower-bound and simulation investigations before finalizing it.

## Limits of the search

Searches included ordering and total coefficient size, winnerless tournaments, approximate Nullstellensatz, signed and weighted hitting, scalar Born approximation, stationary instruments, noisy tensor networks, disjoint copies and negation hierarchies. The search used the project’s comparisons and targeted public sources. Coverage of recent deposits, unpublished communications and differently named formulations is incomplete. In particular the ECCC and Zenodo records were intermittently inaccessible. Where direct access failed the comparisons above rely on the linked project records and their versioned source lists. No first-discovery claim follows.
