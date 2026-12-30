# How much nonlinear rank survives reassignment?

**Candidate for [faces](../../../../../../OBLIGATIONS.md), 30 December 2026.** Nearly all the rank can be compulsory. An exact tractable example with every ordered-prefix profile in **one** exceptional support class has minimum exceptional width $`\Theta(D)`$ over additions and redesigns with subcubic good cost. It forces rank $t(m-1)$ on each of its $tm$-step panels with the given price coefficients. A further $O(D)$ slots can force rank $tm$. This rules out a width argument using only the tested order readings and freedom to reassign columns. The larger width for the full binary image remains open.

## Which choice is being optimized?

Use [the all-price positive identity (6)](../exceptional-width/count.md). Count each inequality once, over all objectives, allowing arbitrary sharing, free equations, unbounded fibers and ties. The good coefficient functions are permuted by the label group. The exceptional functions are unrestricted. A single nonnegative column per visible point must work at all prices on all chains. No randomness or approximation enters. Put $D=n(n+1)/2$ and let $e$ count the exceptional products. The tests compare successive exceptional changes modulo linear functions of price.

* **Joint reassignments.** [The smallest faces of the row cone](faces.md) determine the full affine freedom of each exceptional column. Quotient even by the sum of the signed freedoms of **every** column of a support class. The rank $`r_\tau`$ remaining on a representative panel still bounds the affine dimension of all the orders in the class on the parent graph. Thus a large class itself can force variation through all allowable positive reassignments, including absorption and changes of several unrelated slots together.
* **A fixed cone.** [Five extra slots per pair](box.md) make the full rank unavoidable on chosen tests of any starting system, preserving the partition by exceptional support. The absolute extra cost is linear in $D$. Unit prices pin just the needed entries. The four relabeled rows then separate their contribution from every old good orbit. Changing the coefficient functions on the unit rays allows a repair. This conversion makes no assumption that the starting system for $`C_n+H`$ is small.
* **A tractable example.** [The cardinality construction](control.md) uses copies of $`\mathrm{conv}\{(\mathbf 1_S,|S|^2)\}`$ with $O(D)$ additional points to control relabeled prices. Transporting entire copies of the same affine slack function makes it possible to pay for every other price using only $O(D)$ exceptional slots. The good cost is $`O(D\log D)`$. All $`(m!)^t`$ profiles give different faces and use the same exceptional support, even with a box and a tied segment added. The example retains the consecutive order readings while dropping the other binary products.
* **Redesign of both sides.** [The complete panels](redesign.md) can be chosen after any polytopal addition and before the rows. For either the tractable target or $`C_n`$, and any $`o(n^3)`$ good slots, the number of profiles with $`r_\tau\le k`$ satisfies

```math
                 \#\{\tau:r_\tau\le k\}\le 2^e m^{k+o(tm)},\qquad t,m=\Theta(n).
```

Consequently $`e=o(D\log D)`$ requires $`r_\tau\ge(1-o(1))tm`$ on almost all panels. For the tractable target, $`r_\tau\le e`$ also gives the matching lower bound of order $D$ under redesign. For $`C_n`$ this is a necessary condition in a regime whose existence is unknown.

**First missing implication.** To infer $`e=\Omega(D\log D)`$ for $`C_n+H`$ it would suffice to force a fixed fractional rank deficit on one representative per support class, after reassignment or even in the signed quotient. That needs information beyond the data used in the control. A useful next test is simultaneous compatibility of different selector and payload roles on the same actual binary-product columns. The control can evaluate a transported copy's entire slack on any other component because each column belongs to a chosen component of a hull. Require this payment when the same point has several independent selector rows active at once. Any positive conclusion must survive arbitrary additions. Independent checking of (33)–(37) is appropriate before using the control.

## Relation to other results

The [rank argument (13)](../broken-symmetry/circle.md) at `99aafda93981300a3951a9304f5c920f38526d2a` gives ordinary exceptional rank at least $(1-o(1))D$ for $`C_n+H`$ at subcubic good cost. The [independent review](../check-rank/review.md) at `21fa79da8f5ecacbc928bea36af0e276723ac384` removes the incident-sum loss in that inequality. Ordinary rank does not detect the difference between a fixed slack summand, which has zero nonlinear rank, and the controls above.

The [prefix count](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/reports/2026-12-30-025116-prefix-faces.md) at `fe9030ddeae05df18f959085b8d8bd16d0da82c2` supplies the orders. The [width argument](../exceptional-width/width.md) and [split example](../exceptional-width/split.md) at `3c0690c317b1a7e9ba566b23ec31df4f82ff5cf1` supply the paired prices, four-row identity, order readings, actual maximizing translates and the benchmark with identical coefficient copies. That split permits free recombination. Here (22) handles the full fixed cone, (28) forces entries despite all such recombinations, and (37) allows redesign with a loss only on the varying marked edges. The [bounded menu](../exceptional-width/grid.md) at the same revision gives cheap equivariant rows on prescribed prices. The control here pays every direction and uses a different target.

