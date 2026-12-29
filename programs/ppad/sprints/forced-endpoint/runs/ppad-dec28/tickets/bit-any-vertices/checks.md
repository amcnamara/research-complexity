# Verification and comparisons

[Statement and limits](result.md) · [Final degree drops](rows.md) · [Sparse probes](route.md) · [One mobile face](turn.md) · [Small switches](pairs.md)

## Prior exposure and first test

I developed the [seam-only argument](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/proof.md) and [the supplied-face vote argument](https://github.com/amcnamara/research-complexity/blob/82977308086033bade40cf4e9937a5fe95a21fd7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-boolean-range/signed.md). I knew the public placement leak, the signed staircase and the earlier boundary controls. Before comparing further sources I predicted the same order as $`\min(2n-1-t,U)`$, possibly the same exact answer. The intended test copied the seam near the middle and tried to hide the slots farther out.

Copying the seam only near the middle leaves the old public placement vulnerable. Also, a connector depending on a whole unknown word could reveal more than the seam colour at that height. The [sparse argument](route.md) instead defers endpoint locations. With many reads, [online integer lifts](rows.md) retain a single reference grid on all observed rows. The predictions about order and the last drops hold for growing unsupplied capacity. The exact formula in the middle and the bounded exceptions in [the result](result.md) are open.

## Closest primary comparisons

* [Crescenzi and Silvestri, A Note on Sperner's Lemma and Robust Machines, Section 3, Lemma 3.2, pages 7–10 of this copy](https://www.cs.umd.edu/~gasarch/TOPICS/ramsey/robust.pdf#page=7) use an adaptive path whose tentative continuation changes to avoid earlier probes. Their two possibilities involve admissibility and the absence of a tricoloured triangle in a triangulated triangle. See also the [1993 conference record](https://doi.org/10.1109/SCT.1993.336527) and [1998 journal record](https://doi.org/10.1007/s000370050008). The locator here is for the linked working copy. I have not checked changes in numbering between the editions. I found this comparison after deriving the advancing-prefix construction. An adaptive hidden path and linear-scale query obstruction have precedent. Here both completions obey the same fixed exterior, with the sole mobile positive on opposite sides in the single-face case. The larger result preserves a Boolean cube of prescribed signed faces on one transcript.
* [Friedl, Ivanyos, Santha and Verhoeven, On the black-box complexity of Sperner's Lemma, v1, 24 May 2005, Theorem 2 and Fact 3](https://arxiv.org/pdf/quant-ph/0505185v1#page=6) give the oriented flow and local conservation. See also the [journal version](https://doi.org/10.1007/s00224-008-9121-2). We use the elementary grid specialization. A search algorithm or an obstruction to outputting a triangle does not by itself bound exact polynomial degree on a leaf.
* [Kontogiannis, Panageas, Pollatos and Yan, Finding a Positive Index Nash Equilibrium is PPADS-Complete, arXiv:2609.23879v3, 26 October 2026, Section 4, Lemmas 4.3 and 4.5](https://arxiv.org/pdf/2609.23879v3#page=23) is prior for the broad signed correspondence. We use direct discrete counts with the stated orientation. The proof needs no continuous interpolation claim.

I checked the program and history indexes by operation and terminology including arbitrary vertex queries, signed thresholds, winding, whole rows, placement and polynomial leaves. The historical semantic index reported staleness. Online searches included unique triangle and deterministic Sperner query bounds and exact signed counting. The local academic graph was searched by title and for references and citations under the two Crescenzi–Silvestri DOIs, the Friedl et al. arXiv and journal identifiers, and both the preprint and arXiv DOI for the 2026 work. Its sources included arXiv 316 through 25 December 2026, the 10 November 2026 S2AG CS subset and July 2026 Crossref links. The conference DOI did not resolve there. The other lookups gave no usable citation links. The primary comparisons above carry the attribution. Priority is open.

## Replay

From the checkout root run

```sh
sh programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-any-vertices/check.sh
```

The author replay used Python 3.14.0, Lean 4.19.0 in `lean/` and the built Mathlib package of the sibling `math/` checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. All four Lean files passed at trust zero with warnings as errors. The printed declarations collectively use only `propext`, `Classical.choice` and `Quot.sound`.

| File | Checks |
|---|---|
| [Pairs.lean](Pairs.lean) | All local sign patterns for the simple switch, flat joins, pair capacity, nonconstant threshold and comparison constants. |
| [Route.lean](Route.lean) | Pulse order, start and finish, preservation below an abandoned pulse, both edge bounds, room and simultaneous independent placements. |
| [Turn.lean](Turn.lean) | Eight-edge join, common values, height range, residue steps at switched sites and scan budget. |
| [Rows.lean](Rows.lean) | Two independent pairs of face signs at the ends of a three-step block, the inactive middle, the two-step toggle, allocation, the forced last gap and height slack. |
| [pairs.py](pairs.py) | 48 transcripts and 168 grids, with 20 forced activations. Includes calls at old public addresses, known witnesses, repeated addresses and order depending on answers. |
| [route.py](route.py) | 36 transcripts and 198 grids. Includes following the current lane, far probes, known addresses, filling candidate bands and blocking both columns and heights. In all there were 3,304 triggers, 584 skipped column pairs and 585 skipped height pairs. |
| [turn.py](turn.py) | 32 transcripts of length $`H-2`$ and 64 grids, with 24 turns, 832 joins and 178 skipped groups. Includes the turn on an exterior read, attacks in either direction and the case with no pairs. |
| [rows.py](rows.py) | 80 transcripts and 320 grids. Includes 18 permanent activations, 37,882 mixed losses under the one-unit reserve, 40 examples achieving the seam upper bound and direct equality checks on observed rows. An additional 23,856 local tests cover 1,392 maximal gap words through length 25, all three starting colours and joint switches on adjacent sites. |

The Python programs reuse the [parent's bit-parallel oriented triangle inspection](https://github.com/amcnamara/research-complexity/blob/9c794f62e87c224f76a579eaafe4f90e56bc46b4/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-seam-samples/grid.py) with a source digest check. The row game similarly checks the parent gap and allocation code before reuse. The 750 grids cover 34,605,563,904 triangle positions in total, counted with multiplicity. Masks over heights let each column test many triangles at once. The checks compare full signed face sets with predictions and replay the replies. The cube tests also sum the top multilinear coefficient over all switch settings. The sign and orientation assertions are stronger than checking just the final bit.

The online consistency arguments over all reading orders, the count of short descriptions across phases, the passage from local formulas to all placed faces and the final degree pullback are hand proofs. These are author checks. Independent review remains open.
