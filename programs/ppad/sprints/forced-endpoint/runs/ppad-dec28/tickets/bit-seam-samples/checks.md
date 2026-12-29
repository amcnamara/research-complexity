# Comparison and verification

[The degree formula](proof.md) · [Adaptive replies](gaps.md) · [Short descriptions](compact.md) · [Replay](check.sh)

## What changes with seam access

I worked out the [parent supplied-face argument](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/signed.md#exact-signed-counting-with-cancellations) and its ordered subdivision. I had also read Section 4 of the signed correspondence and the relative boundary and succinct seam results below. Before new comparisons I predicted that full degree would survive adaptive probes when linearly many seam sites remained untouched. I planned to answer a common background and fit the remaining votes into unqueried sites. The counterpossibility was a public crossing carrying information about many choices.

The background idea on its own misses an important case. If a reader leaves isolated unknowns between equal colours, no such two-step gap changes the winding. Even with many unknowns the all-two transcript can be decisive. The reply strategy chooses colours so that each split preserves the **maximum** possible width for both new gaps. This yields the rounded two-thirds law and an optimal nonadaptive consecutive read strategy. The extra argument about quotas is needed when the reader may take exponentially many samples on a succinct instance. An arbitrary list of replies could cost one circuit record per seam vertex.

* The [relative boundary result](https://github.com/amcnamara/research-complexity/blob/e71d3d57dbaef663bfa9eed7e290b913542a1a67/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-relative-boundary/decision.md#when-every-answer-works) gives the vote margin and identifies the no-cancellation condition. The exterior orientation in the present problem is the one in the parent supplied-face result. The same signed totals apply. The threshold can change while the entire exterior stays fixed.
* The [succinct seam comparison](https://github.com/amcnamara/research-complexity/blob/c0b6412568df691ae070706fa38f1510439fa803/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-succinct-seam/result.md) gives complexity comparisons for printed descriptions with box promises. Here an adaptive observer can only read the designated labels before choosing a polynomial. We give the cost of representing the lower-bound examples by circuits. No conversion from arbitrary readers of the printed bits is assumed.
* The [parent staircase control](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/test_signed.py) has name-dependent crossing heights. On its fixed public slots a label tests at most one vote, and known candidate heights permit recovering votes one at a time. Our alternative construction makes a complete vote cube compatible with one common transcript. The seam can vary jointly with all the votes. The **signed face indicators**, on which degree is measured, remain literals or constants.

The result strengthens a restricted information bound. Neither linear signed coefficient mass nor the runtime of every separator is controlled by the argument.

## Primary comparisons

[Friedl, Ivanyos, Santha and Verhoeven, On the black-box complexity of Sperner's Lemma, v1, 24 May 2005, Definition 8, Theorem 2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=6) treat oriented boundary flow and the search query model. The [journal version](https://doi.org/10.1007/s00224-008-9121-2) is from 2009. We use the elementary edge cancellation identity, proved directly for our grid. A bound for finding a fully coloured simplex does not give a degree bound after information about a signed sum.

[Kontogiannis, Panageas, Pollatos and Yan, Finding a Positive Index Nash Equilibrium is PPADS-Complete, v3, 26 October 2026, Section 4](https://arxiv.org/pdf/2609.23879v3#page=20) is prior for the broad signed endpoint correspondence. Section 4.1 specifies the staircase, switches, enlargement and discrete colouring. Lemmas 4.3 and 4.5 give the full triangles and endpoint orientations. The [earlier routing control](proof.md#what-the-earlier-routing-would-reveal) uses the discrete placement in that preprint with the parent modifications. The main proof works directly on integer columns, with no dependency on a continuous interpolation theorem or any analytic degree claim.

Lexical and semantic searches in the shared program and history indexes covered adaptive seam labels, signed degree, winding, boundary probes and cancellation. The historical semantic index was flagged stale. Public searches included winding query complexity, tricoloured paths, signed Sperner counts, decision trees with polynomial leaves and boundary labels. We checked both directions of the local citation graph for `quant-ph/0505185` and its journal DOI and for `2609.23879` and its arXiv DOI. The local index resolved the records but returned no usable reference or citation links. Its coverage included arXiv 316 updated through 25 December 2026, S2AG CS of 10 November 2026 and July 2026 Crossref links. The theorem locators follow the linked preprints. Bibliographic coverage and priority remain open.

## Reproducible checks

From the checkout root, run

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/check.sh
```

The script uses Python's standard library, Lean 4.19.0 in `lean/` and the sibling `math/` build of Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All Lean files passed at trust zero with warnings as errors. The printed declarations collectively use only `propext`, `Classical.choice` and `Quot.sound`.

| Check | Coverage |
|---|---|
| [Gaps.lean](Gaps.lean) | Every residue split, both choices of charged cost, the width rounding, distribution of old units and elementary capacity bounds. |
| [Compact.lean](Compact.lean) | Feasibility of splitting quotas, the halving inequalities, frozen totals, cost changes and a bound on changes in a step sequence. |
| [Strip.lean](Strip.lean) | Start, finish and fixed values of the clamp, its edge inequality, exclusion of a full triangle from a height range of one, and scalar room bounds. |
| [gaps.py](gaps.py) | Independent minimax recursion from complete words on lengths 3, 6 and 9, and 798 compatible walks on longer seams. |
| [compact.py](compact.py) | 62,361 allocation cases. Ten reading orders, including an answer-dependent order, with 200 transcripts and 730 walks. In 113 transcripts one capacity reached its reserve. Eight splits used the exceptional opposite allocation. |
| [grid.py](grid.py) | The entire indicator vector on 80 grids, including supplied neutral pairs. Colour masks test all 1,650,917,376 triangles across these grids. A scalar clamp checks selected columns. The script checks the exterior, transcript, addresses, signs, coefficient and complete-seam recovery. An additional 91,520 count profiles test the unanimity condition. |
| [staircase.py](staircase.py) | Imports the pinned parent edge routine after a digest check. All seam positions on 170 public-slot settings, with 2,782 crossing switches. Each nonconstant site depends on just one vote, and every vote is detectable. |

The adaptive invariant across arbitrary transcript lengths, the grouping of successive splits, the placement of pulses, circuit sizes and the final degree reduction are hand arguments. These are author checks. Independent verification is open.

**Next decision.** What remains when the same number of labels may be queried anywhere? In the present family a reader can inspect column two at the first interior height of a known slot. It sees a non-two colour exactly when that slot is on the left. A lower bound for arbitrary label access must address this disclosure or relocate the slots. No such bound is inferred from the seam game.
