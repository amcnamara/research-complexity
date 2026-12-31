# Verification and attribution for the two-bank test

[Finite theorem and circuit application](lists.md) · [Comparison on actual walls](walls.md) · [Proof register](../../../../../../OBLIGATIONS.md)

## Decision

**Open for physical size.** One comparison need not pay once per mixed-product pattern even on genuine anchored walls. A valid graph must, however, supply the list diversity in (4) near one nonzero price with all input signs fixed. The count includes arbitrary per-cell changes of exposed representatives. The assignment is structural and addresses the signed reuse obligation. It makes no generator, algorithmic reduction or priority claim.

## What was checked

* [Paths.lean](Paths.lean) proves the finite list inequality in full. A cell is a pair of binary vectors of length $m$. The two responses are unrestricted functions of **both** words. `Valid` is the subspace condition (1). `listBound` bounds the cardinality of any finite set of cells by the sum of the two image cardinalities times $`2^{k+1}`$. The only numerical assumptions are $`0\lt k`$, $`2m+r\le k^2`$ and $`\lvert U\rvert\le2^r`$. In particular `options`, `fork` and `grow` prove the lower path count with split vertices. `telescope`, `labels`, `count`, `sparse` and `prune` prove the upper count and deletion argument. All 15 printed declarations together use only `propext`, `Classical.choice` and `Quot.sound`.
* [Center.lean](Center.lean) verifies the two center scores, strict exclusion of the sign-based control there, perturbation inequalities by cardinality and overlap, the opposite-child test for even lattice intervals with an odd hull, and the odd jump congruence. The five printed declarations together use only the same three axioms. [Patches.lean](Patches.lean) has the separate [coverage statement](walls.md#evidence-and-attribution).
* [paths.py](paths.py) checks all 30,083 independent factor pairs at the chosen endpoints for $`1\le k\le m\le3`$, with exact products and a one-dimensional quotient. The two paths around the 14-cycle have equal products. It also checks the erased square blocks through $m=6$, the center and all overlap counts through $m=64$, and the integer exponent inequality for every $`0\le r\le m^2`$ in that range. [walls.py](walls.py) tests the prescribed wall certificates and the three controls. There is no candidate graph or optimizer search.
* Hand proofs supply the common generic perturbation, open-cone congruence, continuity and wire geometry, gate assignment, arithmetic consequences of (2), and the passage from dimension to subspace cardinality. The graph need not be given a representation of the extra summand. The finite statement starts from the chosen responses. No independent review of this ticket is claimed.

Replay from the repository root with the pinned Lean 4.19.0 and built sibling Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
set -eu
t=programs/geometric-complexity/sprints/parity-of-optimization/runs/parity-dec31/tickets/po-construct
python3 -B "$t/walls.py"
python3 -B "$t/paths.py"
(
  cd lean
  export LEAN_PATH="$(printf '%s:' "$PWD"/../../math/.lake/packages/*/.lake/build/lib/lean)"
  for file in Patches Center Paths
  do
    "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/$file.lean"
  done
)
node graph/github_math.cjs "$t"/*.md
node --test graph/test_markdown_math.cjs
```

## Closest comparisons

Published repository sources below are pinned at `c691460ccd4b460f8770211cf61912e67aab2ca0`. The first local wall result is at `45e881cce9048e50b40eb0f64d9c688f773f2d05`.

* The [sprint](../../../../SPRINT.md) supplied the varying-direction comparison, invisible terms and matching control. [TRANSFER §§2–3](../../../../TRANSFER.md#2-what-equality-modulo-two-means-geometrically) supplied the primitive-wall argument. This ticket uses the two neighboring residues and the earliest reached odd change. It does not need a compiler or the reverse implication to a lattice summand.
* The [earlier two-bank calculation](../../../../../cost-of-cancellation/runs/cancellation-dec30/reports/2026-12-30-181502-two-banks.md) and [mixed slopes in §5](../../../../../mixed-faces/runs/mixed-faces-dec30/tickets/mf-bridge/proof.md#5-the-actual-switched-coefficients) involve real faces or shared signed contributions. [The one-cut rank argument](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/check-defects/review.md#rank-on-one-cut) uses outer products of differences. The present bound measures the number of conditional **binary responses** after splitting vertices freely, with one residual space per comparison. The [matching control](../../../../../cancellation-boundary/runs/cancellation-boundary-dec29/tickets/grid-faces/calls.md#an-exact-control-on-the-same-type-of-integer-grid) shows why many simultaneous choices alone are insufficient.
* [Jukna's Theorem A](https://web.vu.lt/mif/s.jukna/tropical/sidon-inside.html), [Tropical Complexity, Sidon Sets, and Dynamic Programming](https://doi.org/10.1137/16M1064738), and the repository [SI-SUM argument](../../../../../../../../branches/sidon-interfaces.md#si-sum-a-lower-bound-with-a-distributed-output-decoder) concern full generated supports. Here correctness is tested only at exposed slopes, with no closure requirement on recombinations. Even the usual [Kővári–Sós–Turán rectangle bound](https://doi.org/10.4064/cm-3-1-50-57) for a single response per word would only use the absence of four-cycles.
* The lists correspond to representatives in a bipartite constraint graph. Compare [Dinitz, Kortsarz and Raz, v2, Lemma 3.2 and proof](https://arxiv.org/pdf/1203.0224v2#page=8) and [journal version](https://doi.org/10.1145/2818375). Their reduction uses a random choice from lists, with a loss quadratic in their size in that step. Here the selected edges themselves constrain the telescoped matrix. There is no large-girth promise.
* [Bavarian and Shor, v2, Fact 1.4 and §5.1](https://arxiv.org/pdf/1311.5186v2#page=3) ([ITCS](https://doi.org/10.1145/2688073.2688112)) study agreement of two functions whose sum must equal a **field product**. Multiplication in an extension field contracts the binary outer product linearly. An incidence upper bound after that contraction need not control the independent factor pairs in (3) at the same strength. Neither comparison is a theorem dependency.

**Priority remains open.** Searches included the published programs index, historical and paper vectors, lexical searches for two banks, Sidon rectangles, mixed differences, outer products, bilinear games, Min-Rep and rainbow cycles, and primary texts online. The local history index warned of staleness, so comparisons used original committed files. One broad scholar abstract query on incidence graphs exceeded DuckDB temporary space. Narrower vector, identifier and web checks remained available. The citation graph used the 10 November 2026 computer-science S2AG snapshot, with citing years since 2020 and abstracts since 2018, arXiv snapshot 316 with additions through 29 December 2026, and July 2026 Crossref links. Sampled both citation directions by arXiv and published DOI for the two game or cover comparisons and by journal DOI for Jukna. The earlier conference DOI for the cover paper and the 1954 DOI did not resolve locally. Several reference lists were empty. These checks cannot certify novelty.
