# Verification of the savings obstruction

[Decision and scope](decision.md). Candidate status only. These are author checks, not independent review.

## Reproduction

From the repository root with the sibling Mathlib checkout used by the [parent checker](../tape2-prefix-intact/formal.py), run

```sh
d=programs/information-transport/sprints/deterministic-continuation/runs/tape2-dec27/tickets/tape2-prefix-savings
python3 -B "$d/replay.py"
python3 -B "$d/formal.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

[The finite replay](replay.py) uses only the standard library.

| Test | Result |
|---|---|
| Every directed target map without a loop on two through five vertices, both common polarities | 2,228 tests, 8 with equality in the squared cardinality bound |
| Changed argument, nonzero data derivative, or copying argument bits into fixed data slots | 128 projections per case, minimum 112, 88, 88 distinct bad sources respectively against the common lower bound 16 |
| Two complementary classes of eight points, one center and one through nine neighbors | 130,816 class checks, 1,458 changed bits in aggregate, 108 forced choices |
| Ratio of nominal piece length to four complete scratch copies at the selected trial | 3,540 integer rounding checks |

The projection test uses a field of order 16, a constant coefficient and three further coefficient bits. Two coordinates are fixed. It enumerates all addresses in each sampled cell. The pattern test uses the same order for the independent evaluation field, checks each assigned evaluation, a separating selector and the impossibility of omitting any marked neighbor coordinate. It models one normalized block, without simulating a tape. The size tests use rational exponents with denominators 9, 11, 16, 32 and 50. They check divisibility, not the full set of asymptotic parameter inequalities.

[The Lean checks](Savings.lean) use Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. [The runner](formal.py) checks dependency revisions, sets `--trust=0` and treats warnings as errors. All four printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.

* `seedCount` checks the finite seed-constraint bound for the vertices incident with nonloop edges. It permits either polarity per edge. It groups coordinates by whether they give exactly the same equality relation on all pairs of solutions. Each class has at least two members. Reading one member per class recovers the solution.
* `forcedInputs` checks the dependency argument on the center and neighbors, given the support and fan-in pin inequality. For that inequality take the input and gate ancestors in the cone. Every vertex except its output supplies at least one edge and the gates receive at most two each.
* `savingsTest` checks the scratch and repair price consequences given the inlining, multiplexer and rigidity inequalities. `jointPrice` checks the arithmetic from the joint circuit union size and separating selector inequality.

The passage from actual gates to projection cells, the full uniform seed estimate, the one-use theorem, gate constructions, input order, asymptotic estimates and applicability of the parent observation machine are hand proofs. Neither program determines the minimum circuit size of a perturbed core.

## Comparisons and priority

* [The parent](../tape2-prefix-intact/slices.md#a-simultaneous-test-on-the-unmasked-core) at `f686193b90852f9fd9f14168ce74eeaa9a299947` gives the necessary pair and its common fresh setting. The [affine result](../tape2-prefix-intact/affine.md) there treats a whole table with a restricted branch. Here the call itself may already be corrupted at adversarial positions. The proof forces identity of all non-scratch data on a live query after fixing the ordinary gate inputs. The [guarded predecessor](../tape2-prefix-guards/guards.md) at `5c7b66a1619ec5eb7a5687129f8af64e00191fdf` supplies the exact price. The [earlier-row rule](../tape2-prefix-guards/control.md#which-words-are-positive) bounds the number of long tests used when a call goes outside the field.
* [The nested test](../tape2-prefix-donors/levels.md) at `c81485025e7d302848af8f2509e1f9b1c797097d`, [indexed ranges](../tape2-prefix-rectangle/screen.md#balancing-the-ranges) at `eeed212cfc088cb522b38cfd427e1ff536533cb7` and [the permanent read](../tape2-prefix-compress/read.md#why-old-guesses-cost-little) at `f764294eae518ddf7e41a07f1ed1dfafe218ddff` supply the exposure rules. The prior [sequential oracle comparison](https://github.com/amcnamara/research-complexity/blob/69e938735126c4e58ee2eac0151020e14805ebc2/programs/information-transport/sprints/one-tape-time/runs/tape-dec27/tickets/tape-scale-queries/queries.md) prices a tape trajectory with sequential erased queries. Here one call is an analytical circuit construction whose price comes from inlining. No access to that operation is given to the tested tape machine.
* [Couceiro and Lehtonen, PDF p. 4](https://arxiv.org/pdf/0712.1753#page=4) define simple minors by coordinate substitution. The cells here also allow constants, and the circuit can use additional gates to choose its query. Rigidity requires uniformity over cell choices and robustness to edits on both sides. [Gryaznov, Pudlák and Talebanfard, CCC 2022, Definition 12](https://drops.dagstuhl.de/storage/00lipics/lipics-vol234-ccc2022/LIPIcs.CCC.2022.4/LIPIcs.CCC.2022.4.pdf#page=8) use affine extraction of derivatives in all nonzero directions. We use dependence in free high bits on coordinate cells and an additional count on ordered seed-index pairs. Scratch directions can be wholly irrelevant. Neither comparison supplies the stated repair inequality.
* Program and local history searches covered one-query reductions and circuit minimization. Public lexical and semantic searches included Boolean minors, coordinate substitutions and projections. The local history and some vector indices reported staleness. The partial academic graph used S2AG CS v2 of 2026-11-10, arXiv 316 through 2026-12-25 and the July 2026 Crossref mapping. Both directions under the preprint and published identifiers for the simple-minor paper yielded two citing and zero referenced S2AG records and one mined Crossref reference. Both identifiers for the CCC paper yielded 16 and 21 S2AG records respectively in those directions. The journal edition of the first comparison was not separately checked. These searches are incomplete. Priority of the combined result is open.
