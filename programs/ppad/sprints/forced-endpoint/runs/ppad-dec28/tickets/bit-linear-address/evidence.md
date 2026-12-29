# Evidence for the linear-address decision

[Decision and proof](address.md) · [Observation bound](budget.md) · [Depth and exact geometric control](tight.md)

## Which results are new here?

The claim for review is the superlinear lower bound for fixed depth and near-linear wires, including the signed threshold relaxation, and the separate fixed-colour obstruction for a supplied projected face. The depth control gives a matching leading growth rate at linear address length on the test family. The general positive construction at that depth is open.

I authored the five earlier GEOMETRY constructions through [the short-address comparison](../bit-short-address/address.md). That includes prior exposure to the discrete signed construction, fixed-depth routing obstruction, trace upper bound and IMP subcube method. My first recorded prediction concerned unrelated simultaneous names and a possible cost of specifying matchings. The test that succeeded fixes a parity table and varies all digits of the names. I recorded that prediction before trying this specialization, and predicted a stronger colour test before comparing the other published clock constructions. Those constructions already supply the needed colour. The new application charges seam contributions or successful address strings on the resulting cube. I recorded the aggregate, adaptive, fixed-payload and depth tests before checking the respective extensions. The checks below are author checks. Independent verification and priority remain open.

### External comparisons

