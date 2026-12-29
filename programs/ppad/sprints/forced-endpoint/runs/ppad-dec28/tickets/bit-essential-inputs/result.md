# Essential arguments still force a width gap

**Yes.** The [candidate lower bound](width.md) for [structure and locality](../../../../../../OBLIGATIONS.md) allows $`\epsilon=0.025`$. For all sufficiently large old vertex widths $m$, the new vertex width $n$ and the full new print length $N$ satisfy

```math
            n\gt2.525m,\qquad
            N\ge10.1m\log_2m-O(m),\qquad
            N/L\ge2.525-O(1/\log m).
```

Here $L$ counts all old printed bits. At each width the tests share **one fixed vector of old truth tables and the same source edge**. Every old row depends essentially on both distinct sorted names. Even a printer told every truth table before choosing the literal layout must pay this cost on that vector. The tester then varies only names.

## Exact scope

Use the [source and mutuality rules](../../../../../../CONTROL.md). Both maps in each direction of the comparison have locality two. Fix the output width, fields and every output position's literal in advance of the old name values. Allow constants, omission, arbitrary repetition and either sign of a copied bit, nonuniformly in the width. Require exact directed subdivision plus isolates, preserving zero and the first bit of every embedded word, with a valid zero source. The embedding can vary with the input. No stretch bound, matching or fixed decoder is required.

For $`h=2^{m-1}`$ and old blue-to-red minus red-to-blue count $`\delta`$, the two prescribed pairs of counts, blue-to-red first, are $`(h+\delta,h)`$ and $`(3h/4+\delta,3h/4)`$. Either prescription suffices. We only use a common total $`T\ge h`$ on acyclic prints with one or three old edges, paths of length at most two and all endpoints blue. On these tests $`\delta=0`$.

For two binary names per row, truth bits, bounded extra metadata and fixed logarithmic headers, the old length is $`L=4m\log_2 m+O(m)`$. Each of the target successor and predecessor prints costs $`2n\log_2n+O(n)`$, at least $`5.05m\log_2m-O(m)`$ bits by the width bound. There is no charge for reusing a vertex bit beyond its printed references. All output records and every repeated literal position are included.

## Why essentiality does not rescue the layout

