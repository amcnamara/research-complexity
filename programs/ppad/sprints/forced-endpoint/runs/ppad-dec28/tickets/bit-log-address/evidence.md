# Evidence and next decision

GEOMETRY · 29 December 2026 UTC · Candidate for [alternative](../../../../../../OBLIGATIONS.md)

[Decision and upper bound](address.md) · [Verifier lower bound](paths.md) · [Information bound](sensitivity.md)

## Change in the claim

The tape now uses $`O(m\log^2 m/\log\log m)`$ address bits with a near-linear number of physical wires. It works for arbitrary two-pin names at a fixed depth including the geometric labelling. In particular all signs and literal projections survive, which implies the threshold guarantee on agreeing instances. The matching lower bound applies to a separately checked forward sort storing complete records, even with its exchange flags and a shared constant-depth verifier. The conditional projection bound also forces information into auxiliary bits with many possible single-input changes. It excludes the endpoint itself from the information charge.

The requested $`O(m\log m)`$ bound is open for general placements and for the signed threshold alone. The lower-bound controls have constant colour. Neither the path lemma nor a difficult-to-compute projection implies a lower bound for arbitrary separators. The next distinct decision is whether a certificate with only **partial** word fields can validate arbitrary repeated lookup at $`O(m\log m)`$ length, including the cost of every routing control, or whether the threshold can be achieved without certifying individual lookups. The discriminator for the first route is an exact test of all returns on the mixed family below. Checking only aggregate multiplicities of the two returned values would miss exchanged answers. A proof of the specified-placement bound and a matching all-input construction justify returning this restricted result now.

## Exposure and competing tests

I authored the six previous GEOMETRY results through [the linear-address decision](../bit-linear-address/address.md). This includes prior exposure to the signed grid, comparator trace, selected sensitivity argument and earlier parity bounds. Before fresh comparisons I predicted that composing signed tests for guessed simultaneous reads might suffice at the target length. The first attempted test used multiset fingerprints. Different multisets can have the same evaluation of the product of linear factors. For example at zero the multisets $`\{1,6\}`$ and $`\{2,3\}`$ agree even over the integers. A bounded probability of missing one error also gives no required control of a sum over exponentially many proposed terms. This defeats that justification, leaving exact signed formulas open.

I then recorded the grouped-layer prediction and the proposed full-word obstruction, followed by the tests using large fan-in gates, a single low-digit flip, the permuted output clock and entropy of a selected placement. The proof uses a joint record of forcing ports and the ability to change one connected component of a proposed witness. The claim for verification includes the conversion from a local change to many disjoint paths in a fixed enlarged graph, the adjacent-rank restriction, and the grouped tape with its wire budget. The final extension uses known sensitivity results to allow different relevant digits at different inputs. This is an author derivation and test record. Priority and independent review remain open.

## External comparison

