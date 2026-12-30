# Evidence and decision for path overlap

**Decision.** Keep the [bound on the cost of shared comparisons](paths.md) as an author candidate for the signed obligation. It applies after arbitrary redesign to the actual scalar support. Do not add depths from different restrictions. [One polygon chain](chain.md) pays every locally optimal charge at a large family of disjoint faces in a tractable support. [One matching star and its signed variants](contacts.md) meet simultaneous local tests on the original correlation prices. Neither comparison yields $`\omega(D\log D)`$.

**Next discriminating test.** At a generic pair of faces the rank forces distinct suppliers, possibly only one edge from their respective marks. To force super-counting work via a quadratic number of these paths, their total number of preceding physical maxima must be $`\omega(D\log D)`$ after bypasses. An average length $`\omega(\log D)`$ on $`\Omega(D)`$ disjoint paths would suffice. Test the depth of the **transfer to the marked inputs** on the same graph, allowing affine shortcuts. A long chain *after* short transfers is compatible with all the matching tests. The use of genuinely different payload interactions in the [overlapping orders](../scalar-records/blocks.md) at `9f502ec5368aaa2bdb8b3c03918d33f8b8bcf59e` is one reason to try other faces. That author candidate forces many ties at one price and has a stronger leading count. It does not require a linkage between different prices.

## Comparison and attribution

* The [marked-cover closeout](../../../../../marked-covers/runs/marked-covers-dec29/reports/2026-12-29-183405-closeout.md) preserves prescribed score readouts. The [cancellation closeout](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-040616-closeout.md) and [prelaunch review](../../../../PRIOR-ART.md) distinguish evaluating supplied terms from computing the difference. All three were present at `d4db31edbfa303d83a1a78e3e0998a5a488641fb`. The [launch comparison](../../reports/2026-12-30-045327-startup.md) at `a87172cab578d9420cabbd9796f929329804ba3e` already stresses the upper bound on a projection. The tests here retain all price coordinates on specified open neighborhoods.
* The [negative-side tie argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/negative-faces/choices.md) at `3fd99ebb189017c28d3c74b81a08be85f2eaead3` selects tied calls feeding a convex decomposition. Here we work directly with differences of the two resolved slot gradients. The earlier [depth review](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-depth/review.md) at the same revision concerns an exact supplied negative support, with a lift budget on the positive side. Its height correction permits skip wires. It supplies no lower bound on the lengths of the distinct input paths here. The [witness comparison](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/witness-transfer/scope.md) at that revision concerns a common affine conversion of witnesses. Our scalar network is never asked for such a conversion.
* The path determinant is classical. See [Lindström, 1973](https://doi.org/10.1112/blms/5.1.85) for the matroid origin and [Stembridge, 1990, Theorem 1.2 and proof](https://www.mat.univie.ac.at/~kratt/bedlewo/stemb-nonint.pdf#page=4) for the acyclic path argument. For signed coefficients and unspecified terminal permutation the needed cancellation is given explicitly in [paths.md](paths.md#proof-with-all-bypass-wires). The application concerns two formal resolutions of the *same* maxima. Its extra step is the rank forced by shared pivot IDs, distinguishing the incoming comparison from the forwarded output.
* [Goodrich, 2011, Figure 1](https://ics.uci.edu/~goodrich/pubs/C-152.pdf#page=4) gives a prior butterfly-like compaction network in an external-memory model. We derive the elementary rank-modulo routing directly and charge scalar binary maxima for both coordinates of the permutation, the labels, all transmitted prices and the final competing scores. The compacted values are locally exact real wires. The argument needs no I/O or sorting theorem.
* [Hertrich and Loho, v4, Theorem 4.1](https://arxiv.org/pdf/2411.03006v4#page=12) concerns virtual extension complexity and maxout size on the whole support. [Safran, Theorem 1.1](https://arxiv.org/pdf/2601.01417v1#page=2) prices width for maximum in a limited depth range. Neither converts a depth statement into separate long paths. The polygon and line-count predecessors are listed with the [first publication](chain.md#resources-dependencies-and-checks) at `31334b76b48a81bc975402d7b1da71891239b2e1`. The new claims are self-contained human arguments with the partial checks below, without external conjectural assumptions. Priority and independent review remain open.

## Search boundary on 30 December 2026 UTC

Lexical and semantic searches included shared path depth, physical maximum, parabola polygon, activation patterns and face dimension, vertex-disjoint paths and rank, Lindström path matrix, stable compaction and concentration networks. The local index includes the CSLib declaration `det_dagPathWeightSum_eq_sum_nonIntersecting` in [the indexed revision](https://github.com/cslib-community/cslib-frontier/blob/5e232e88820c060d511553d42682003091bc816a/CslibFrontier/Foundations/Combinatorics/LindstromGesselViennot.lean#L623) as a search lead only. It was not imported into the pinned Lean environment.

The academic graph used S2AG CS v2 from 10 November 2026 with restricted fields and years, Crossref links through July, and arXiv snapshot 316 with changes through 29 December. Both citation directions were queried for the cyclic polygon (arXiv 1401.8138 and DOI 10.1007/s00454-015-9682-1), virtual networks (2411.03006 and 10.1137/25M180130X), depth (1602.04485 and 2601.01417), compaction (1103.5102 and 10.1145/1989493.1989555), and the Lindström and Stembridge DOIs above. Coverage was sparse. The bulk graph returned no references for the polygon, Telgarsky or compaction records and did not resolve several DOI endpoints. The 2411.03006 arXiv record had separate citation updates. An OpenAlex reference refresh was incomplete. Follow-up citation or PDF requests for the two path sources, the polygon, Telgarsky, compaction and the journal virtual-network identifier remained queued at drafting. These gaps prevent a priority conclusion. No numerical survey counts as a proof audit.

## Replay from the repository root

```sh
d=programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/path-overlap
for name in replay slots route blocks; do python3 -B "$d/$name.py" || exit 1; done
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for name in Fold Switch; do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/$name.lean" || exit 1
  done
)
```

| Evidence | Coverage |
|---|---|
| [slots.py](slots.py) | Rational ranks by integer elimination at sizes $`m=3,\ldots,8`$. It checks 56 prefix prices on the fixed lists, the conflict winners, the pivot difference rank and the shared mixed-coordinate chain. The completely symmetric first trial lost one rank before the tail correction. |
| [route.py](route.py) | 345 centers and 1,035 signed price matrices at $`m=3,4`$, including 5,279,040 strict scalar comparisons. It tests the normalization, both matrix passes and canonical slot winners. |
| [blocks.py](blocks.py) | 4,435 centers, with 71,905 individual slot scores under simultaneous rational perturbations. All six-label block orders are included. At eight labels it samples block orders on every split. Both sizes also test the value eight versus one off the covered price family. |
| [Switch.lean](Switch.lean) | The signed switch identity, strict transmission, distinct rank residues, two elimination steps and overlap arithmetic. The six axiom lists use only `propext`, `Quot.sound` and, on four lemmas, `Classical.choice`. |
| [replay.py](replay.py) and [Fold.lean](Fold.lean) | The separate [polygon checks](chain.md#resources-dependencies-and-checks) include all switches on a short line and the exact arbitrary-length recurrence. |

The scripts check fixed finite data using integer or rational arithmetic. They do not certify asymptotics or a global identity. There is no formal proof here of the graph induction, determinant argument, geometric ranks or full routing construction.