[Kaibel, Pashkovich and Theis, v3, Lemma 20](https://arxiv.org/pdf/0911.3712v3#page=15) is the group input to the support reduction. [Gouveia, Parrilo and Thomas, v2, Theorem 3.3](https://arxiv.org/pdf/1111.3164v2#page=9) relates cone lifts and slack factorizations with properness in the forward direction. We use elementary linear programming for the orthant and impose a finite basis of all price equalities for the reverse implication. The extra requirement here is equivariance of one designated list of price coefficients. No symmetry of the output or of preimages is presumed.

[Kaibel and Pashkovich, Proposition 5](https://arxiv.org/pdf/1011.3597v1#page=8) supplies the sorting construction in (31). [Pashkovich, v3, Theorem 9](https://arxiv.org/pdf/0912.3446v3#page=11) lower-bounds fully symmetric extensions for the cardinality indicating polytope. Here only one linear reading of the cardinality indicator is needed. A single label indexes the copy, and the internal sorting lift can be asymmetric. The additional points in (32) allow every translate of the chosen payment without making the target invariant.

[Gillis and Rajkó, v3, Theorem 7](https://arxiv.org/pdf/2206.08022v3#page=15) use a selective window and disjoint minimal faces at exact ordinary rank to identify a factor column. [Krone and Kubjas, v3, Definition 3.1](https://arxiv.org/pdf/1902.02868v3#page=8) study infinitesimal rigidity when both factors can move. The elementary face and kernel description here fixes the row functions, allows redundant generators and measures a projected rank over many columns. No uniqueness of either factor is inferred from those results.

## Discovery and verification

Priority and independent review of these claims are open. The search included program and historical semantic matches for minimal cone faces, common slack columns, rank, partial symmetry and cardinality displays. For example, [the original-slack comparison](../../../../../../../../branches/affine-query-and-spectral-costs-of-common-activation-factors.md#original-slacks-versus-arbitrary-coordinates) at `867577c130d9d91512c62283cd100ea4ad9f7c88` uses nonnegative dual multipliers, and [the joint test](../conflict-cover/joint.md) at `c8b4ae67a7bdb1efe9e72d24947b448d7569e14b` concerns specified menus. Neither comparison is being used as a full-price extension result.

The local academic index covered arXiv 316 through 29 December 2026, S2AG CS v2 dated 10 November 2026 with citations from 2020 and abstracts from 2018, Crossref to arXiv from July 2026, and selected updates. I checked incoming and outgoing records by both identifiers and read the cited preprint statements. The entries below are partial S2AG counts of citations and references. Identical numbers can reflect one merged record.

| Preprint and published identifier | Preprint counts | Published counts |
|---|---|---|
| 0911.3712 and [journal](https://doi.org/10.1137/110839813) | 0 and 0 | 2 and 0 |
| 1111.3164 and [journal](https://doi.org/10.1287/moor.1120.0575) | 29 and 0 | 29 and 0 |
| 1011.3597 and [proceedings](https://doi.org/10.1007/978-3-642-20807-2_23) | 8 and 0 | 8 and 0 |
| 0912.3446 and [journal](https://doi.org/10.1287/moor.2014.0659) | 1 and 0 | 1 and 0 |
| 2206.08022 and [journal](https://doi.org/10.1137/22M1507553) | 5 and 17 | 5 and 17 |
| 1902.02868 and [journal](https://doi.org/10.1137/19M1279472) | unresolved | 5 and 0 |

The coverage gaps include missing references and the extent of changes in published versions. A broader text query failed in the local index. Targeted title, identifier and current web searches and direct preprint checks supplied the comparisons. The search cannot establish novelty.

Run `sh programs/geometric-complexity/sprints/cost-of-cancellation/runs/cancellation-dec30/tickets/row-cone/verify.sh` at the repository root with the sibling mathlib build. [Box tests](box.py) checked 440 identities and 280 mixed-price comparisons. [Control tests](control.py) checked 15,540 relabelings including boundary prices and 36 whole reference panels. [Cone.lean](Cone.lean) checked eight local results including `separate` and `rankTransfer` with Lean 4.19.0 and mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The reported axioms are contained in `propext`, `Classical.choice` and `Quot.sound`. The minimal-face argument, action on slots, price grids, guard construction, lift assembly, counting and asymptotics have hand proofs. The finite checks and Lean lemmas do not verify those steps independently.