* Kontogiannis, Panageas, Pollatos and Yan, [arXiv:2609.23879v3, 26 October 2026, Section 4](https://arxiv.org/pdf/2609.23879v3#page=19), especially [Lemma 4.3 and equations (20)–(21)](https://arxiv.org/pdf/2609.23879v3#page=23), already give the broad signed correspondence on a planar mesh. In the displayed discrete order of colours their [two vertex matrices](https://arxiv.org/pdf/2609.23879v3#page=28) give opposite orientations to sinks and noncanonical sources, reversed from the convention here. A global transposition of two labels reverses both. Their colouring circuit is polynomial size. Our lower bound simultaneously fixes the dependence on printed bits, depth, wire budget and address width. Only the discrete comparison from this external preprint is used. The withdrawn analytic degree claim is excluded.
* IMP, [SODA 2012, Theorem 1.3 and Section 2](https://cseweb.ucsd.edu/~paturi/myPapers/pubs/ImpagliazzoMatthewsPaturi_2012_soda.pdf#page=3), [arXiv:1107.3127v1](https://arxiv.org/pdf/1107.3127v1#page=14), is the published external dependency. See [the precise use](budget.md#external-result-and-circuit-convention). Parity correlation and their small-block example are prior. The statement was checked in both texts. We have not independently proved the theorem. The [SODA DOI](https://doi.org/10.1137/1.9781611973099.77) and the preprint have different coverage in the local index.
* Searches on 29 December 2026 UTC used the local, programs, papers and combined semantic collections for batch indexing, verification, simultaneous reads, parity, locality, signed projection and small-depth circuits. The local historical index flagged staleness. I checked the published sibling sources directly. The academic snapshot includes S2AG CS v2 of 10 November 2026, arXiv 316 with updates through 25 December, and July 2026 Crossref links. The IMP preprint and arXiv DOI each resolved to 24 incoming S2AG links, one incoming mined Crossref link and no local outgoing links. The SODA DOI did not resolve there. The signed preprint and arXiv DOI gave no citation neighbourhood. Title and external searches also covered limited nondeterminism, small-depth parity and threshold sums. The [Håstad paper](https://doi.org/10.1137/120897432) had 47 incoming S2AG links and no outgoing ones in that snapshot. Its estimates are not a premise here. The main comparisons use the primary texts above. Filtered citation graphs, incomplete published editions and the search terms leave priority unresolved.

### Published inputs for replay

Use the paths in these links at the exact revisions shown. No private records are needed.

| Input | Revision |
|---|---|
| [Program definitions](../../../../../../CONTROL.md) | `0f325eaa7ad7e8675514cfd78627ced9a66aa3bd` |
| [Signed tiles](../bit-simplex/geometry.md), [table](../bit-simplex/tiles.py) | `64e8ee8daecb756571a0202b1e0dd341d5f2e679` |
| [Slot convention](../bit-shallow-labels/layout.md), [gates](../bit-shallow-labels/layout.py), [rows](../bit-shallow-labels/check_layout.py), [serialization](../bit-shallow-labels/check_print.py) | `fc7fbee0eed0741af8fab4080cbd5aa20e458783` |
| [Print cost](../bit-layout-size/size.md), [grid](../bit-layout-size/grid.py), [routers](../bit-layout-size/routers.py) | `fb38b43bb3e34507fe11fd3ff4cc755fd9401aab` |
| [Trace construction](../bit-fixed-depth/expanded.md), [arithmetic](../bit-fixed-depth/wider.py), [prefix lemma](../bit-fixed-depth/Prefix.lean) | `24897175d8980cc7ca1ac318926b33648a3f3801` |
| [Prior obstruction](../bit-short-address/address.md), [arbitrary pin map in the probe](../bit-short-address/Probe.lean) | `cf2d545f05fef740e8fcf5f17d7c39a28f301749` |
| [Relative boundary](../bit-relative-boundary/decision.md) | `e71d3d57dbaef663bfa9eed7e290b913542a1a67` |
| [Parity path](../bit-free-completion/wiring.md) | `f9c7593b67faacd18dd9c38bc887abf8d06cfa9c` |
| [Running XOR](../bit-merged-terms/result.md) | `77d71c52ed51a82868366351b5d57d7dd562aa7a` |
| [Three-answer clock](../bit-bad-seeds/cube.md), [printer](../bit-bad-seeds/check_cube.py) | `bc7001e4d538ad971160ce8515ce900324c2311b` |

## Formal and finite checks

[Budget.lean](Budget.lean) proves the adaptive signed inequality assuming the conjunction bounds. [Seam.lean](Seam.lean) proves the full triangular cancellation identity with the prescribed base and hypotenuse. At Lean 4.19.0 with trust zero the latter's `circulation` requires no axioms and `square`, `strip`, `telescope` and `seam` use `propext` and `Quot.sound`. The [budget note](budget.md#verification-and-comparison) records its axioms. The earlier probe formalization quantifies over any map of indices, so its edge calculation also covers repeated names. The parent prefix lemma works with any tape rules depending only on earlier positions. The instantiations, clock variants, circuit conversion, printed costs, signed tile transfer and asymptotics remain hand arguments or external results. No blanket formal verification is claimed.

[checks.py](checks.py) serializes and parses the two-pin rows, including the table order conversion. Bit planes check the entire reciprocal relation for small instances.

* For the two pure clock settings it checks 200 graphs on a total of 70,287,360 vertices with 400 genuine answers. Four larger widths give 2,640 single-digit reprints and 11,800 tail checks on paths and corruptions. These larger tail checks are sampled.
* For the two-step fixed-colour family it checks all 2,048 width-eight graphs, 524,288 vertices, including eight cases with every varying name identical. Each of the 64 targets occurs 32 times. It checks the projected sign and half on every endpoint tile.
* For right triangles of side one through five it tries all 59,809 fillings with free seam interiors. Of these 52,547 have both signs. The seam agrees with the signed total, ranging from minus one to two. On twelve complete parent meshes it compares every one of 3,145,728 faces with the graph, then checks the right sum again via the seam. Six meshes are mixed. Other controls add reciprocal loops or disjoint two-cycles.

[compressed.py](compressed.py) emits the actual fixed template on the clock families. [control_test.py](control_test.py) tests both parity polarities and root connectives on 24,552 small block cases. Larger blocks of 243 to 513 digits use 1,657 additional vectors to check the shared lists, depth and wire accounting. At radix eight and 512 digits it counts 2,359,936 predecessor ports and depth five including negations. These substantial constants are included in the cost.

For each row below the test serializes and parses one full circuit print and compares the circuit on the stated cases. A move check tests both proposals and both flags at the given address. The 108 small cases exhaust every original graph vertex and test all single-bit corruptions of the legal expanded states. The width-64 cases sample corruptions and reuse the same six descriptions at two tape lengths. Mesh checks cover the complete expanded endpoint tiles, inlet, selected turns and exterior points. They do not enumerate the enlarged mesh.

| $m$ | $Q$ | $`\ell`$ | Cases | Move checks | Mesh points | Depth with NOT | Ports including outputs | Printed bits |
|---|---|---|---|---|---|---|---|---|
| 12 | 2 | 18 | 12 | 1,153 | 12,336 | 38 | 8,948 | 150,465 |
| 15 | 3 | 23 | 48 | 6,936 | 50,112 | 38 | 10,226 | 189,037 |
| 16 | 2 | 22 | 48 | 5,636 | 49,344 | 38 | 10,112 | 187,129 |
| 64 | 45 | 156 | 6 | 2,320 | 10,296 | 39 | 50,390 | 1,117,901 |
| 64 | 30 | 126 | 6 | 1,600 | 8,856 | 38 | 42,273 | 947,014 |

The following commands use the standard library and the pinned Lean toolchain from the repository root.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-linear-address
python3 -B "$d/checks.py"
python3 -B "$d/control_test.py"
(cd lean && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../$`d/Budget.lean" && ~/.elan/bin/lean --trust=0 -DwarningAsError=true "../`$d/Seam.lean")
node graph/github_math.cjs "$d"/*.md
```
