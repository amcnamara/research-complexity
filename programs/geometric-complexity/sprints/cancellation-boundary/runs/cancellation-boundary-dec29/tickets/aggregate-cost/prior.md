# Sources, claims and replay

[The result](result.md) is an author candidate for the torsion obligation. The physical claims are conditional on the particular geometric constructions cited below. The proofs about affine prices, numerical alphabets, determinants, accuracy and scalar pairs make their own assumptions explicit. There is no independent review of this combination or priority determination.

## Dependency and novelty boundary

* [The single observation](../local-classes/deletion.md#one-common-linear-observation) at `4077c1a1d75378371816397348ff9ea2666a2e4e` fixes the target. [The common-host price bound](../one-host/width.md) at `72672db19733b944bb43bec42e64cf3a491e0fdf` already has the quarter loss and opposite winners for an independently priced family. We use its matching control. Our one prescribed sum allows unrestricted affine mixing of the old readings. Its locality estimate comes from geometric comparisons on widely separated flag changes. We make no new claim about which cubic faces survive.
* [The common frames and path examples](../lift-invariance/geometry.md) at `e1b104c1b15018cc140d137882fe678b277cfa63` and [the fixed inventory](../fixed-markings/realization.md) at `724d6dc8157a18dbc7419ae2527d718059b5e66e` provide the separated interpretation and constant controls. Those examples vary an invisible marked relation at fixed scores. Here the missing numerical score is nonaffine in the old ones. In particular the denominator of an old **source** pairing matters, even if injected controls have bounded exponent.
* The [product source](../../../../../marked-covers/runs/marked-covers-dec29/tickets/local-loops/routing.md) at `2e5b175566e938b4b69abae7ea8fb992f900951a` and its [review](../../../../../marked-covers/runs/marked-covers-dec29/tickets/check-local/review.md) at `2a9097e08b82d3d3de73ddb2f8b922aea2abc38a` supply simultaneous actions and geometry. Our product-group calculation, use of equal-activity switches, quantitative path argument and long-curve tests are further steps. In particular a review of the source alone cannot certify them. The optional [contour source](../../../../../marked-covers/runs/marked-covers-dec29/tickets/unique-loops/contour.md) at `0b11c8d638ede05f612345783e455e955aa9975e` is relevant only to the redesigns. It is not assumed to have exchangeable caps.
* The geometric dependencies are the [box and splitting](../../../../../marked-covers/runs/marked-covers-dec29/tickets/separate-lifts/surgery.md) at `dca2972a89645dfc14b18f533c58d8437367e1e0`, [slope collars](../../../../../marked-covers/runs/marked-covers-dec29/tickets/uniform-slope/collar.md) at `1d4c576db0041e4fc56123ac29362e1a2c4da77e` and [lifted replacement](../../../../../marked-covers/runs/marked-covers-dec29/tickets/lifted-linking/transfer.md) at `21c26e61f65d1b2c364d557607267a3864726192`. For one variable order the [selected-contact proof](../../../../../marked-covers/runs/marked-covers-dec29/tickets/selected-contact/selection.md) at `1289cf121d2e5b402f4f75124a60644b6491d117` and [meridian consequence](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-171905-lifts.md) at `2321b08bd2f473b047539e7177ee887c64ef0c5d` already give the construction. The $m$-contact application uses the old singles. We add the incidence comparison and explain how to keep old order readings with corrected copies. The two-component construction instead holds the new orders and added paired type fixed while varying a numerical self-pairing.
* [Garoufalidis and Levine, v2, Proposition 2.6](https://arxiv.org/pdf/math/0005280v2#page=7) already realize almost-even Hermitian group-ring matrices by framed links whose components are nullhomotopic. See also [their journal version](https://doi.org/10.2140/gt.2001.5.551). Our use requires the actual based transports in all five-sheet actions, bounded local load, marked meridians after filling, controlled slopes, a preservation map at the last step and a chart for comparing numbers with no wrap. General matrix realization alone does not give these prices.
* [Barrington, 1989, Section 3, Theorem 1](https://doi.org/10.1016/0022-0000%2889%2990037-8) gives the classical conversion of bounded fan-in depth into short width-five permutation programs with a specified cycle test. We use that familiar principle only on two counts of supplied labels. We verify the words directly for the available peripheral generators, including **all** cap frames and the inactive evaluations. [Bennett, Martin, O'Bryant and Rechnitzer, Theorem 1.2](https://personal.math.ubc.ca/~bennett/BeMaObRe-IJM-2018.pdf#page=5) gives more than the fixed-progression prime estimate required here, also available in [preprint form](https://arxiv.org/abs/1802.00085). No effective threshold from it is claimed.
* [Grande, Padrol and Sanyal, v2, Corollary 2.2 and Lemma 2.3](https://arxiv.org/pdf/1601.02416v2#page=4) give the face and disjoint-facet inequalities. Compare the [journal article](https://doi.org/10.1007/s00454-017-9925-4). [The earlier reuse tests](../face-reuse/matching.md) at `882a2f33b414a4359b5254fdd5df9b17afd9e7df` already use four masses per matching block. Our deduction uses a cube summand after arbitrary common addition to compare **optimal** total inequality counts in this control. The larger positive-side floor on the mixed hull is also a deduction from those face principles.

## Search coverage

On 30 December 2026 UTC I checked the published program and history indices, the local semantic collections and offline academic graph for torsion orders, cap meridians, equivariant and surgery linking, bounded-width branching programs, primes in progressions, cube summands, disjoint facets and hypersimplices. The semantic hits included unrelated uses of linking and spanning trees. The local graph reported arXiv release 316 with updates through 29 December, July 2026 Crossref links to arXiv, and S2AG CS v2 of 10 November with filtered endpoints and citing years from 2020. I checked primary statements and the reference and citation views under available preprint and journal identifiers.

The cached Garoufalidis–Levine citation views give $22$ incoming records under both identifiers. For Barrington the journal seed has $57$ incoming CS records and no outgoing records there. For the prime estimate the [journal identifier](https://doi.org/10.1215/ijm/1552442669) and preprint give very sparse Crossref hits. The hypersimplex paper has two incoming CS and three outgoing Crossref records under both identifiers. These views overlap. The additional OpenAlex requests for Barrington and the prime estimate failed authorization and do not supply outgoing updates. A Semantic Scholar refresh stopped on throttling. Full edition comparisons, citation coverage and priority remain open. No argument depends on the absence of a search result.


## Replay from the repository root

```sh
s=programs/geometric-complexity/sprints
d=$s/cancellation-boundary/runs/cancellation-boundary-dec29/tickets/aggregate-cost
old=$s/marked-covers/runs/marked-covers-dec29/tickets
for test in caps digits switches paired fractions_check prices; do
  python3 -B "$d/$test.py" || exit 1
done
(
  cd lean || exit 1
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for test in Meridian Switches Pairing Long; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/$test.lean" || exit 1
  done
)
python3 -B "$old/../reports/2026-12-29-171905-lifts.py"
python3 -B "$old/selected-contact/check.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

The tests of the full dictionary import [dictionary.py](../lift-invariance/dictionary.py) at the geometry pin above. The two earlier tests use the meridian and selected-contact pins above.

| Evidence | Extent |
|---|---|
| [caps.py](caps.py), [digits.py](digits.py) | $62$ lifted presentations, nine cap solutions, $36$ local gate tests and $560$ supplied sums. |
| [switches.py](switches.py), [prices.py](prices.py) | All $256$ switch assignments against $2933$ old entries at $m=4$, layout checks through $m=16$, isolated XORs and full rank witnesses through $m=12$, all $15$ nonempty matching tie sets. |
| [paired.py](paired.py), [fractions_check.py](fractions_check.py) | $705$ signed ten-generator presentations, $276$ local sums, $9964$ count and sign tests, $13$ radix boundaries and $148$ rectangles on raw assignments. |
| [Meridian.lean](Meridian.lean), [Switches.lean](Switches.lean) | The three final relations, the order decoder, cancellation for affine prices, the tie test and the error constant. |
| [Pairing.lean](Pairing.lean), [Long.lean](Long.lean) | Determinant, inverse, diagonal, no-wrap estimate, self-linking decoder, signed fraction and two-weight calculations, strict rank inequality after the minor bound and the scale recurrence. |

Lean 4.19.0 at `6caaee842e94` used the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The fourteen declarations reported only `propext`, `Classical.choice` and `Quot.sound` in total. The earlier meridian test reproduced $5832$ triangle scores, $120$ simultaneous relabelings and the independent conjugation failure. The selector replay covered two, three and five sheets. These checks do not generate a hyperbolic mesh, prove the lifted chain models, verify the placement and routing arguments, prove the general minor estimate or certify the external theorems. The proofs of those steps or their explicit dependencies are in the linked notes.
