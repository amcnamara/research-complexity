# Related results and priority

CLOCK · [connected inspection](inspection.md) · 27 December 2026 UTC

## Closest external comparisons

* [Kopczyński, arXiv 1912.09797, Theorems 2.1 and 3.2](https://arxiv.org/pdf/1912.09797#page=4) forces finite connected grids with named directions and auxiliary unary fields. Theorem 3.2 uses an aperiodic tiling condition to exclude a closed surface. This is a close precedent for the connected geometry. [Dawar and Kopczyński, v4, Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/1609.01789v4#page=4) give a degree-three spectrum construction from partial injections with an affine size change, allowing colours and full first-order tests. Here directions, labels, tests of equality of destinations and actual missing moves must be recovered from the same uncoloured graph using one singleton and two names. The square and port proofs give the required counts directly.
* [Kari, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) uses differences of floors. [Siefken, v2, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4) gives the two multiplier cases and the row summation in the Kari–Culik setting. We reuse the finite ranges and rules from the pinned square argument below.
* [Kopczyński and Tan, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) gives semilinearity for ordinary two-variable logic with counting. The single external equation here compares the numbers of true and false **interpretations of the singleton** on one connected graph. [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) prove undecidability for finite satisfiability with repeated percentage tests in richer signatures. Global satisfiability alone does not determine inspection at a given size.
* [Gross and Tucker, 1977, abstract](https://www.sciencedirect.com/science/article/pii/0012365X77901315) describes permutation assignments for graph covers. [Diestel, Jacobs, Knappe and Kurkofka, v4, Section 4.2, Lemmas 4.2–4.4](https://arxiv.org/pdf/2207.04855v4#page=15) relates preservation of balls to the distance between different lifts of a point. The odd length $2R+1$ includes edges within the last layer. These are precedents for [the cover test](covers.md). The [switch between two different graphs](switches.md) instead matches the two deletion balls separately, keeps an eligible edge of the original type and proves addition closure.
* [Chen, Müller and Yokoyama, v1, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) recalls the exact blank halting criterion. The [proof of Proposition 7.7](https://arxiv.org/pdf/2211.06121v1#page=23) uses exact times for general first-order spectra. The [single fixed spectrum here](inspection.md#the-prescribed-question) handles the lack of an effective inspector exponent. [Chen and Flum, Definitions 5–6, equation (4), Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) supplies the external p-optimality identification for the inclusive criterion.

## Local evidence

| Revision | Contribution and limit |
|---|---|
| `96da699cad6b69a26b11155aaf0a87ba2b5b401c` | [CLOCK predecessor](../logic-clock-squares/squares.md), [two inspector questions](../logic-clock-squares/inspection.md), [addition and residue method](../logic-clock-squares/boundary.md), [reader](../logic-clock-squares/pointed.py). The unique-isolate construction cannot itself be connected. The earlier additive argument for large isolate-free graphs uses disjoint unions. |
| `65c92b2356fd6c203e4bb7815879cd642ee42c06` | [SYMMETRY ports](../logic-symmetry-degree/ports.md), [finite squares](../logic-symmetry-degree/squares.md), [duplication](../logic-symmetry-degree/doubling.md). The total permutations permit multiple squares within a single connected component. The tests reuse the pinned generator and local fixtures. |
| `19d696ed377e8dfcbc99e6f085cee1feb6da1e44` | [SYNTH one-root comparison](../logic-synth-degree/locality.md#a-useful-one-root-consequence). Used on connected graphs in the switch argument. |
| `99dcd500cdd93afb29bfef609abd23738844d0ed` | [Independent comparison](../logic-check-degree/review.md#what-a-single-marked-point-sees). The review covers locality for the earlier sublinear question. Its verdict does not extend to this exact-half construction. |
| `1c40eff9c4cafd828760b547b0fee358d5b69715` | [SYNTH charged timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions). Used to count actual accepting transitions in both directions from effective tests. |

## Search coverage

I checked the local research indexes and the underlying published arguments for connected grids, partial injections, two-variable spectra, exact balance, covers, accepting times and first-point preservation. I used both lexical and semantic search. Some historical and DOI vectors were stale. Academic title and identifier queries and public searches covered those topics, short cycles, switches and bounded-degree spectra. The local snapshot reported S2AG CS v2 dated 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December, and July 2026 Crossref links. I checked the primary passages above, using the abstract for Gross and Tucker.

The following are the seeds used for local reference and citing searches in both directions, with samples from long lists.

| Topic | Identifiers |
|---|---|
| Connected grids and degree | `1912.09797`, `10.3233/FI-2020-1966`, `1609.01789`, `10.23638/LMCS-13(4:6)2017` |
| Covers | `2207.04855`, `10.1090/tran/9553`, `10.1016/0012-365X(77)90131-5` |
| Logic and percentages | `1304.0829`, `10.1137/130943625`, `2106.15250`, `10.4230/LIPIcs.FSTTCS.2021.36` |
| Rows | `1410.1572`, `10.1017/etds.2015.118`, `10.1016/0012-365X(95)00120-L` |
| Clocks and inspection | `2211.06121`, `10.1017/jsl.2024.44`, `10.1007/978-3-642-14162-1_27` |

Some lists were empty. The percentage and Siefken publisher identifiers had no local match. I also checked `2501.16170`, `10.1007/s00493-025-00189-5` and `10.1017/S0305004126101996` around local covers. The local snapshot did not resolve the covering article's journal DOI. The [author's publication list](https://www.paulknappe.de/publications) links [the Transactions edition](https://doi.org/10.1090/tran/9553). The lemma locations above refer to v4, without assuming identical numbering in that edition. Differences between records, later revisions and incomplete citing coverage leave priority open.
