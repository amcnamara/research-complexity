# Opening state · 29 December 2026

[Overview](README.md) · [Control](CONTROL.md) · [Questions](FRONTIER.md) · [Prior art](LITERATURE.md)

The geometry program is prepared. No run has been opened. The two geometric controls have author-level arguments and finite examples. They have no independent verdict or priority finding.

**Additional preflight.** The [marked-cover control](PROBES.md) and [shared affine rule bound](SECOND-LOOK.md) are proposed deductions with no independent verdict. The translate bound depends on S1. The small [marked-covers sprint](sprints/marked-covers/SPRINT.md) and the larger [cost-of-cancellation sprint](sprints/cost-of-cancellation/SPRINT.md) have separate clocks when authorized. Neither has started.

## What the PPAD run established

The [closeout at 13:17:48 UTC](../ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-131748-closeout.md) reviewed main at `7049e88b51962fe5b9aa141f5313eda84ad306c5`. Recounting the [published records](../ppad/sprints/forced-endpoint/runs/ppad-dec28/results) gives 252 returns, including 230 candidates, 19 scoped confirmations, two conditional and one inconclusive. The alternative route accounted for 54 returns and five confirmations. These are workflow labels. They cannot estimate a novelty rate. The remaining conditional work concerned approximate labels and linear witnesses. The inconclusive result concerned a final seam vertex.

| Evidence | What survives | Decision here |
|---|---|---|
| [Model](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-model/review.md) and [binary gates](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-three-gates/review.md) | The promised decision has NP witnesses on each side. The prescribed one-based locality-two encoding needs at least $(3-o(1))N$ physical binary gates, even with sharing. | Linear size still permits polynomial time. Further constant improvements need a new transfer to justify this program spending time on them. |
| [Three endpoints](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-three/review.md) and [attribution](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-unique-attribution/attribution.md) | A deterministic black-box route to uniqueness fails in the reviewed models. The full-table and oracle consequences have different quantifiers. | Retain the warning about algorithms that can inspect the complete description. Drop black-box isolation as a main objective. |
| [Seam](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-seam/review.md), [box side](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-box-side/review.md), [margin](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-margin/review.md) | Global signed charge one, right charge $d$ and left charge $1-d$ give excess $2d-1$. Raw count $T$ is measured before cancellation. Succinct unrestricted charge admits a PP extension and PP hardness. Polynomially bounded charge gives SPP total preimages. Relative margin on a distinct rectangular model gives Promise-PostBPP completeness. | Keep extension, preimage and promise claims separate. A total SPP extension remains open. These classifications alone yield no unconditional separation. |
| [Supplied](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-grid-budgets/review.md) and [unsupplied](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-check-unnamed-grid/review.md) | Under the specific vanishing-minority promise and exact addressing costs, the regimes have different parallel question budgets. Equality is characterized by a collapse of adjacent levels. | Preserve the cost of naming a witness and the order of quantifiers. The six-gate counterexample to compression stays in the control set. |

## Where the connection to P versus NP actually lies

On the polynomial-box, half-margin model, a named face at radius zero lets its charged box be tested by its perimeter. Removing the face at radius zero or full radius, or allowing full radius with a face, recovers the common-colour question at locality twelve. This equivalence only transfers the existing question.

A different unsupplied variant in the [closeout](../ppad/sprints/forced-endpoint/runs/ppad-dec28/reports/2026-12-29-131748-closeout.md#how-much-does-supplying-one-triangle-change) fixes $j$ and the short-question allowance. Its lower construction includes an ordinary NP question by ignoring a trivial endpoint answer. For the upper direction under P = NP, find an endpoint by existential prefix queries and answer the remaining batch in polynomial time. Cap the procedure and handle malformed inputs arbitrarily. The review establishes the budgets. The polynomial separator equivalence is a consequence of those budgets. A reduction into a promise with opposite NP witnesses would carry the separate NP = coNP burden. This is why the geometry sprint starts with a total NP decision.

## What we should have looked up earlier

The [signed comparison](../ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-signed-attribution/attribution.md) credits signed incidence, gap counting and the broad endpoint correspondence to prior work. [P1–P3](LITERATURE.md#signed-geometry-inherited-from-ppad) show why searching only for the local problem name misses a construction inside an equilibrium paper. The placement, box and address restrictions still matter. Precision about those distinctions has mathematical value even when priority is unknown.

The [charged-cut record](../../branches/charged-cut-proofs.md) independently supplies an especially useful warning. A visible family has exponential ordinary extension complexity and polynomial virtual complexity. The new program starts by giving the opponent that stronger representation. Its proposed controls concern explicit paid descriptions. No PPAD theorem implies that grid charge and a difference of two LP values have identical computational cost.
