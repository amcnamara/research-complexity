# Verification, exposure and scope

[Statement and limits](result.md)

I authored the [arbitrary-vertex parent](https://github.com/amcnamara/research-complexity/blob/2292eda5971d24541d7d878beaebf01e55f675f3/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-any-vertices/result.md) and knew its turn, the whole-row countercontrol, the earlier seam game and the adaptive path precedent. Before further comparison I predicted that $`H-1`$ probes remain necessary. The adverse test was a horizontal wall or dispersed off-seam reads consuming a linear budget. The prediction is unsettled. This is author verification only.

## Reproduction

From the checkout root, with the sibling math packages built, run

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-last-seam-vertex/check.sh
```

The [script](check.sh) lists all 18 Lean files and 18 Python replays. Python 3.14.0, Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` were used. Lean ran with trust zero and warnings as errors. The printed dependencies use at most `propext`, `Classical.choice` and `Quot.sound`. Each note identifies the local calculations proved. The global geometric constructions, quantifiers over readers, counting arguments and circuit estimates remain hand proofs.

* [Exact](exact.md) checks 24 adaptive transcripts at $`H=1152,2304`$ with 4,970 off-seam calls, 18 returns and 318,504,960 triangle positions counting both grids. The two lower prices are 714 and 1,464. The [strip](tilt.md) and [gap](gap.md) replays exercise the longer budgets with restrictions.
* [Batch](batch.md) compares common replies across 331 pivot pairs. [Frame](frame.md) checks 56 pairs on small framed controls and 48 inner pivot pairs at the larger sizes.
* [Corners](corners.md) checks all 19,683 tables on a three-by-three vertex grid, 216 more with the specified exterior, and separate ray and boundary calculations. [Pins](pins.md) checks 31 pairs, including 14,342 routes. The counts describe tests with multiplicity. They do not exhaust adaptive readers.

## Attribution

[Crescenzi and Silvestri, Section 3, Lemma 3.2, working copy pages 7–10](https://www.cs.umd.edu/~gasarch/TOPICS/ramsey/robust.pdf#page=7) use an adaptive path in the admissibility versus tricoloured triangle setting. See the [conference](https://doi.org/10.1109/SCT.1993.336527) and [journal](https://doi.org/10.1007/s000370050008) records. Numbering across versions remains unchecked. [Friedl, Ivanyos, Santha and Verhoeven, v1, Theorem 2, Fact 3 and Section 6 Lemma 6](https://arxiv.org/pdf/quant-ph/0505185v1) give conservation and the SNAKE comparison. See also the [journal record](https://doi.org/10.1007/s00224-008-9121-2). Here both completions have the same exterior and a single positive, and only its side is required. The probe constants and the individual-colour measurement matter for a one-probe gap.

[Kontogiannis, Panageas, Pollatos and Yan, arXiv:2609.23879v3, Section 4, Lemmas 4.3 and 4.5](https://arxiv.org/pdf/2609.23879v3#page=23) have priority for the broad signed correspondence. The present calculations use discrete cancellation. For prior precolouring extension results and differences in winding, properness and permitted anchors see the primary comparisons in [closed walks](winding.md) and [canonical paths](corners.md).

Searches covered the project indexes, primary papers and offline references and citations, including the above publication and preprint identifiers. The local sources included arXiv 316 through 25 December 2026, S2AG CS of 10 November and July 2026 Crossref links. Index staleness, the missing conference DOI locally, sparse citation links and unresolved editions limit coverage. No priority claim is made.
