# Visible pairwise mixtures and three parity blocks

Revision of the [working manuscript](../../preprints/GibbsMixtures.pdf), 29 December 2026.

## Closest comparisons

[Chayes, Machta and Redner, equation (13)](https://arxiv.org/pdf/cond-mat/9806312#page=7) give a doubled-energy representation. [Houdayer](https://arxiv.org/abs/cond-mat/0101116) uses cluster changes in spin glasses. Splitting two spin configurations by agreement is an antecedent. The added proof also needs bounds on word probabilities clipped to the target envelope in each cell. The reverse inequality includes the full cost of overshooting inside the selected cells. Dropping that cost invalidates the argument.

[Montúfar, Lemma 4](https://arxiv.org/pdf/1008.0204v4#page=6) and the [journal article](https://www.kybernetika.cz/content/2013/1/23/paper.pdf#page=6) treat exact family inclusion by sample-space coverings. Here the required total variation error is positive and fixed on the entire word. [Montúfar and Morton, Theorem 3.7](https://arxiv.org/pdf/1206.0387v5#page=12) use strong modes for product components. A visible quadratic component can enforce an overlapping count constraint. Applying a product-mixture lower bound directly would miss that possibility.

## Limits and evidence

The added comparison fixes a common list and allows the interactions of its components to be chosen freely. Each block contains n visible signs. Within each parity cell the target is exactly uniform. The exponent is determined by distance to convex hulls of uniform affine laws on the eight parity vectors. The proof uses the same clipped word overlap for every plane inequality. At the distance boundary the finite-coefficient upper bound allows an additional logarithmic factor. The claims do not cover models with free hidden signs.

The [original comparison](../../metrics/2026-12-24-preprint-attribution.md) covers the odd-order argument, the energy condition and the learning examples. The new three-block section uses different hypotheses. The four-block weighted construction remains a candidate and has been left out of the theorem. Citation coverage for the journal versions and later developments is incomplete.

## Proof records used for this revision

- [Reviewed three-block criterion](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-profile-review/review.md)
- [Distance and construction](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/distance.md)
- [Reverse inequality](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-plane-gap/reverse.md)
- [Equal cell masses at the same tolerance](../../programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-four-cells/review.md)

These are internal reviews of the recorded claims. The revised exposition has no separate external review. The literature comparisons are selective and leave priority open.
