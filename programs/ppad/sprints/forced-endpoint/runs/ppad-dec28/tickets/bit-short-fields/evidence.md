# Short fields and exact projection

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

[Wire tradeoff](cost.md) · [Simultaneous read proof](reads.md) · [Geometric application](layout.md)

## Handback

At fixed depth with length-only wiring, a common verifier of all returned bits needs $`\Omega(m\log^2 m/\log\log m)`$ supplied bits at near-linear physical cost if each bit can be affected by only a bounded number of high-address groups at once. Each such group contains order $`\sqrt m`$ requests and table bits, with their lower address digits. A field can be a nonlinear function of everything in those groups. The group choices can be adaptive. The precise test permits a polylogarithmic global selector. Only one accepted representation must have these properties, and soundness must hold even for malformed certificates. No separate prefix observation, indivisible word or comparator circuit is assumed. The same obstruction applies if such fields first pass through a charged shallow decoder.

For exact endpoint projection the [table graph](layout.md#source-with-a-whole-table-at-each-endpoint) forces all returns even on an agreeing input. [The staggered implementation](layout.md#construction-without-complete-word-checkpoints) matches the bound with individually saved digits and preserves every endpoint, sign and literal half, including on mixed descriptions. The [quantitative version](cost.md#quantitative-lower-bound) requires a fixed power above linear in wires at $`O(m\log m)`$ width with bounded activity. For every fixed $`\epsilon\gt0`$ the target width is possible with $`O_\epsilon(m^{1+\epsilon})`$ wires. The constants in the width need not stay bounded as the exponent goes to zero.

**Open decision.** At the target length with $`m\log^{O(1)}m`$ wires, a genuine encoding using many groups at a time could evade this proof. For polylogarithmically bounded activity it would require average activity $`\Omega(\log m/\log\log m)`$ even after allowing an inexpensive common decoder. A next test is to certify all returns with fields combining that many independent groups and rule out a shorter description by local fields. Merely masking every bit by a shared global function is insufficient, as the recoding test shows. The lower-bound examples have common colour zero. They incur no cost to decide that bit. The upper bound also gives a signed threshold. The new lower bound has no such implication. The general threshold-only question at target length and near-linear wires stays open.

A proof in the specified larger model and an all-input matching construction justify this handback. The obstruction is a candidate for review, with no conclusion on unrestricted polynomial-time separators.

## Exposure and tests of the prediction

I authored the seven preceding GEOMETRY handbacks through [the whole-record result](../bit-log-address/address.md). This includes exposure to signed tiles, clock restrictions, the port graph, conditional sensitivity and the grouped tape. Before fresh comparisons I predicted a loss for raw fragments carrying independent low digits, with parity recodings and control choices as countertests. That reasoning alone fails for arbitrary functions of a word. I then recorded the balanced-group test and a possible transfer through row separators. The initial idea required carrying a whole suffix or its position to a specified output. Sorting within a group could move that position. The argument here checks only a single bit per request and instead counts forced slices of a **common** table over all possible row names.

Subsequent predictions before the respective tests concerned the table of disconnected edges, pointwise group activity, staggered digit times, the change of routing and tie rule, global masks, and the quantitative dependence on the wire budget. The group replacement argument, the list count for repeated names, and the separate charging of active copies are the main new proof steps. The test distribution supplies two requests per used name. A spliced input may break that distribution, so the ordinary all-name soundness condition is essential to this proof. The previous adjacent-rank family and the present distribution have different restrictions. The extension covers ordinary full and partial comparator traces and many other encodings. It makes no assertion about arbitrary extra fields controlled solely on the previous restricted family.

## Prior comparisons and dependencies

* Kontogiannis, Panageas, Pollatos and Yan, [arXiv:2609.23879v3, 26 October 2026, Section 4, Lemma 4.3 and equations (20)–(21)](https://arxiv.org/pdf/2609.23879v3#page=23), with the [vertex orders used in Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28), already give the broad discrete signed correspondence. Exchanging two labels aligns the reversed orientation convention. Only the discrete statement is used for comparison. The withdrawn analytic degree claim is excluded.
* The [uniform AKS premise](https://doi.org/10.1145/800061.808726) is used in the form of Holmgren and Rothblum, [CCC 2024, Lemma 8, p. 11:6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6), also [TR23-113, Lemma 4.5](https://eccc.weizmann.ac.il/report/2023/113/download/#page=5). Their [Section 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=16) computes $q$ simultaneous reads of $n$ bits by logarithmic-depth circuitry of size $`O(n+q\log^3 n)`$. Here the low-depth operation is verification of a supplied string, with the physical wire count and this string's length charged separately. The finite comparison schedules follow [Batcher, 1968](https://doi.org/10.1145/1468075.1468121), including the [odd-even merge in Figure 4](https://scispace.com/pdf/sorting-networks-and-their-applications-1rtii9aveu.pdf#page=3).
* Wang and Yin, [arXiv:1404.5743v2, 28 April 2014, Lemma 4](https://arxiv.org/pdf/1404.5743v2#page=5), [ICALP 2014](https://doi.org/10.1007/978-3-662-43948-7_86), provide the comparison with rectangles from static data certificates. We use no static preprocessing assumption or theorem from that work. Here a partial assignment is forced by soundness on a hybrid, and the count prices many such patterns at once even when selected jointly with all queries.
* External proof inputs for the group resampling estimate are [Rossman, author manuscript of 21 June 2017, Theorem 6.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6), [Huang, v2, 29 August 2019, Theorem 1.4](https://arxiv.org/pdf/1907.00847v2#page=3) and [Midrijanis, v2, 27 March 2004, Theorem 4](https://arxiv.org/pdf/quant-ph/0403168v2#page=3). The latter two are needed for the pointwise activity formulation. For fixed support lists or bounded adaptive query paths, truth tables or path expansion suffice. Compare [Aaronson, Ingram and Kretschmer, v4, Theorem 42 and Lemma 43](https://arxiv.org/pdf/2111.10409v4#page=34) and [the earlier conditional selection deduction](../bit-short-address/entropy.md#selecting-a-sensitive-predicate). The external results were used as stated and have not been independently audited here.
* The program, historical and paper indexes and online sources were searched on 29 December 2026 UTC for multiselection, repeated reads, permutation routing, indexing rectangles, nondeterministic certificates, sensitivity and wire versus depth. The historical index warned of staleness. I checked the relevant published siblings directly. The nearby [single-occurrence transfer](../bit-single-copy/upper.md) at `6070259f2c0cbedb3c290b356ac634733b23a7e6` changes printed input length in a different simulation. The [affine budget](../bit-affine-budget/result.md) at `efc654e0d43fa6c78920a184b929d8b36dd50a33` prices common rank in a violation identity. Neither result supplies a short projected address.

The offline academic sources were S2AG CS v2 dated 10 November 2026, arXiv 316 through 25 December and Crossref links of July 2026. The table gives incoming and outgoing S2AG counts from citation and reference searches. Indexed variants on the same row had matching counts.

| Identifier | Incoming | Outgoing |
|---|---:|---:|
| Signed correspondence, arXiv and arXiv DOI | 0 | 0 |
| Holmgren–Rothblum, CCC DOI | 4 | 22 |
| AKS and Batcher conference DOIs, respectively | 89 and 494 | 0 and 0 |
| Wang–Yin, arXiv, arXiv DOI and ICALP DOI | 4 | 0 |
| Huang, arXiv and arXiv DOI | 120 | 0 |
| Midrijanis, arXiv and arXiv DOI | 36 | 0 |
| Aaronson et al., arXiv and [CCC DOI](https://doi.org/10.4230/LIPIcs.CCC.2022.20) | 21 | 56 |

The [Huang journal DOI](https://doi.org/10.4007/annals.2019.190.3.6) did not resolve there. The Rossman manuscript had no title match and a separate Midrijanis published edition remains unresolved here. The Wang–Yin record had one Crossref reference and one incoming Crossref link. The preprint text supplies the locator. Incomplete citation and edition coverage leaves priority open.

## Verification coverage

[Rectangle.lean](Rectangle.lean) proves that a common forcing record and a common separator pattern allow the row from either accepted assignment to be checked against the other's table. It also proves the invariance of activity in a group fiber. At Lean 4.19.0 with trust zero, `one_port`, `same_gate` and `all_tables` use `propext`, `Classical.choice` and `Quot.sound`. The theorem `same_fiber` has no axioms. [Heads.lean](Heads.lean) proves the mutual edge equivalence, source, all-endpoint characterization and exact return test. The first of these uses no axioms, the others use `propext`. The asymptotic estimates, selected-record compression, sparse graph counting, circuit transfer, orientation and wire totals are hand proofs or calculations. No independent verification is claimed.

[stagger.py](stagger.py) generates the rules and fixed grid. The tests use two finite schedules of logarithmic-squared depth. The asymptotic upper bound invokes a uniform logarithmic-depth network via the same layer interface. These tests do not implement AKS or estimate its constants.

[read_tests.py](read_tests.py) compares the generated rules against explicit word swaps and direct table values. For each schedule it covers all $`4096`$ four-name and four-bit-table combinations. Each of the $`3712`$ cases with repetitions also gave a second history by exchanging equal keys. The strict test rejected those alternative histories. The deliberately relaxed check accepted them. Both rejected all $`4096`$ flipped reports per schedule. Both also rejected two splices exchanging histories of all-zero and all-three names on the same all-one table. The strict checks rejected all $`592`$ and $`532`$ tested single-bit corruptions for the respective routes. At sixteen reads each route checked $`1536`$ samples from six balanced high assignments with independent permutations in both halves. Each probe varied only one group. No tested bit responded to more than one group at the chosen base points.

| Read schedule | Fields | Depth | Ports with output | Maximum fan-out |
|---|---:|---:|---:|---:|
| Four, bitonic | 144 | 12 | 5553 | 113 |
| Four, odd-even | 129 | 12 | 4150 | 89 |
| Eight, bitonic, period three | 528 | 12 | 23313 | 237 |
| Eight, bitonic, final digits only | 288 | 12 | 1056289 | 36845 |
| Sixteen, bitonic, period three | 1712 | 12 | 85665 | 529 |
| Sixteen, bitonic, period six | 1264 | 12 | 314145 | 2993 |
| Sixteen, odd-even, period three | 1565 | 12 | 63141 | 433 |
| Sixteen, odd-even, period six | 1117 | 12 | 161693 | 1713 |

These counts are for the bank including equality to separate public returns. [recoding.py](recoding.py) tests periods three through six and the shared masks of [the decoder control](cost.md#what-if-every-printed-field-mixes-many-groups). On the four-group control, $`1055`$ encoded bits responded to all four group probes and $`510`$ to three. Checking the original, encoded and composed histories took $`63141,75687,88207`$ ports, respectively, on the sixteen-way odd-even schedule. All passed $`66`$ correct cases and rejected $`66`$ incorrect reports. A deliberately inconsistent output using the opposite mask on one decoded reply accepted all those incorrect reports and rejected the correct ones. This is a negative control for consistency.

[endpoints.py](endpoints.py) enumerated all $`256`$ four-request lists on the constant-colour table graph, checking $`1048576`$ original vertices and $`4096`$ sinks. At width two the full prints were serialized and parsed with three source-valid descriptions per route, including a cycle, loops and multiple components. The move tests cover bases, selected corruptions, and counter positions sampled on the longer tape and exhaustive on the shorter. The mesh tests cover entire base tiles, inlet and boundary probes. At width twelve all noninitial endpoints of four graphs were checked at their predicted three face vertices plus five exterior controls per graph. The labels are streamed through actual gate operations with counters for each pin, both outputs and fan-out. Large print lengths are counted. The tests sample the enlarged grid.

| Width and route | Tape | Tile bits | Depth | Ports | Maximum fan-out | Printed bits | Move tests | Grid points |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Two, bitonic | 316 | 1265 | 41 | 403272 | 4530 | 10159797 | 166 | 4353 |
| Two, odd-even | 292 | 1169 | 41 | 372622 | 4034 | 9374177 | 5015 | 4353 |
| Twelve, bitonic | 13758 | 55033 | 41 | 22093933 | 165110 | 675038677 | — | 392 |
| Twelve, odd-even | 12582 | 50329 | 41 | 19797641 | 150998 | 604955886 | — | 392 |

The four right totals on each streamed circuit were $`0,16,0,-8`$. The first input agrees in colour. The third has sinks and noninitial sources on the right cancelling exactly. In particular the signed sum does not identify which halves contain full faces on mixed instances.

## Replay

The paths below are relative to this directory or to the repository root as linked. Use the exact sibling revisions.

| Published input | Revision |
|---|---|
| [Program model](../../../../../../CONTROL.md) | `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd` |
| [Signed tile proof](../bit-simplex/geometry.md) and `tiles.py` | `64e8ee8daecb756571a0202b1e0dd341d5f2e679` |
| [Direct layout](../bit-shallow-labels/layout.md), `layout.py`, `check_layout.py` and `check_print.py` | `fc7fbee0eed0741af8fab4080cbd5aa20e458783` |
| [Print accounting](../bit-layout-size/size.md), `grid.py`, `routers.py` and `checks.py` with imports | `fb38b43bb3e34507fe11fd3ff4cc755fd9401aab` |
| [Expanded states](../bit-fixed-depth/expanded.md), `Prefix.lean`, `wider.py` and `check_wider.py` | `24897175d8980cc7ca1ac318926b33648a3f3801` |
| [Conditional sensitivity](../bit-short-address/entropy.md) | `cf2d545f05fef740e8fcf5f17d7c39a28f301749` |
| [Seam identity](../bit-linear-address/Seam.lean) and [threshold lower bound](../bit-linear-address/address.md) | `d9cb6bc3ea3080b2a1f37f9e57d8ce2dd75cc40b` |
| [Grouped tape](../bit-log-address/address.md), [marked gates](../bit-log-address/paths.md), `blocks.py`, `mesh.py` and `mixed.py` | `66b07aeeeb046d661b97873d3133ca75c583f252` |

```sh
cd programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-short-fields
python3 -B read_tests.py
python3 -B recoding.py
python3 -B endpoints.py
cd "$(git rev-parse --show-toplevel)"
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-short-fields
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Rectangle.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Heads.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
