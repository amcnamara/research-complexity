# Scope, comparisons and checks

## Exposure and decision

This continues the author's earlier work on the map split, private wiring, interactive checkpoints and [shared crossings](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/decision.md). It is an investigation, with no claim of blind review. The initial prediction was that legal queries leave verifiable transcripts and that a late loss of prefix mass might constrain changed checkpoint rules. A competing explanation was that the high cost came entirely from the old opening field. Subsequent predictions before the relevant tests concerned changing the path length, hiding an array until the end, accepting a list of guesses, attaching reversed child graphs at sources, the relative parity test and compressing the counter to linear width. The example with one visible answer pin survives all of them.

The counterexample to preset positions and the two circuit equivalences justify returning the result for review. The first unproved transfer is from a separator with no extra output requirements to a protocol achieving the target crossing cost with polynomial **total** local work. A redesigned circuit may omit every position. No lower bound from the array applies directly to its output.

## Closest comparisons

* The [one-edge example](https://github.com/amcnamara/research-complexity/blob/a88b85e1895c63454c88bb560c146370e79d0ade/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-shared-crossings/opening.md) used an arbitrary continuation of the successor map after the true path. The new [delayed path](paths.md) makes true last positions expensive without prescribing the first message. The [linear-width construction](menus.md) tests the number of distinct index lists in the ordinary model.
* [Bennett, 1989, Theorem 1, recursive procedure](https://mathweb.ucsd.edu/~sbuss/CourseWeb/Math268_2013W/Bennett_Tradeoffs.pdf#page=4) supplies reversible simulation. The additional moving interval, copy rows and list extraction are proved here. [Liao, Sotiraki and Zampetakis, `3.2, Definition 3.9 and Lemma 3.10](https://arxiv.org/pdf/2612.13413v1#page=11) describe local validity in Local-EOL. For the two-name method we used the pinned [map transfer](https://github.com/amcnamara/research-complexity/blob/ac81f0bd320c741d73f37078f42ad467de25d822/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-map-cost/transfer.md) and checked the required rules directly. Its attribution to Lee, Lemmas 3.1, 3.3, 3.4 and Theorem 4.1, is indirect here. The [cited Zenodo file](https://zenodo.org/records/25293698/files/Main.pdf#page=9) was unavailable for independent inspection.
* [Beigi, Etesami and Gohari, Lemma 4](https://arxiv.org/pdf/1408.0499#page=5) state a direct product theorem attributed to Goldreich, Nisan and Wigderson. We give an elementary prefix argument for the inverse-polynomial success regime with a linear number of samples, arbitrary input distributions and a polynomial list. The proof keeps every query on its specified domain.
* [Buss and Johnson, Theorem 6.1](https://mathweb.ucsd.edu/~sbuss/ResearchWeb/NPSearch/NPSearch.pdf#page=31) cover the ordinary Turing reduction. [Hajiaghayi, Theorem 1, `4, Algorithm 1 and Lemmas 4–5](https://hexagonmath.org/pdf/2612.06984#page=6) handle consistent internal search queries. Compare [the earlier exact-history argument](https://github.com/amcnamara/research-complexity/blob/24cf9a1ede039aa24c772ec8edbef9878ee994f7/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-consistent-histories/histories.md). The present [attachment proof](calls.md#one-print-from-adaptive-calls) needs only ordinary adaptive calls returning forced bits. The change is to retain a bijection with the full histories through locality two and distinguish the two promises.
* [Harsha et al., Theorem 3.16 and Lemma 3.18](https://www.tcs.tifr.res.in/~prahladh/papers/HIKNV/HIKNV2007.pdf#page=14) use a sparse oracle to separate simultaneous achievement of communication and time bounds. Here only a particular kind of intermediate information is ruled out. [Cai](https://www.sciencedirect.com/science/article/pii/0022000089900330), [Aaronson, Ingram and Kretschmer, Lemma 35](https://arxiv.org/pdf/2111.10409#page=28), and [Håstad, Corollary 3.2](https://people.kth.se/~johanh/paritycorr.pdf#page=4) provide the relevant parity, expansion and correlation comparisons. [The oracle argument](oracle.md) uses simultaneous correctness on many prescribed rows to include nonuniform advice. The correlation theorem is an external premise of that argument alone.

**Priority remains open.** Local lexical and vector searches by communication, local cost, position, count, history and endpoint led back to the earlier checkpoint, opening, trace and certificate comparisons. The local history shard reported staleness. We used pinned proof files for the relevant arguments. The academic graph reported S2AG CS v2 dated 2026-11-10, citing years from 2020, abstracts from 2018, arXiv snapshot 316 with metadata through 2026-12-25 and Crossref links through July 2026. Reference and citation checks included the preprint and DOI records for [the help-bits article](https://doi.org/10.1007/s00037-016-0135-x) and [the oracle expansion](https://doi.org/10.4230/LIPIcs.CCC.2022.20), the conference and journal IDs for Cai, the Bennett, Buss–Johnson and Håstad DOIs, the Local-EOL preprint and the Lee record. Several older reference lists were empty, and the journal record for Cai and Zenodo record for Lee did not resolve locally. The [Hajiaghayi preprint index](https://aixiv.online/abs/2612.09935) points to Hexagon. Its Hexagon number belongs to a different paper on arXiv. Neither those indexes nor the web checks establish priority.

## Reproduction

Run from the repository root with Python 3 and the pinned Lean 4.19.0 toolchain.

```sh
set -e
work="$PWD/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-efficient-cut"
(cd lean && for name in Delay Lists Scan; do
    "$HOME/.elan/bin/lean" -j 2 -t 0 -DwarningAsError=true --root="$work" "$work/$name.lean"
done)
for name in controls scan rows; do python3 -B "$work/$name.py"; done
node graph/github_math.cjs "$work"/*.md
node --test graph/test_markdown_math.cjs
```

| Evidence | Scope |
| --- | --- |
| [Delay.lean](Delay.lean) | Cutting a permutation, extending both maps by copies, restoring the triple, late quotient and interior access alternatives. |
| [Lists.lean](Lists.lean) | Successive prefix counts and the prediction advantage after multiplying by the denominators. |
| [Scan.lean](Scan.lean) | For arbitrary wait parameters and positive widths, both scan directions preserve legal suffix states and invert each other when enabled. Absence of an incoming move requires the unique start, absence of an outgoing move requires the last pulse. |
| [controls.py](controls.py) | 54,720 small macro state checks including invalid encodings, 30,024 index tests, one and 81 complete histories for unique and agreement examples, 1,022 sign-product identities. |
| [scan.py](scan.py) | 7,728 assignments of data and flags at proposed heads, 508 wait masks over two through eight cells, 434,340 legal scan states, exact visit lengths and disjoint windows. |
| [rows.py](rows.py) | Four two-copy patterns for each of two colours on a three-bit permutation including a separate cycle. Checked 632 intended edges over the eight width-1,414 prints and 1,809,920 single-bit perturbations in the two directions. The builder identifies coincident input names by restricting the truth table. |

All Lean axiom reports used at most `propext`, `Classical.choice` and `Quot.sound`. The guard needed none. The scan formalization works after unique local flags have been compressed away. The Python tests cover finite examples. The row test uses zero-based names internally, omits serialization and does not exhaust the large output cube. The all-component trace argument, full width and gate counts, continuation bound, nonuniform selection, query compression and relative separation remain hand arguments.
