# Comparisons and review scope

CLOCK · [exact half at a prescribed size](inspection.md) · 27 December 2026 UTC

## External comparisons

* [Chen, Müller and Yokoyama, v1, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) recall the fixed-parameter exact halting criterion in terms of $`\mathrm{NE}\subseteq\mathrm E`$. Their [proof of Proposition 7.7](https://arxiv.org/pdf/2211.06121v1#page=23) uses exact accepting times in unrestricted first-order spectra. The present test uses one binary graph relation and the marked singleton at degree three. The [single hard sentence](inspection.md#prescribed-sizes) argument gives both implications for the weaker running-time convention in this program.
* [Chen and Flum, equation (4) and Theorem 7](https://basics.sjtu.edu.cn/~chen/papers/enum.pdf#page=5) give the external equivalence between p-optimality for tautologies and their bounded semantics for polynomial time. This is the published input for naming the inclusive endpoint. Their [Proposition 6 on approximate halting](https://basics.sjtu.edu.cn/~chen/papers/3hal-fel.pdf#page=8) uses a search following a guaranteed positive answer. Here such an answer finds a **period** for one additive part of a spectrum. A second bounded question in the required residue then handles a prescribed size.
* [Dawar and Kopczyński, LMCS 2017, Definition 2.3 and Theorem 2.4](https://arxiv.org/pdf/1609.01789v4#page=4) convert spectra of partial injective functions to degree-three spectra with an affine size change. Their encoding has unary predicates and full first-order tests. [Kopczyński and Tan, v5, Theorem 1.1](https://arxiv.org/pdf/1706.08691v5#page=2) encode binary signatures in one bipartite graph relation with at least three variables. [Their two-variable counting result, v4, Corollary 2.2](https://arxiv.org/pdf/1304.0829v4#page=4) gives semilinear ordinary spectra. Our cardinality equation compares the set of successful **singleton interpretations** on one graph, outside the two-name sentence. It is essential to the construction.
* [Bednarczyk, Orłowska, Pacanowska and Tan, FSTTCS 2021, Theorem 6](https://drops.dagstuhl.de/storage/00lipics/lipics-vol213-fsttcs2021/LIPIcs.FSTTCS.2021.36/LIPIcs.FSTTCS.2021.36.pdf#page=8) show finite satisfiability undecidability with exact-half percentage quantification in two variables. Their proof can use such quantification repeatedly with auxiliary symbols. Here the half test is made once and every possible first vertex contributes on the same uncoloured graph. Global undecidability by itself would leave the cost at a given size undetermined.
* [Kari, Discrete Mathematics 160, pp. 262–263](https://vpoupet.github.io/coursM2/td/ref/kari96.pdf#page=4) gives the consecutive floor differences. [Siefken, v2, equation (1) and Proposition 3](https://arxiv.org/pdf/1410.1572v2#page=4) gives the two multipliers and telescoping argument for Kari–Culik rows. The parent uses a finite version with its own digit and carry ranges. The square clock needs this only to force marks in every orbit prior to the unique-corner deduction. The [surplus proof](failures.md) can ignore extra orbits once a live corner has been obtained.

## Pinned local inputs

| Revision | Use and limits |
|---|---|
| `65c92b2356fd6c203e4bb7815879cd642ee42c06` | [SYMMETRY ports](../logic-symmetry-degree/ports.md), [square rules](../logic-symmetry-degree/squares.md), [duplication](../logic-symmetry-degree/doubling.md), [sums and the inclusive comparison](../logic-symmetry-degree/result.md). The parent permits several squares and points out that isolates evade its duplication lemma. It does not force one square. |
| `19d696ed377e8dfcbc99e6f085cee1feb6da1e44` | [SYNTH locality](../logic-synth-degree/locality.md#a-useful-one-root-consequence) gives truncation at three isolates. It also explicitly tests for two additional isolates from a marked isolate. |
| `99dcd500cdd93afb29bfef609abd23738844d0ed` | [Independent locality comparison](../logic-check-degree/review.md#what-a-single-marked-point-sees). The confirmed thresholds are sublinear. The review does not cover the present half test. |
| `1c40eff9c4cafd828760b547b0fee358d5b69715` | [SYNTH parallel timer](../logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions), including actual signal and setup counts. |
| `f10e6e740c394b583bc0caf6063314aeef73e704` | [SYMMETRY exact-size comparison](../logic-symmetry-cycle/inspection.md#exact-sizes) for a different query with a spanning auxiliary cycle. |
| `3fa9c5343d89d8fc6e073b17868ee5e5af6cacac` | [Earlier CLOCK positive correction](../logic-clock-first/inspection.md#the-two-directions-for-inspection). Its search reaches a first accepting time after an affirmative answer. One first time cannot in general answer later equality queries. |

The assignment suggested trying a global allowance of isolates. The [one- and two-isolate constructions](corner.md) implement that test. The additional [classification](boundary.md) uses the locality cutoff, charging of failed cells and residue selection. All these deductions await separate review.

## Search record

I searched the shared program and historical indexes by exact balance, isolated vertices, disjoint unions, spectra at bounded degree, exact accepting times and periodic residues. The cross-index semantic query included pointed graphs with two variables. Some historical and DOI vectors were stale. I searched academic titles on bounded degree, first-order spectra, two-variable counting and percentage tests, parameterized halting and Kari–Culik tilings. Public searches and primary PDFs supplied theorem locations. The offline snapshot reported S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 through 25 December and July 2026 Crossref links.

I queried references and citing records in both directions for the following identifiers, sampling long lists.

| Subject | Identifiers |
|---|---|
| Graphs and spectra | `1609.01789`, `10.23638/LMCS-13(4:6)2017`, `1304.0829`, `10.1137/130943625`, `1706.08691`, `10.23638/LMCS-14(2:4)2018` |
| Half tests | `2106.15250`, `10.4230/LIPIcs.FSTTCS.2021.36` |
| Exact and bounded questions | `2211.06121`, `10.1017/jsl.2024.44`, `10.1007/978-3-642-14162-1_27` |
| Rows | `1410.1572`, `10.1017/etds.2015.118`, `10.1016/0012-365X(95)00120-L` |

The publisher identifiers for the half test and Siefken gave no local match. Several graph reference lists were empty, and the exact-halting preprint and journal records gave different counts. The locators refer to the specific linked versions. The searches and differences across editions leave **priority open**.
