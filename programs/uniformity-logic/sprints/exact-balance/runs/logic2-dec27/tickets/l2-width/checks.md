# Width evidence, sources and replay

WIDTH · [General bound](width.md) · [Extremal grammar](grammar.md) · [Compiled squares](rows.md)

## What changed

At intake the [brief](../../../../SPRINT.md) already pointed to periodicity and arithmetic recognition. The prediction recorded before comparison was a **single exponential** maximum in the number of binary grammar states for balanced yields confined to scaled squares, despite possibly opposite imbalances on pumpable loops. The first adverse case was a duplicated vertex across two children of a join. The qualitative conclusion was anticipated. The exact exponents, support argument and common graph calculation are owner deductions here, with priority open.

On the register this gives a necessary condition for **realization** at low width. Every witness of the reviewed square construction reduces to one common graph for its side. In general, a width admitting a sufficiently large balanced size also admits an entire progression starting there. Neither implication characterizes arbitrary histograms of overlapping neighbourhoods. There is no change to the unrestricted decision or completeness obligations. The finite checks and Lean fragment are not an independent review.

## Comparisons

* [Makowsky, From Parikh’s Theorem to Many-Sorted Spectra, Theorem 4](https://citeseerx.ist.psu.edu/document?doi=99cf7efcac1e0ffcbe04fd966d58993bc844416d&repid=rep1&type=pdf#page=5) attributes semilinearity for many-sorted counting MSO with all models of bounded width to Fischer and Makowsky. The manuscript cites different years for that attribution. The edition was not resolved here. [Herrmann, Peth and Rudolph, Corollary 25](https://arxiv.org/pdf/2305.01962v2#page=13), extended version of 23 November 2023, [CSL 2024](https://doi.org/10.4230/LIPIcs.CSL.2024.33), gives satisfiability with Presburger constraints in their logic on bounded-width classes. These precede the qualitative control. Our proof explicitly selects the width-restricted graphs by their terms and counts the two sorts on one graph.
* [Esparza, Ganty, Kiefer and Luttenberger, Theorem 1.1](https://arxiv.org/pdf/1006.3825v3#page=3), 28 January 2011, [Information Processing Letters](https://doi.org/10.1016/j.ipl.2011.03.019), gives an effective Parikh-equivalent finite automaton for a grammar. With $q$ variables and maximum right side of two variables, the construction uses vectors of total at most $q+1$. This suffices for effective semilinearity. For comparison, the number of such vectors is at most $`2^{2q+1}`$. Treat paths as a grammar with only unary steps and empty final productions. Each transition emits at most one letter here. Inequality (2) in [the threshold proof](grammar.md) then bounds the size outside progressions quadratically in the automaton states since $h=0$. This coarser single exponential estimate uses our argument too. The sharp constants come directly from the original grammar.
* [Kopczyński, LMCS 11(1:9), 25 March 2015, Corollary 2.10 and Theorems 2.12–2.13](https://lmcs.episciences.org/875/pdf#page=10), [v3](https://arxiv.org/abs/1501.04245v3), relates commutative runs and cycles to derivation trees and bounds the decomposition into a base and cycles. The distinction between balance equations and reachable support is essential. Here we use only original support to insert cycles, then optimize over rational vectors **without** requiring that a smaller support itself be reachable. The extra equation is equality of two outputs. The quantity bounded is the entire yield outside progressing sizes.
* [Kuske and Schweikardt, Theorem 3.2(a)](https://arxiv.org/pdf/1703.01122v1#page=12), 3 March 2017, covers weak Hanf normal forms for a richer counting logic at bounded degree. The elementary finite-rank argument here proves the particular cap and the updates for partially built coloured graphs. It makes no assumption that an arbitrary histogram can be realized.
* [The concrete calculation](rows.md#bounds-for-the-common-graph) records the separate published torus bound and optional 2026 preprint. The published inequality was read via Aidun et al., Theorem 1.2. The older publisher link for Kiyomi et al. did not yield the full text. The two hub families and the decomposition lifting back to all ports are specific to [the previously reviewed compiler](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md). The review covers neither this width analysis nor the two-sheet variant.

On 27 December 2026 I searched the shared programs, historical records, semantic paper index and primary texts by Parikh image, commutative grammar, spectra, bounded treewidth, toroidal grids and finite balanced length. I checked references and forward matches for `1006.3825`, `1501.04245`, `2305.01962`, `1808.09475`, `2605.21015`, `1703.01122`, and journal or proceedings identifiers for the first four and the earlier torus bound. The CSL DOI had no local corpus ID. The local legacy graph and some vectors were stale. The academic cache reported arXiv 316 with changes through 25 December 2026, S2AG CS v2 from 10 November 2026 (citing years since 2020) and July 2026 Crossref links. Older references and recent citing records are incomplete. The four PDFs for the grammar automaton, commutative derivations and both torus comparisons were added to the shared index. No absence or novelty inference follows from search.

## Replay from the repository root

```sh
set -eo pipefail
p=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-width
python3 -B "$p/rows.py"
python3 -B "$p/cutoff.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$p/Minor.lean"
)
node graph/github_math.cjs "$p"/*.md
node --test graph/test_markdown_math.cjs
```

[Rows](rows.py) uses the historical files and fixture assumptions listed in [its evidence](rows.md#checks). [Cutoff](cutoff.py) checks both size maxima $2,4,8,16,32,64,128$ for depths zero through six. It compares determinants with the finite grammar counts up to twice each maximum, checks opposite loops through size 60 and exhibits the repeated introduction error.

Under the checkout's Lean 4.19.0 and built Mathlib dependencies, `#print axioms` for `BalancedWidth.two_outputs` and `BalancedWidth.cutoff` reports only `propext`, `Classical.choice` and `Quot.sound`. The [declarations](Minor.lean) cover the determinant bound and conversion from its stated inputs to the size bound. The support and Cramer reductions, graph semantics, state estimate, lifting of decompositions and time accounting remain hand arguments.
