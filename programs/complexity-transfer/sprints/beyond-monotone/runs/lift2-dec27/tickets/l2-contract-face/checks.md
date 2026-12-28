# Verification and provenance

The [face result](result.md) is a candidate hand theorem. Use the repository root and run

```sh
sh programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-contract-face/replay.sh
```

[face.py](face.py) pins the Git blob of the [previous augmentation and rank utilities](https://github.com/amcnamara/research-complexity/blob/d8dc940097b3e7bdbfbdadd06d58b072a33b7612/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/examples.py). It uses the same order, data, seed and auxiliary list as [the assigned replay](https://github.com/amcnamara/research-complexity/blob/16bc0b2886a14935ccbb0b41fe3e2ea184af792f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-law-cover/replay.py).

* At $`P=16`$, all 65,536 data masks and 262,144 auxiliary masks are grouped by cardinality and ranks before and after adjoining the relevant designations and target. The ranks add across summands. Checking all pairs of signatures therefore covers all $`2^{34}`$ ordinary words. The checks find 14,584,240 ordinary positives and 7,627,048 ordinary negatives.
* Counts of ordinary data masks by number of exchanges agree both with direct ranks and with the minor formula. For zero through four exchanges the positive counts are $`144,400,300,36,0`$ and the negative counts $`112,240,100,0,0`$. The replay evaluates deletion thresholds, input selection and the output on both orientations for every legal data mask, using direct rank for the central circuit's specification. Fourteen representatives also go through the augmented column checks.
* At data parameter $`m=1,2,3`$ every binary square matrix and every middle-layer mask were tested, 474,220 combinations in total. The finite check of the normal just enumerates its possible values on the right axes.

[Face.lean](Face.lean) checks the two weight allocations given their dimension inequalities, the exchange count, the deletion and orientation identities and their composition with an arbitrary two-output block satisfying the signed specification. Lean 4.19.0 with trust zero and warnings as errors reports only `propext`, `Quot.sound` and `Classical.choice` across the five statements. The linear algebra, the full-rank block and gate counts, and the transfer premises remain hand arguments. The replay does not verify the internal wiring of the rank block.

The single-layer conversion is classical. [Valiant, abstract](https://doi.org/10.1137/0215037) gives a constant multiplicative and $`O(n(\lg n)^2)`$ additive overhead for slice functions. Here the explicit quadratic deletion tables suffice. The project's [interval calculation](https://github.com/amcnamara/research-complexity/blob/fbb8ebc3faa931178eea409e656ea0255df6c483/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-basis-gap/local.md#direct-price-without-the-extra-hypothesis) already uses this base case. The relevant deduction is that the entire contracted face has a common data layer, including its nontrivial exchanges, and both orientations can share the block. The projected minor and Schur complement calculations are elementary.

Program searches included slice functions and complementary bases. The partial offline S2AG computer science snapshot dated 2026-11-10 returned three incoming and zero outgoing links for the Valiant DOI. The July 2026 Crossref to arXiv mapping and arXiv metadata through 2026-12-25 do not establish coverage of older sources. No separate preprint was identified for that article. Priority remains open.
