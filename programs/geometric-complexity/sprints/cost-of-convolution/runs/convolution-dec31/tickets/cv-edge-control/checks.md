# Verification of the edge controls

**Disposition.** The proposed numerical implication under [faces](../../../../../../OBLIGATIONS.md) is refuted. With a single fixed pair at all prices, the [prism and pyramid](prism.md) meet both scales even on the open edge walls. The [three-block join](joins.md) meets the stronger demand for distinct target ties near a genuine join at every edge. Its contact-restricted and unrestricted minimum costs both have order $`D\log D`$. In each control the negative motion can be removed at low cost. Neither counterexample addresses a requirement that the negative motion be compulsory under **all** inexpensive changes of bodies. No improvement of the unrestricted [reviewed lower bound](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/check-four/review.md) or new quantitative transfer for the original family follows.

## Scope and prior exposure

The opening checkpoint at `9af5988a529233edf6999dc38d3ddf97b788b813` recorded prior work as author of [the earlier incidence tests](../cv-escape/checks.md), exposure to the sprint and the title of the contact result, and the assignment's suggestion to test polygon factors. This is an author test of sufficiency. The [contact conclusion](../cv-micro/shallow.md#quantifiers) at `b0c82295ffc5abf63193191063cec464e0627f03` was taken as given. There is no independent review of that result here. The probe had a 04:34:31 UTC boundary on 1 January 2027, with earlier resolution permitted, and a 06:34:31 UTC cutoff.

The first failure test asked whether prices retaining a cube edge would impose signs on so many coordinates that a fixed product loses too many dimensions. A spare plane handles the signs and the cross-polytope retains all but two dimensions on the remaining axes. A simplex or pyramid alone has too few target faces for the factorial version. The next checkpoint proposed the disjoint cardinality blocks, followed by the adjacent exchange and third differences before checking the common price and cost. No observations require sampling, approximation, a new pair per edge or evaluation of an unknown optimum.

## Replay

