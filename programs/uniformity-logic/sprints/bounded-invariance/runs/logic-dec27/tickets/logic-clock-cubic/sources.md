# Inputs, comparison and priority

CLOCK · [spectrum](spectrum.md) · [inspection](inspection.md) · 27 December 2026 UTC

## Pinned inputs

| Revision | Role and boundary |
|---|---|
| `f7531c6fe49f247d65cfa2838e578a4c18265f39` | [CLOCK connected squares](../logic-clock-connected/squares.md), [coordinate proof](../logic-clock-connected/Grid.lean) and [fixed sentence](../logic-clock-connected/inspection.md). Actual missing steps force one square per component. Its free tips, leaves and paths use variable degree. |
| `6bccf8a91ff0ad0fd379e548d16a485af53ca1d9` | [SYMMETRY diamonds](../logic-symmetry-regular/diamonds.md), [physical reader](../logic-symmetry-regular/cubic.py) and [inclusive comparison](../logic-symmetry-regular/result.md). The general decoder allows two total permutations with inverse walks. The specific modular square rule can join squares through cuts. A single connected witness sufficed for the earlier through-bound implication. |
| `65c92b2356fd6c203e4bb7815879cd642ee42c06` | [SYMMETRY signs, digits and histories](../logic-symmetry-degree/squares.md), [closed rows](../logic-symmetry-degree/ClosedRows.lean) and [coverage](../logic-symmetry-degree/Cells.lean). The new assembly uses the absence of a closed row-sum run. |
| `1c40eff9c4cafd828760b547b0fee358d5b69715` | [SYNTH timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) with simultaneous relays and paid writing. The count concerns a test with an effective time bound. |

I checked the reused files against these revisions and the published main branch. The new argument concerns the two permutation actions, recovery of partial moves, preservation of components and composition at a prescribed size. Earlier reviews of individual ingredients give no independent verdict on that argument.

## External comparisons

* [Margolus, Physics-like models of computation, Section 6 and Fig. 3](https://fab.cba.mit.edu/classes/862.16/notes/computation/Margolus-1984.pdf#page=5) uses offset two-by-two blocks in alternating updates. The partitions themselves are established. Here both are present on a finite rectangle at the same time, clipped to one, two or four points. The [static decoding](blocks.md) enforces that every distinct joined neighbor contributes a logical edge even on an arbitrary candidate graph.
* [Oum, Perfect Matchings in Claw-Free Cubic Graphs, p. 3](https://mathsci.kaist.ac.kr/~sangil/pdf/2009claw.pdf#page=3) describes strings of diamonds in place of edges. The pinned cubic decoder supplies the much more specific first-point and counting properties used here. No claw-free or bridge-free hypothesis is placed on graphs in this question.
* [Dawar and Kopczyński, v4, Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/1609.01789v4#page=4) convert partial-injection spectra into spectra of maximum degree three with an affine size change. They allow auxiliary unary relations and full first-order logic. [Kopczyński, Theorems 2.1 and 3.2](https://arxiv.org/pdf/1912.09797#page=4) gives a connected grid criterion with directions and unary fields. Neither comparison directly implements a marked two-variable sentence at exact degree three with half the singleton interpretations on one graph.
* [Kopczyński and Tan, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) gives semilinearity for ordinary two-variable counting spectra. Here the interpretation of the marked vertex varies over a single common graph and the comparison is external. [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) studies finite satisfiability with percentage quantifiers that can occur repeatedly. This leaves the cost at a specified size with the present vocabulary to be established separately.
* The row input draws on [Kari, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) for floor differences and [Siefken, v2, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4) for the multiplier and summation argument. Their use in the current row rules is inherited.
* [Chen, Müller and Yokoyama, v1, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) recalls the exact blank halting comparison. Their [proof of Proposition 7.7](https://arxiv.org/pdf/2211.06121v1#page=23) uses exact times in general first-order spectra. Our [fixed-sentence implication](inspection.md#prescribed-size) works with no effective exponent and the entire graph restriction. [Chen and Flum, Definitions 5–6, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) is the external identification for the inclusive question.

## Search coverage

I compared the shared program and historical indexes, the underlying local proofs, academic title and full-text matches, web searches and primary statements. Terms included cubic spectra, two-variable counting, percentage quantifiers, restricted grids, partial injections and permutations, shifted block partitions, strings of diamonds and parameterized halting. Some results on cubic spectra concerned eigenvalues. Some historical and DOI vectors were stale and fell back to lexical search. The local snapshot reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December, and July 2026 Crossref links.

Local reference and citing queries used both directions with samples from long lists.

| Topic | Preprint and publication seeds |
|---|---|
| Blocks, diamonds | `10.1016/0167-2789(84)90252-5`, `0906.2261`, `10.37236/549` |
| Grids and degree | `1912.09797`, `10.3233/FI-2020-1966`, `1609.01789`, `10.23638/LMCS-13(4:6)2017` |
| Two variables and counts | `1304.0829`, `10.1137/130943625`, `2106.15250`, `10.4230/LIPIcs.FSTTCS.2021.36` |
| Row rules | `1410.1572`, `10.1017/etds.2015.118`, `10.1016/0012-365X(95)00120-L` |
| Exact and inclusive clocks | `2211.06121`, `10.1017/jsl.2024.44`, `10.1007/978-3-642-14162-1_27` |

The percentage and Siefken publisher identifiers gave no local match. Some graph and block lists had no indexed references even where citations appeared. The exact halting preprint and journal queries gave different counts. The locators above refer to the linked versions. Priority is open.