* The broad discrete signed correspondence is prior. See Kontogiannis, Panageas, Pollatos and Yan, [arXiv:2609.23879v3, 26 October 2026, Section 4, Lemma 4.3 and equations (20)–(21)](https://arxiv.org/pdf/2609.23879v3#page=23) and the [discrete vertex orders in the proof of Lemma 4.5](https://arxiv.org/pdf/2609.23879v3#page=28). Their two orientations are opposite, reversed from our label convention, which a global transposition adjusts. The cited colouring circuit has polynomial size. The comparison here fixes literal slots, depth, total predecessor ports, supplied bits and the half test. The withdrawn analytic degree claim is excluded.
* The uniform sorter is external. [AKS, STOC 1983](https://doi.org/10.1145/800061.808726), [Seiferas, revised July 2007, Sections 1 and 7](https://urresearch.rochester.edu/fileDownloadForInstitutionalItem.action?itemFileId=3258&itemId=2353) and especially Holmgren and Rothblum, [CCC 2024, Definition 7 and Lemma 8](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=6) give the relevant network model and depth, with uniformity explicit in the latter ([TR23-113, Lemma 4.5](https://eccc.weizmann.ac.il/report/2023/113/download/#page=5)). The [binary selection theorem in Section 7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol300-ccc2024/LIPIcs.CCC.2024.11/LIPIcs.CCC.2024.11.pdf#page=16) allows logarithmic circuit depth, with $`O(n+q\log^3 n)`$ size for $q$ reads from $n$ bits. It does not bound the length of a prefix verifiable in constant depth. The bitonic schedules used in our tests follow [Batcher 1968](https://doi.org/10.1145/1468075.1468121).
* For a nearby obstruction, [ECCC TR26-331, revision 2, Appendix E, Proposition E.1](https://eccc.weizmann.ac.il/report/2026/331/revision/2/download/) prices binary selectors with key-only controls carrying independent data words through sorting. The accessible indexed text of that proposition was checked. Direct retrieval of the full revision was intermittent. Here the test uses a zero payload, changing keys, and a verifier with arbitrary shared AND and OR gates. Its cost is the supplied certificate length. [Wang, arXiv:2611.01157, Theorem 1.1](https://arxiv.org/pdf/2611.01157#page=2) measures comparison-head travel on a physical lattice. Neither comparison is a premise.
* The large-gate calculation uses the author manuscript [Rossman, 21 June 2017, Theorem 6.1](https://www.math.toronto.edu/rossman/criticality-circuits.pdf#page=6) and the [earlier selected predicate lemma](../bit-short-address/entropy.md#selecting-a-sensitive-predicate). Compare [Aaronson, Ingram and Kretschmer, v4, Theorem 42 and Lemma 43](https://arxiv.org/pdf/2111.10409v4#page=34) on restriction tails and sensitivity. The extension to high-sensitivity address bits uses [Huang, v2, 29 August 2019, Theorem 1.4](https://arxiv.org/pdf/1907.00847v2#page=3) and [Midrijanis, v2, 27 March 2004, Theorem 4](https://arxiv.org/pdf/quant-ph/0403168v2#page=3). Only the extension needs those last two theorems.
* On 29 December 2026 UTC I searched the local and programs semantic indexes and the offline academic graph for multiset equality, batch verification, permutation routing, sorting circuits and lower bounds, nondeterminism, sensitivity and signed projection. Historical semantic coverage flagged staleness. I checked published sibling bytes directly. The academic sources were S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and Crossref links of July 2026. A broad full-text retry hit the temporary storage limit. Title searches and citation queries succeeded. The table gives matching incoming and outgoing S2AG counts for the queried identifiers. Zero local links give no priority inference.

| Identifier | Incoming | Outgoing |
|---|---:|---:|
| AKS STOC DOI | 89 | 0 |
| Seiferas [Algorithmica DOI](https://doi.org/10.1007/s00453-007-9025-6) | 9 | 0 |
| Batcher DOI | 494 | 0 |
| Holmgren and Rothblum CCC DOI | 4 | 22 |
| Signed correspondence arXiv and arXiv DOI | 0 | 0 |
| Aaronson et al. arXiv and [CCC DOI](https://doi.org/10.4230/LIPIcs.CCC.2022.20) | 21 | 56 |
| Huang arXiv and arXiv DOI | 120 | 0 |
| Midrijanis arXiv and arXiv DOI | 36 | 0 |
| Wang arXiv and arXiv DOI | 0 | 37 |

The [Huang journal DOI](https://doi.org/10.4007/annals.2019.190.3.6) did not resolve locally. The Rossman manuscript had no title match. A separate published edition for Midrijanis and complete citation neighbourhoods for the recent reports remain unresolved here. Cached editions and filtered citation links give incomplete coverage.

## Reproducible checks

* [Cut.lean](Cut.lean) proves that the splice agrees with one side on each port support, preserves forced values and must connect the flipped digit to its report. [Switches.lean](Switches.lean) proves that transposing consecutive ranks unique in the input changes at most one decision of **any** sequence of comparisons. It allows either tie choice at each comparator, with other ranks repeated. The key-to-rank identification and the support of whole checkpoint words are hand arguments. At Lean 4.19.0, trust zero, `one_side`, `preserve`, `must_connect`, `meeting`, `coalesce` and `at_most_one` report `propext`, `Classical.choice` and `Quot.sound`.
* The parent `exact_prefix` and `erase` use `propext` and `Quot.sound`, and `extend` adds `Classical.choice`. The parent `circulation` uses no axioms. Its `square`, `strip`, `telescope` and `seam` use `propext` and `Quot.sound`. These were rerun. The asymptotics, entropy and path count, graph transfer and layout are hand proofs with the external premises above.
* [blocks.py](blocks.py) takes disjoint comparison layers and generates the rule circuits, both moves and the signed grid. The finite checks use a bitonic schedule with three layers per group. No implementation or practical constant estimate for the asymptotic AKS schedule is claimed. [banks.py](banks.py) independently runs the word swaps, checks every intermediate claimed bit and tests all $`4096`$ combinations of a four-bit table and four names. All passed, and each of $`432`$ single tape-bit corruptions on three assignments failed. The standalone validator used $`6209`$ ports including output at depth $`12`$. The adjacent-key test ran $`384`$ permutations and digit strings with four active rows, sixteen names and repeated dummies. Exactly four of $`240`$ controls and $`25`$ of $`160`$ checkpoint words varied for each permutation. Each word used at most one low digit. The validator used $`91681`$ ports at depth $`12`$.
* [clock_test.py](clock_test.py) checked every mutual tail in $`6144`$ four-row graphs, moving one clock position past the data to fit this small size. The census covers $`805306368`$ vertices and $`5568`$ graphs with repeated names. At $`p=8,16,32`$ there were $`992`$ single-slot flips. Each changed exactly the row and permuted report at the sink. Larger tests checked the four edges and terminal condition without enumerating the full graph. Adaptive one-bit lookups used $`3,6,11`$ relevant inputs with maximum sensitivities $`2,3,4`$.
* [mesh.py](mesh.py) serialized and parsed the entire print for two, three and four instances at the first three widths below. The move tests cover all bases and all legal counter positions for the first two widths, sampled cuts for the third, and selected corruptions. They compare forward and backward flags and whole proposals. The mesh tests cover the inlet, entire base tiles, adjacent seam vertices and exterior controls. They include loops, a cycle, disconnected components and mixed colours. The enlarged meshes are not enumerated.

| $m$ | Tape | Address | Depth | Physical ports with outputs | Printed bits | Move tests | Grid points |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 | 279 | 1117 | 41 | 369565 | 9258955 | 1692 | 1746 |
| 2 | 284 | 1137 | 41 | 375411 | 9410139 | 4879 | 4353 |
| 3 | 1169 | 4677 | 41 | 1680618 | 45829161 | 288 | 10428 |
| 12 | 13758 | 55033 | 41 | 22290541 | 680456661 | — | 312 |

### Simultaneous stress test

[mixed.py](mixed.py) streams the same gate generator on bit planes of different descriptions for the last row. Its print length is counted. For a power of two $`p\ge4`$ take $`m=3p`$. On the leading three bits write $`S=(g(z),1,z)`$ and $`P=(h(z),0,z)`$, with $`h(0)=0`$. Other positions below $p$ write zero. A bank at $`p,\ldots,2p-1`$ writes $z$ forward and alternates zero and $z$ backward. At $`2p+i`$ the forward map XORs positions $`p+\pi(i)`$ and $`p+1`$, while the backward map writes zero. Thus all second requests collide and every first request in this batch goes to a different bank cell.

For each $z$ there is one mutual tail. The backward proposal fixes its first two bits to $`h(z),0`$, its bank to the alternating pattern and its final block to zero. Conversely the forward update preserves $z$ so these are indeed the tails. The $`z=0`$ tail is zero. The detached tail and the two heads give three genuine endpoints. The $`p!`$ permutations require different forward swap words because the sorted order of the unique query records for the bank determines their permutation. At $`p=4`$ one length-only circuit tested all $`24`$ choices, cycling through six orientation and colour patterns. The graph comparison checks all $`98304`$ original vertices. The grid test checks the three vertices of each predicted full triangle and four exterior positions per graph. The right totals $`-1,0,1,2`$ occurred $`4,8,8,4`$ times respectively. At $`p=8`$ the first bank alone gave $`40320`$ distinct $`672`$-flag words. This larger control tests the schedule alone.

### Published dependencies and replay

Use the sibling directories at the exact revisions below. The tests require only Python's standard library, the pinned Lean toolchain and the repository math checker.

| Input | Revision |
|---|---|
| [Model](../../../../../../CONTROL.md) | `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd` |
| [Tiles](../bit-simplex/geometry.md) and `tiles.py` | `64e8ee8daecb756571a0202b1e0dd341d5f2e679` |
| [Literal slots](../bit-shallow-labels/layout.md), `layout.py`, `check_layout.py` and `check_print.py` | `fc7fbee0eed0741af8fab4080cbd5aa20e458783` |
| [Wire layout](../bit-layout-size/size.md), `grid.py`, `routers.py` and `checks.py` with imports | `fb38b43bb3e34507fe11fd3ff4cc755fd9401aab` |
| [Expanded states](../bit-fixed-depth/expanded.md), `Prefix.lean`, `wider.py` and `check_wider.py` | `24897175d8980cc7ca1ac318926b33648a3f3801` |
| [Selected predicates](../bit-short-address/entropy.md) | `cf2d545f05fef740e8fcf5f17d7c39a28f301749` |
| [Clock census](../bit-bad-seeds/check_cube.py) | `bc7001e4d538ad971160ce8515ce900324c2311b` |
| [Lower bound](../bit-linear-address/address.md) and `Seam.lean` | `d9cb6bc3ea3080b2a1f37f9e57d8ce2dd75cc40b` |

```sh
cd programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-log-address
python3 -B banks.py
python3 -B mesh.py
python3 -B mixed.py
python3 -B clock_test.py
cd "$(git rev-parse --show-toplevel)"
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-log-address
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Cut.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/Switches.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/../bit-fixed-depth/Prefix.lean")
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$d/../bit-linear-address/Seam.lean")
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```
