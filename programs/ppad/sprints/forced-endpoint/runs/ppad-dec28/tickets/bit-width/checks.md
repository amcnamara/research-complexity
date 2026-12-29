# Evidence for the width comparison

The [one-input proof](width.md) distinguishes separate tests from a joint layout. The [two-input proof](selectors.md) treats even a single test, allows unrelated layouts and measures the price of covering or approximating the entire labelled support. Both are hand proofs under the [printed instance conventions](https://github.com/amcnamara/research-complexity/blob/42aa24a52fe90123a9fdf7eb7d71019900045588/programs/ppad/CONTROL.md). They address `structure`. They carry no independent review verdict.

## Replay

Use the repository root, Python 3.12 or newer, the Lean 4.19.0 pin under `lean` and the existing mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b` for the last Lean file. No other Lean dependencies are needed for the map checks.

```sh
base=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-width
python3 -B "$base/check.py"
node graph/github_math.cjs "$`base/width.md" "`$base/selectors.md" "$base/checks.md"
(
  cd lean
  for f in Copies Selectors
  do
    ~/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$`base/`$f.lean"
  done
  LEAN_PATH="$`(printf '%s:' "`$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
    ~/.elan/bin/lean -j2 --trust=0 -DwarningAsError=true "../$base/Moment.lean"
)
```

[Finite tests](check.py) construct literal tables and verify every input slot has a witness of dependence. They compare both compositions on every word with a separate enumeration of the predicted edges, check source normalization and colour, and test the cut calculation with exact rational arithmetic.

| Fixed test | Strings | Genuine edges | Other endpoint colour |
|---|---:|---:|---|
| One-input four-cycle of centres | 2,048 | 32 | Blue |
| One-input extremal red example | 8 | 2 | Red |
| Two-input three-centre path | 65,536 | 33 | Blue |
| Same path with the other colour | 65,536 | 33 | Red |

The four-cycle in the test is the **graph of centres**. The graph on strings is a matching. On the four-cycle the test considers all 127 unordered nontrivial cuts of the eight data and copy leaves and all 16 selector words. All 2,032 cases passed the block count, disjoint row and column supports, equal block sizes and the averaged inequality. These small cases do not certify the asymptotics.

| Formal file | What is checked | Axioms reported by `#print axioms` |
|---|---|---|
| [Copies](Copies.lean) | Source, the two fixed point tests, endpoint classification and restriction away from zero | None for `source`. Only `Quot.sound` for `tests`. The other two use `propext`, `Classical.choice`, `Quot.sound`. |
| [Selectors](Selectors.lean) | All tails and edges for either colour under the parent reachability hypothesis, source, disjoint phases and colour of every other incident word | None for `source` and `disjoint`. Only `propext` and `Quot.sound` for `tails`, `edges` and `colour`. |
| [Moment](Moment.lean) | The selector sum (4) for arbitrary marks on edge ends and the bound on occupied blocks from the factored cut matrix in (5) | `propext`, `Classical.choice`, `Quot.sound` for both `moment` and `occupied`. |

The incidence and tree geometry, selection of the marks, interface from support blocks to the matrix hypotheses, probability inequalities, gate decomposition, resource estimates and conclusions remain hand arguments.

## Which steps are inherited?

* [Liao, Sotiraki and Zampetakis, 8 December 2026, v1, Definition 3.7 and Theorem 3.11](https://arxiv.org/pdf/2612.13413v1#page=10) give the same source and exclusive endpoint tests and a completeness result for exact search at some constant locality. The preprint does not supply the common colour hypothesis used here. No hardness result is imported.
* The upper bound in [width.md](width.md#a-priced-representation) uses the established [Korhonen decomposition theorem](https://arxiv.org/pdf/2104.07463v3#page=3) only for obtaining bags, with the precise guarantee and cost stated there. Compare [Van den Nest et al., 7 August 2006, v1, Theorem 3](https://arxiv.org/pdf/quant-ph/0608060v1#page=7) ([published](https://doi.org/10.1103/PhysRevA.75.012337)) on tree tensors and edge ranks. We use only the elementary one-edge upper bound on matrix rank.
* The star argument is the branch-width comparison of [Robertson and Seymour, 1991, (5.1)](https://doi.org/10.1016/0095-8956(91)90061-N) with one singleton hyperedge per centre and one two-element edge per copy. Other leaves are ignored. A split star counts a vertex incident on both sides. The singleton leaves explain why even a single edge works. No new general treewidth inequality is asserted.
* [Amarilli, Capelli, Monet and Senellart, v2, 20 July 2019](https://arxiv.org/pdf/1811.02944v2) ([published](https://doi.org/10.1007/s00224-019-09930-2), [title correction](https://doi.org/10.1007/s00224-020-09971-y)) give bounded-width compilation in Theorem 4.2 and the split and accepting trace arguments in Lemma 7.18 and Theorems 7.2 and 8.3. Their lower bounds use bounded-arity, bounded-degree monotone formulas. Here one selected equality can be made to cross for each marked centre in expectation, without a bounded-degree hypothesis on the graph of centres. We use bounded degree separately to obtain linear width in the vertex length with bounded occurrence.
* [De Colnet and Mengel, v1, 25 October 2021, Theorem 2 and Lemmas 13–15](https://arxiv.org/pdf/2110.13014v1#page=8) ([published](https://doi.org/10.24963/kr.2021/20)) already combine structured products, matrix ranks and large induced matchings. Their positive graph product differs from the support with zeros here. An initial independent-set idea for this ticket was superseded by the copy construction. It needs neither an induced matching extraction nor a degree loss.
* A close comparison for (6) and (7) is Marosi's December 2026 working manuscript at `1398572286ba53182f5d6f6faf85c02f4cd7df15`, [interaction cut](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/04-affinity-across-an-interaction-cut.tex) and [mixed trees](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex). Those sections already give affinity bounds using ordinary or amplitude rank, mixtures, nonnegative decomposable circuits and the cancellation limitation for signed products. The target there has bounded log interactions on the full cube. Here the law has zeros, so there is no such finite log density. We derive the cut estimate from the selectors and reprove the needed transfer. No assumption about that manuscript's validity is needed.
* The [prior four-leaf control](https://github.com/amcnamara/research-complexity/blob/7702833867043c9875de20d0c4ddcd8802c99041/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-amplify/controls.md) already randomizes the matching before averaging cut costs. The [independent-block argument](https://github.com/amcnamara/research-complexity/blob/b3668b1cb35d9da71248c3bd95af031a2cac651c/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md) and [its review](https://github.com/amcnamara/research-complexity/blob/cb0cde52ac49f258a5e3d82db2fc85009f388d48/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-amplify/review.md) handle mixtures by conditional affinity. Our centres share the edge selectors. We prove one cut per proposed tree and handle complementary choices of a single selector explicitly. The earlier review does not verify this argument.
* Earlier project arguments also include the [copied-pair bound](https://github.com/amcnamara/research-complexity/blob/7df678544604025dcfa2670b9ef3e3c380dc0e4d/metrics/information-dec20b/j20-check-free-order.md#conditional-losses) and [native interaction cuts](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/balanced-cuts-of-the-native-thermal-matching-guard.md#from-conditional-pairs-to-a-full-law). The latter treats a positive thermal distribution on a different collection of variables.

The specific candidate contribution is the two low-locality matching constructions, including the one-input colour asymmetry and the exact and approximate support bounds on the two-input family. The comparison does not establish priority. I searched program and historical evidence, semantic and literal results, the offline academic graph and primary sources for incidence treewidth, tree tensor networks, induced matchings, width in knowledge compilation and affinity across different trees. The local historical index flagged itself as stale. The academic snapshots cover S2AG CS v2 of 10 November 2026, arXiv release 316 with updates through 25 December and Crossref to arXiv from July 2026. I sampled both reference and citation directions under the preprint and publication identifiers where available. Coverage is partial, especially for older sources, the new search preprint and the journal version of the decomposition result. The working manuscript comparison uses the indexed revision. Later revisions and independent discoveries remain unresolved.

**Next decision.** A representation preserving every labelled endpoint is too demanding as a necessary intermediate on these examples. A stronger transfer would need to force coverage of a positive fraction of genuine labels from correctness on all promised descriptions. It would have to withstand the printed colour entry and the option of discarding all but one component. No such implication was shown.
