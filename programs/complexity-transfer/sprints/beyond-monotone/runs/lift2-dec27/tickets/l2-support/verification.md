# SUPPORT verification and comparison

## Decision for the circuit claim

The [host projection and pruning audit](proof.md) at `100fb5b6685812f1970da1feb6dd66f2931c09a4` and [four-regular control](regular.md) at `56fc7972baa12e614ca1c629bef1fa59db01b72d` give the same lower exponents as other approaches in this run. Count those conclusions once. The [ordered test](rank.md) gives an additional criterion for **simultaneous constancy**. The disjoint intervals need only come from comparable pairs with opposite legal signs. Both sets of NOT patterns can be exponentially large, even interleaved, while two thresholds suffice. Every comparison is for the same circuit with all physical uses retained.

The initial prediction concerned compatible local certificates. Pruning and the stronger exterior clamp work, but the global threshold test already defeats the support condition. The decisive change was to put the two possible continuing restrictions and their fresh test inside a single guest before taking the minor. This also lets an entire list of monotone rank cuts replace a list of individual producers. The quantified claim remains conditional on the [large-alphabet degree and minor inputs](proof.md#quantitative-inputs-and-scope). The constructed family needs only the degree and lifting results. Independent review and priority remain open.

## Verification scope

[Force.lean](Force.lean) uses Lean 4.19.0 from the checkout with trust zero and warnings as errors. All declarations below are in `SharedRestriction`.

| Declarations | Checked implication |
|---|---|
| `noCrossing` | After clearing positive factors, the two boundary inequalities and deletion-size bound prohibit a first crossing of half. |
| `gate`, `center` | The active edge product obeys parity at either gate. The designated tuple has the required response under an arbitrary four-edge charge mask. |
| `project` | Given the row, column and remaining-port implications, a single positive projection maps the two generated closures into the two host closures. |
| `step`, `simultaneous` | The calibration error preserves an entire recursive block. Under `Ready` for each producer on substitutions fixing its predecessors, a single wire projection preserves both signs and fixes the entire list. Spare levels are allowed. |
| `Built.restrict`, `Built.ordered`, `transfer` | Starting with raw coordinates and constants, one gate adds one wire with all earlier wires still available. After fixed NOT inputs, a monotone bank preserves all wires with the same binary count. If that count were below the leaf lower bound, the schedule would satisfy `Ready`. Thus a separator satisfying the NOT cap needs at least the leaf lower bound in binary gates alone. |
| `forceRank`, `transcript`, `rankedTransfer` | An increasing rank of bounded range whose separate thresholds fail the leaf test can be fixed on the entire projected cube. If the rank detects strict transcript increases on comparable legal endpoints and the transcript determines all NOT inputs, this fixes those inputs. With each cut costing at most the original total size, the leaf lower bound applies to total size. |

The gate model follows the [bank convention](https://github.com/amcnamara/research-complexity/blob/8041018bf9978daf56a5c09e6609292cd6e0aa8e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-first-crossing/Lift.lean) with an explicit ordered list. The count includes repeated computations. Every fan-out is free. The `#print axioms` reports are empty for `gate` and `center`, only `propext` for `Built.restrict`, and `propext` and `Quot.sound` for `noCrossing` and `Built.ordered`. The other printed declarations add `Classical.choice` to the latter two axioms.

Hand steps include the graph and minor constructions, selection of the leaf graph and alphabet, the size estimates, identification of the generated closures with the recursive promises, establishment of the three port hypotheses in arbitrary graphs, the cone-specific version of `Ready`, comparison price and greedy threshold selection. The formal transfer takes the monotone hardness, projection and recursive shape as assumptions. It imports no external proof.

## Replay

Run from the repository root.

```sh
d=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-support
python3 -B programs/complexity-transfer/sprints/beyond-monotone/control.py
python3 -B "$d/exterior.py"
python3 -B "$d/ports.py"
python3 -B "$d/rank.py"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Force.lean")
node graph/github_math.cjs "$d/proof.md" "$d/regular.md" "$d/rank.md" "$d/verification.md"
node --test graph/test_markdown_math.cjs
```

The original replay covers 4,096 raw input pairs including the charge choices. [exterior.py](exterior.py) keeps a triangle and removes two disjoint edges with several links into the triangle. It checks 64 odd charges and 256 common exterior address settings. At each setting bit masks cover eight independent rows and 64 columns, giving 8,388,608 pairs. Two inconsistent singleton settings each have witnesses individually and none jointly. This test concerns the local clamp, with no pruning-size assumption on the fixture. The [port replay](regular.md#port-replay) and [rank tests](rank.md#checks) report their separate finite coverage.

## Closest evidence and overlap

* [Kardeş, v1, Lemma 2.1 and Remark 2.2](https://arxiv.org/pdf/2612.00464v1#page=4) already gives the first-negation induction and explicitly lists this asymmetric connective. [Fathi, 23 December 2026 working paper, Lemmas 7–8 and Theorem 9](https://zenodo.org/records/25582128/files/Computational_Arrow.pdf#page=8) already gives the exact threshold sweep, rank clipping and a quota composition lower bound. Here the label interval test concerns the actual NOT inputs on comparable legal pairs. The conclusion is simultaneous constancy on one full residual cube, including words outside the leaf promise.
* [Sheshadri, v2, Theorem 17](https://arxiv.org/pdf/2608.07611v2#page=30) treats disjoint OR with a distributional comparison. [Xie, 15 December 2026 preprint, Lemma 17](https://zenodo.org/records/25224353/files/monotone_span_programs.pdf#page=11) presents the deterministic disjoint OR reduction credited to [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/). The [earlier alternating-law criterion](https://github.com/amcnamara/research-complexity/blob/01c32161baa7157015daa8db9f5464d6f91a59ce/programs/negation-lower-bounds/sprints/hardness-preservation/runs/lower-dec26/tickets/lb-synth-ranks/alternation.md) quantifies over distributions and ranks of a total function. These are comparisons. No randomized conclusion or priority claim is inferred.
* The [supervisor's packing argument](https://github.com/amcnamara/research-complexity/blob/093459b74a1f5a536e5a2041c2db8c2a75f68831/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/packing.md) uses a comparison on one block after increasing the transcript threshold. Its all-host rate coincides with the one here. I used the fixed comparison for the later ordered test. [GLOBAL](https://github.com/amcnamara/research-complexity/blob/467830140a56f863779f8974894887f7a23b3aee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-global/span.md) obtains exact total span OR and a four-regular construction with stronger control of the order. [ESCAPE](https://github.com/amcnamara/research-complexity/blob/21d6c5c57f5be48a062dfdb0e15b4bdc1a0d40f3/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-escape/projection.md) embeds sparse span predicates by local affine constraints. The shared estimates are overlapping candidates awaiting review.

I checked the historical and program indices, semantic matches, online statements and local primary pages. The academic snapshot includes S2AG CS v2 from 10 November 2026, partial Crossref links through July and arXiv updates through 25 December. I checked references and citations for the minor theorem and the Kardeş preprint. Several historical vectors were stale. The live Cruz site was unavailable and I used Xie's account. The Zenodo pages were read in the full-text index. The Fathi and Xie release DOIs did not resolve in the offline citation graph. The arXiv metadata for Sheshadri disagreed with the versioned PDF, so the comparison is to the PDF only. No absence inference follows.

**Next decision.** Check the implication from the ordered cuts to the common substitution, especially when ties occur between successive intervals. Separately, the rate for all expanders still needs a way around the general minor loss for a linear exponent. The argument gives no same-host polynomial deletion procedure and no conclusion without a bound on the number or structure of the negations.