From the repository root, use the pinned Lean 4.19.0 toolchain with the prebuilt sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
S=programs/geometric-complexity/sprints/cost-of-convolution
T=$S/runs/convolution-dec31/tickets/cv-edge-control
python3 -B "$S/controls.py"
python3 -B "$T/prism.py"
python3 -B "$T/layers.py"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$T/Layers.lean")
node graph/github_math.cjs "$T"/*.md
```

The [sprint controls](../../../../controls.py) passed 2,166 planar and 1,125 interval and hidden-cube comparisons, including the expected failure of the incorrect diamond pair. [The prism tests](prism.py) check the explicitly given prices and tight sets against all the displayed vertices. Counts and the finite ranges are in [the first note](prism.md#exactness-and-limits).

[The block script](layers.py) compares prefix scores and gaps, arbitrary vertex contacts, nested and exchange edges, the alternative midpoint decomposition for nonedges, the polar witnesses against every permutation, and losses on the segment factors. At $`m=4,5,6`$ respectively it checked 105, 323 and 969 exposed vertex or edge choices, with 12, 60 and 360 orders retained up to reversal. For each size it checked all six dimension paddings. A nonzero full minor modulo 101 proves independence over the reals for those integer matrices. The joined tests use $`m=4`$ and every listed order on every edge in both the varying and exact-edge versions. The perturbation is one twenty-ninth of the displayed secondary score.

| Extra vertices | Ambient dimension | Edges | Nearby prices |
|---:|---:|---:|---:|
| 0 | 23 | 1,035 | 24,840 |
| 2 | 25 | 1,132 | 27,168 |
| 5 | 28 | 1,285 | 30,840 |

[Layers.lean](Layers.lean) uses positions starting at zero. The corresponding weights are $`m-1-2i`$.

* `prefix_value`, `prefix_gap` and `only_prefix` prove the exact top sum, the two-unit loss per replacement and the equality case.
* `affected` bounds the number of nonzero third differences in a finite set of starts by four times the number of exceptional sizes for the stated height with a constant shift.
* `recoverOrder` proves the strict comparison implication on a subspace containing the first kernel and annihilated by the second price, given agreement on one positive comparison.

All five axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The join geometry, polar facet and adjacent-swap identifications, network and dual lift counts, Euler identity and asymptotic conclusions are outside Lean. The tests do not establish a minimum numerically. The all-size bounds are hand proofs using the stated inputs.

## Sources and attribution

Unless a different revision is stated, the repository comparisons below use the opening revision. The [sprint comparison](../../../../LITERATURE.md) and [search record](../../../../SEARCH.md) distinguish direction counts from cost. The [restriction closeout](../../../../../irreversible-restrictions/runs/restrictions-dec31/reports/2026-12-31-211230-closeout.md#what-would-reopen-the-questions) and [polygon restriction test](../../../../../irreversible-restrictions/runs/restrictions-dec31/tickets/ir-lift/polygon.md) distinguish fixed bodies from redesign. The [checked sign calculation](../cv-check/review.md#a-sign-and-cancellation) covers the equivalence used for these bounded pairs. It does not check the new constructions.

* The [prism precedent](../cv-cost/counts.md#one-bounded-lift-and-its-normal-fan) at `b92657a4b6147bbcee4cfbf11e228b07f680a345` prices a capped polygon via [Bogomolov et al. v2, Lemma 1](https://arxiv.org/pdf/1401.8138v2#page=3). Here two planes and four reflected summands on each plane accommodate prescribed signs simultaneously. No flag estimate is used.
* The [earlier exposed join](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/merged-fan/edge.md#an-exposed-join-at-any-two-words) motivates the edge as an actual factor. [The cardinality component](../../../../../cost-of-cancellation/runs/cancellation-dec30/tickets/row-cone/control.md#1-the-target-and-its-inexpensive-components) had already used a squared-size projection with cheap lifts. [Pashkovich v3, p. 3](https://arxiv.org/pdf/0912.3446v3#page=3) explicitly gives the order of the unrestricted cost and the factorial family for the unprojected binary block. The larger symmetric lower bound there is irrelevant to this unrestricted comparison. Compare also [Castillo and Ferroni v1, Theorem 3.1](https://arxiv.org/pdf/2608.27247v1#page=6) on encoding heights for a different facet count.
* The size input is [Ajtai, Komlós and Szemerédi, Combinatorica 1983, abstract](https://link.springer.com/article/10.1007/BF02579338). The linear inequality accounts follow [Goemans, Theorem 3](https://math.mit.edu/~goemans/PAPERS/permutahedron.pdf#page=4) and [Kaibel and Pashkovich v1, Proposition 5 and Theorem 4](https://arxiv.org/pdf/1011.3597v1#page=8). The extra size coordinates are carried through the comparisons unchanged. The [previous polar pyramid](../cv-micro/ranks.md#a-control-with-the-same-order-of-charge) at `8197af90b81df16a067eb2e93fff9263e02e1c46` already uses this polarity argument. The tests here combine those polar faces with third differences of the size prices and varying binary ties simultaneously at every edge. The open-wall projection check is by hand.

Program and semantic searches included joining price, common price, prism polarity, shallow contacts, polar permutahedron and cardinality indicator. The local history snapshot warned of staleness. Only published comparisons entered the argument. The scholar views covered arXiv 316 through 29 December 2026, S2AG CS of 10 November with citing years since 2020, Crossref to arXiv of July and selected OpenAlex updates. Web searches checked the primary statements above and alternate editions. The references and citing-paper checks with `python3 -B graph/ontology.py scholar cite` included the following identifiers.

| Work | Identifiers searched | S2AG citing hits |
|---|---|---:|
| Pashkovich | `0912.3446` and `10.1287/moor.2014.0659` | 1 |
| Kaibel and Pashkovich | `1011.3597` and `10.1007/978-3-642-20807-2_23` | 8 |
| Bogomolov et al. | `1401.8138` and `10.1007/s00454-015-9682-1` | 2 |
| Goemans | `10.1007/s10107-014-0757-1` | 35 |
| Ajtai, Komlós and Szemerédi | `10.1007/BF02579338` | 5 |

These hits overlap across identifiers and were sampled. The S2AG outgoing lists for those old papers were empty under the date restriction. The chapter `10.1007/978-3-642-38189-8_4` and `2608.27247` with `10.48550/arxiv.2608.27247` had no local S2AG match. I have not reconciled all versions or surveyed all later work. Priority and independent verification of the joint control remain open.
