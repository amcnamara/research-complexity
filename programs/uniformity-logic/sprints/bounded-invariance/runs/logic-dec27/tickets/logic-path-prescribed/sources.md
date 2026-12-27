# Which spectra are being compared?

A spectrum in the usual first-order sense consists of the cardinalities of models of one sentence. This ticket imposes both a degree bound and two external counts on repeated evaluations at distinct singletons of the **same graph**. All three bounds change with the cardinality. No logic for the inspector is assumed.

## Primary comparisons

* [Fagin, Generalized First-Order Spectra and Polynomial-Time Recognizable Sets, abstract and the note after Theorem 6](https://s3.us.cloud-object-storage.appdomain.cloud/res-files/500-genspec.pdf#page=12) relates unrestricted spectra to nondeterminism polynomial in the numerical size, equivalently on its unary encoding. See also [Grandjean, The Spectra of First-Order Sentences and Computational Complexity](https://doi.org/10.1137/0213025) for the quantitative comparison with the number of universal quantifiers. Here the unary machine input has length the **bit length** of the cardinality. The upper bound compresses a graph certificate to polynomial in that shorter parameter. The lower bound expands each accepted length into a whole interval of exponentially many cardinalities.
* [Kopczyński and Tan, Regular graphs and the spectra of two-variable logic with counting, Theorem 2.1](https://arxiv.org/pdf/1304.0829#page=4) ([journal](https://doi.org/10.1137/130943625)) obtain a Presburger description for the spectrum of one fixed sentence with two variables and counting. In particular such spectra are ultimately periodic. Our external test can have unbounded runs of both success and failure by [the parity construction](row.md#alternation-and-malformed-input-checks). An ultimately periodic set with both signs in its periodic part has bounded run lengths. Thus the external counts and size-dependent cap cannot in general be folded into a fixed sentence of that logic preserving the set of sizes.
* [Kopczyński and Tan, A note on first-order spectra with binary relations, Theorem 1.1](https://arxiv.org/pdf/1706.08691#page=2) handles at least three variables, a single undirected bipartite graph relation and an affine change of sizes. Here the two-variable formulas use a first singleton and the repeated evaluation count. No affine size transfer from that theorem is used.
* [Dawar and Kopczyński, Bounded Degree and Planar Spectra, Section 5](https://lmcs.episciences.org/4050/pdf#page=11) use neighborhood types to analyze nondeterministic recognition at fixed degree. Here we apply a two-name comparison at degree $k$ separately throughout one bit-length block. The degree grows, and all costs to guess the relevant local graphs are counted.

## Published dependencies in the checkout

| Result | Revision | Use and limit |
| --- | --- | --- |
| [One-root comparison](../logic-synth-degree/locality.md) and [size transfer](../logic-synth-degree/sizes.md) | `19d696ed377e8dfcbc99e6f085cee1feb6da1e44` | Same-degree transfer within a block |
| [Fixed-degree review](../logic-check-degree/review.md) | `99dcd500cdd93afb29bfef609abd23738844d0ed` | Pattern compatibility and the isolate count. The review covers the old statement |
| [Logarithmic cap](../logic-path-logdegree/result.md) | `d71ba02d019e1eaa89e27bab4b6a0248ff1c23ac` | Earlier binary certificate, common gate, ordered selectors, unique addresses, degree and size accounting. The inclusive proof starts blank. The tests reuse `compiler.py` and `witness.py` |
| [Ordinary syntax](../logic-path-radix/syntax.py) and [tile alphabet](../logic-path-radix/tiles.py) | `cfad8bd783934af14f5aa207414ef4dde196b6a7` | The earlier compiler also imports `language.py` and the builder uses `fixtures.py`. Only the supplied test history is replaced |

These files were checked against pinned revisions. This is a derivation using earlier work, including my preceding logarithmic-degree construction. The new proof is not an independent review of it.

For comparison, [prescribed logarithmic votes without a degree cap](../logic-proof-prescribed/record.md) at `eaa4402520b36eeb742822d662dc4bb589f2e7fb` allow an eventual final interval inside a block. The degree condition here removes any such internal cut for large lengths. [Connected cubic inspection](../logic-clock-cubic/inspection.md) at `0cc868856ec301142b88c28d8cfe1ce1a378bf57` requires exactly half true and uses a different clock. Its class comparison cannot be inferred here.

## Discovery and limitations

Searches used the program semantic index, published result records, the local academic graph and the external primary texts. Terms included prescribed size, first-order spectra, bounded degree spectra, tally languages and unary nondeterministic time. Local reference and citation queries included the Fagin record, Grandjean's journal DOI, and both the arXiv and journal identifiers for the two Kopczyński–Tan papers. The CS graph returned 86 incoming records for Fagin's record and six for the counting paper, with no outgoing records on these queries. It returned no neighbors for the binary-relation note. Those counts concern the local subset.

The local sources reported arXiv release 316 with updates through 25 December 2026, CS S2AG v2 dated 10 November 2026 with citing years from 2020 and abstracts from 2018, and Crossref-to-arXiv data from July 2026. These sources have gaps in historical links, versions and fields. The cited statements refer to the linked texts. I have not compared all editions or excluded another occurrence of the exact result. External priority and independent verification remain open.
