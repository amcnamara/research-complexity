# Scope, counterexamples and verification

The prediction before consulting the control was that adding head-minus-tail weights would leave only the distinguished imbalance under agreement, while independent paths could fool sink counting. [The proof](proof.md) derives both statements. [The mixed-input control](mixed.md) tests the stronger prediction that the signed value and both raw crossing counts can remain unchanged when an entire set of new witnesses appears.

## Which assumptions matter?

Write a map as its images in increasing vertex order. The first bit is the most significant bit. Each row drops only the displayed condition. All six examples have output locality at most one.

| Dropped check | One-bit $`(S,P)`$ | What replaces the source | Two-bit $`(S,P)`$ | All two-bit mutual edges |
|---|---|---|---|---|
| $`P(s)=s`$ | `(10,10)` | Two-cycle | `(3300,2200)` | $`2\to0\to3`$ |
| $`S(s)\ne s`$ | `(01,01)` | Loop | `(0033,0022)` | $`0\to0,\ 2\to3`$ |
| $`P(S(s))=s`$ | `(11,01)` | Isolate | `(3333,0022)` | $`2\to3`$ |

The one-bit examples have no eligible endpoint. The two-bit examples have exactly two red endpoints, hence genuine agreement with bit one, yet signed cut and parity zero. These dimensions are minimal. One bit is the minimum allowed, and with only one other vertex, a nonempty set of other endpoints requires the origin to be an endpoint by evenness. In each single-deletion case the origin can only be a source or balanced, so nonempty agreement with an incorrect identity needs at least two bits.

Syntactic normalization is stronger than graph sourcehood. The one-bit pair `(11,10)` gives only $`0\to1`$ but violates $`P(s)=s`$. Both total witness languages reject it. Also, if the distinguished source were allowed to be red, the edge $`1\to0`$ alone gives blue as the other colour but signed red cut $`-1`$. Only the colour of the distinguished vertex matters for that shift.

## Agreement and component tests

For valid sources omit isolates from the following edge lists. The [script](cases.py) fixes all proposals, including those at unused vertices.

| Bits | Non-loop edges | Outcome | Diagnostic |
|---|---|---|---|
| Two | $`0\to1,\ 2\to3`$ | Mixed | Red endpoints cancel. Signed cut and parity are zero. |
| Two | $`0\to2,\ 1\to3`$ | Mixed | Signed cut two, red parity zero. |
| Two | $`0\to2,\ 1\leftrightarrow3`$ | Red | A disjoint cycle raises both crossing counts by one. |
| Three | $`0\to5,\ 4\to7`$ | Red | Two red sinks, one red source. |
| Three | $`0\to2,\ 1\to6`$ | Mixed | Same crossing counts and red endpoints as the next row, although the path from zero ends blue. |
| Three | $`0\to6`$ | Red | Only one other endpoint. |
| Three | $`0\to1,\ 2\leftrightarrow4`$ | Blue | Two opposite crossings, plus loops away from the paths. |

Mixed inputs require at least three non-origin endpoints by oddness, hence two bits. At two bits this uses every vertex. Both red vertices must be endpoints, so the cut is even. Three bits are minimal for a mixed example with signed cut one. A promised red instance with an extra red source needs at least three red endpoints, also requiring three bits. A path plus a disjoint two-cycle needs four vertices. To keep all examples comparable the final row uses the [baseline's](https://github.com/amcnamara/research-complexity/blob/2139d0d6124d90480ecb0406e0071046c1f85062/programs/ppad/CONTROL.md) three-bit labels.

The exhaustive check compares explicit mutual edge pairs to the two composition tests and checks both counting identities, including vacuous agreement. It counts map pairs, independent of duplicate printings. In order invalid source, blue, red, mixed, the respective counts are $`(14,0,2,0)`$ and $`(62464,912,1824,336)`$. This covers all maps for $`m=1,2`$, hence all locality restrictions at those dimensions. The fourteen named examples include the six deletion cases, the invalid graph source and the seven rows above. The script makes no general claim about parsing or complexity.

## Reproduction from the repository root

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-model
python3 -B "$d/cases.py"
node graph/github_math.cjs "$d/proof.md" "$d/mixed.md" "$d/checks.md"
export LEAN_PATH="$(printf '%s:' "$PWD"/../math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Boundary.lean")
(cd lean && "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Switch.lean")
```

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` passed. [Boundary.lean](Boundary.lean) checks the mutuality tests, source imbalance, edge reindexing, existence, weighted identity and parity. Specialize `forced` to integer indicators. The union of `#print axioms` outputs is `propext`, `Classical.choice` and `Quot.sound`. [Switch.lean](Switch.lean) uses only Std. Its block equivalence and source checks have no axioms, and its tail characterization uses `propext` and `Quot.sound`. The code permits arbitrary literal functions for that characterization. Locality relies on the signed-coordinate specialization in the text. The path classification, bit costs, complexity implications, reduction from clauses and claims of minimality are hand arguments. This is author verification only.

## Comparison and attribution

* [Liao, Sotiraki and Zampetakis, v1, §3.2, Definition 3.7 and Theorems 3.6 and 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) give the exact source and endpoint convention and distinguish permissive from exact search. [The record](https://arxiv.org/abs/2612.13413v1) dates submission to 8 December 2026 and reports acceptance to ITCS 2027. [Lee, v1.0.0, 16 December 2026, Theorem 4.1](https://zenodo.org/records/25293698) reports a syntactic locality-one versus locality-two result for exact search. Neither search statement requires all answers to have the same first bit. No search theorem or external formalization is assumed here.
* [Bridoux, Durbec, Perrot and Richard, v2, 9 February 2022, pp. 3–4](https://arxiv.org/pdf/2012.02513v2#page=4) compare the number of fixed points achievable over Boolean networks with a specified signed graph. The present control fixes both tables and accounts for every mutual edge. Its elementary clause feedback and the counting argument carry no priority claim. The completeness citation in [the construction](mixed.md) is [Karp, 1972, main theorem, item 11](https://doi.org/10.1007/978-1-4684-2001-2_9).
* Local program search for “forced endpoint bit” returned the sprint and control. “Exact endpoints” also returned [the older decoder-depth bound](https://github.com/amcnamara/research-complexity/blob/2139d0d6124d90480ecb0406e0071046c1f85062/programs/guaranteed-existence/sprints/proofs-and-total-search/runs/total-dec25/tickets/ge-parity-groups/README.md), which charges a different observation model. A stale local semantic search on signed divergence found [a flow convention](https://github.com/amcnamara/research-complexity/blob/35a58333294f9d062ce15c134cbb40f471a3b0ab/PhysicalPnp/SignedCutMultiflow.lean) with opposite sign. Neither is a premise.
* The academic title and semantic searches used “low-depth total search”, “promise End-of-Line”, “endpoint bit”, “locality PPAD” and Boolean network fixed points. Offline coverage was arXiv 316 with changes through 25 December 2026, S2AG CS through 10 November and Crossref links from July. The arXiv and Zenodo identifiers did not yield complete citation neighbourhoods. The dated Zenodo lead was checked against the versioned PDF. Later editions, overlap and priority remain open.

**Next test.** A proposed reduction for the promised bit must force opposite colours on its two sides even after accounting for every stray component. Here a satisfiable clause system only adds an opposite-colour pair. It leaves the original endpoint intact. The general uniform lower bound and any independent review remain separate.