- [Independent names](template.md#four-independently-addressed-blocks) occupy $`(4-o(1))m\log_2m`$ free digits across both old maps. On one common print **any one** of those digits moves a blue endpoint by one bit. All those changes are visible at one red word. Every simultaneous choice still gives exactly one detached path and the source edge. The proof does not require every digit to change an endpoint at every setting. Essentiality itself concerns a row's truth table on the whole Boolean cube.
- [The two-position comparison](template.md#two-chosen-digits-any-two-rows) uses any two different ordinary rows, with either map, column and digit independently selected. Equal bits leave just the source edge. Different bits add a blue–red–blue path. In the predecessor case a relay restores agreement of the data at red. [The simultaneous controls](switch.md) then place many disjoint pairs of rows imposing requirements on the same witness bit.
- [The width argument](width.md#3-charge-the-two-uses-of-a-name-differently) separates slots that cannot serve as reciprocal pointers from those unable even to name a requested helper. A record can still supply a return when one pointer fails. Under $`n\le2.525m`$ this leaves $`\Omega(m/\log^4 m)`$ switches with changes confined to disjoint regions of the successor. Each complete predecessor record can involve only $`O(\log m)`$ such regions on a two-switch test, including the names it can read after either change. A pair escaping every common record forces a path from zero to retain all $T$ crossings while a detached path needs two more.
- [Physical copies](uses.md) have a separate bound on the larger family allowing many detached paths. For $`n=O(m)`$ all but $`O(L/\log\log m)`$ old positions must occur in **each** target map, with the same essential truth vectors. The argument counts distinct terminal labels and possible record mixtures. The three-edge theorem does not rely on this larger family.

The [prior obstruction](../bit-live-digits/result.md) at `5b7a7298b5c918b3cc38992efcabe36fd978db87` gave $`n\gt2.51m`$ using constant tables with arbitrary names, and ineligible records that ignored their inputs. That reasoning alone did not cover the restricted domain. The new controls also leave all truth tables fixed. The numerical gain comes from charging two different uses of a slot separately. The [earlier use bound](../bit-linear-subdivision/bounds.md) at `dd920eac518286780f7b67a218f8b4541a422786` used an ignored second argument. The larger tests above replace it and support all pairings with the fixed tables.

The [two-copy upper construction](../bit-two-map-copies/result.md) at `4d2e694bf4e6138bec5ed0b127c59a4cf38a30c5` still gives a candidate $`O(m)`$ width for the requested restriction on the old maps, with each old name position printed once per target direction. The sharp leading coefficient is open. Signed crossing contributions telescope on each replacement path to the difference of its endpoint colours. This cancellation uses no special layout. A separator may use any representation and can simply return blue on the entire lower-bound family. The proof gives no unrestricted separation.

## Prediction and comparison

I wrote the preceding width, use and subdivision comparisons and had proposed testing essentiality. Before new comparisons I predicted the gap would persist using two aligned sets of coordinates forced to zero on mutual pairs. That would make the individual truth tables essential while leaving those reads inert on the graph. Giving the two directions separate values at the red and blue words made the live test stronger. Two zero anchors still implement fixed auxiliary rules. A comparison with unrelated layouts on different table choices motivated keeping every old table fixed.

- [Gadouleau, 2018, pp. 4 and 7, Lemma 9](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v25i3p48/pdf#page=7) distinguishes exact from permitted interaction graphs by essential dependence and bounds the image of an iterate by independent walks. Compare [v2, Lemma 1](https://arxiv.org/pdf/1512.01448v2#page=4). The second-image argument here counts a particular set of observed inputs after assigning old name digits, and then controls the other printed map.
- [Gadouleau and Richard, v2, Theorem 6](https://arxiv.org/pdf/1503.04688v2#page=18) give Boolean dynamics collapsing to a constant on certain interaction graphs after adding loops. The [journal record](https://doi.org/10.1016/j.tcs.2016.03.013) is a related edition. The distinction between essential inputs and simple dynamics is prior work. Here two simultaneous mutuality equations force the anchor values, while other rows vary the actual endpoint labels.
- [Liao, Sotiraki and Zampetakis, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) address exact endpoint search at fixed locality. [Lee, v1.0.0, Theorem 4.1 part (1b)](https://zenodo.org/records/25293698/files/Main.pdf#page=10) addresses a locality-two search reduction. I checked the latter on the indexed primary pages. These search statements impose no such literal width or normalisation guarantee.

These are comparisons. The proof has no external theorem premise. I searched the program and historical indexes, semantic search, the offline academic graph and current public sources for essential arguments, interaction graphs, finite network images and exact local endpoints. The historical index reported staleness. The academic graph reported S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 updated through 2026-12-25 and Crossref to arXiv from 2026-07. I checked incoming and outgoing links for both network preprints and journal DOIs, the exact search preprint and DOI, and Lee's concept and version DOIs. Reference coverage was incomplete and recent search links were sparse. I did not verify equivalence across editions. Priority remains open.

## Verification and decision

This is an author proof awaiting independent review. [Template.lean](Template.lean) and [Join.lean](Join.lean) check essentiality, the Boolean rules and the shared red word. [Placement.lean](Placement.lean) checks the new numerical margins. [Batches.lean](Batches.lean) proves the comparison witness and record-colouring bound. The $23$ axiom reports use at most `propext`, `Classical.choice` and `Quot.sound`. Sampling, physical placement, passage from the equations to whole graphs, the terminal argument and the asymptotic combination are partly or wholly by hand.

[template.py](template.py), [switch.py](switch.py) and [batch.py](batch.py) check complete sorted prints with one truth vector. They check every mutual pair remaining after the forced assignments. The scripts include $80$ endpoint movements, $352$ active single-digit path removals across both directions, and $`3{,}072`$ paired-address prints. These are finite implementation checks. Replay from the root with Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -e
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-essential-inputs
node graph/github_math.cjs "$d"/*.md
for f in "$d"/*.py
do
    python3 -B "$f"
done
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
cd lean
for f in ../"$d"/*.lean
do
    ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$f"
done
```

**Next decision.** Does a strict width gap above $`5/2`$ persist if each old vertex coordinate may be named at most eight times across both maps? The current tests use high fan-out for the tag and helpers. With a cap, the independent address cube and the simultaneous distribution of equal control bits both need justification.
