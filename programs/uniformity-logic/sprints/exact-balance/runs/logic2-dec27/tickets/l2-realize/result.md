# What remains to realize at one size

REALIZE · `logic2-dec27/l2-realize` · [obligation](../../../../../../OBLIGATIONS.md) · candidate hand proofs

**Main finding.** For the one-isolate square compiler, the existence question at each positive size is equivalent to realizing one fixed list of allowed rooted balls with **one specified type occurring at most once**. The witness can change. Its order cannot. [The construction](clock.md) moves the corner signal far enough from every letter to give it a unique type, paying for the longer tail by splitting the payload across two shorter arms. Every orbit has a corner, so one upper bound also forces existence. A Boolean test on support alone has ultimately periodic spectrum by disjoint union. It cannot suffice for the infinite scaled-square case.

This removes exact score totals from that **existence** problem. Under the [specific square compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md) and [universal implication](https://github.com/amcnamara/research-complexity/blob/094b6e5328474ac2c8a4dad5bc922814bd8c9f4c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-review/review.md), the resulting single profile still has an $`\mathrm{NE}`$-complete binary spectrum. A polynomial unary decision for it is equivalent to $`\mathrm E=\mathrm{NE}`$. Reject zero separately. The unresolved step is to decide from the size whether such neighborhoods coexist in a single graph.

## The common realization problem

Adopt [LOCAL, equation (2)](https://github.com/amcnamara/research-complexity/blob/ffd4e12cc5978e57a0695355a13ec0215f432408/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-local/radius.md). Use one finite simple undirected graph of maximum degree three, allowing disconnection. For fixed radius $R$ at least the padded rank, $`h_T`$ counts the unmarked induced balls of type $T$ exactly. There are no outside degree labels. Cap derived degree counts only in the argument $`g(h)`$ of the bit table. The common test is

```math
 h\in\mathcal H_R,\qquad \sum_T h_T=n,\qquad
 \sum_T(2a_\theta(g(h),T)-1)h_T=0.
```

Membership in $`\mathcal H_R`$ requires simultaneous realization of all entries. The assembly and deletion claims apply to any correct fixed table and more generally to any fixed Presburger filter of $h$. The recoding and the sharp radius depend on the particular compiler.

* **Prediction and failure.** [Pairwise overlaps](obstructions.md) admit a wrong cycle even with integral counts, distinct neighbors, inverse overlaps and the exact score. For every sufficiently large odd $m$, the proposed $m$ four-cycle balls and $m$ isolates pass. Every graph has an even score for the exhibited two-name test, so none can balance at $2m$. A separate conditional clock argument gives infinitely many valid false positives for any fixed one-parameter Presburger relaxation retaining all yes instances, even with coefficients polynomial in the decoded integer, under the stated raw field conventions.
* **Sufficient fragment.** [Assembly](assembly.md) keeps the spanning subgraph $`H_R`$ of edges on cycles of length at most $`2R+1`$, plus bounded exceptions. Matched side types and a switch complete the remaining ports in $`O_R(n^2)`$ operations given the certificate. For fixed treewidth of $`H_R`$ the histograms are effectively semilinear and a witness can be built in polynomial unary time, with $`O((n+1)^{2D})`$ combinations per production for fixed alphabet size $D$. This includes tree balls without restricting the width of the completed graph.
* **Cost of the restriction.** [Deletion](density.md) shows that for a fixed histogram filter and fixed width bound, either a bounded-step infinite progression starts at the current size or the size is at most a constant times one plus the required vertex deletions in $`H_R`$. Scaled squares therefore require linear deletion in every large witness. The easy all-times square control obeys the same bound. This gives no time bound for a procedure deciding membership from the size alone.
* **Pairing probability.** [Switch counting](fraction.md) gives a uniform positive fraction of legal labeled port matchings conditional on feasibility, for fixed radius and class count over any prescribed subcubic background respecting the port budget. A bounded rare color can prevent convergence even with a converging empirical law and eventual feasibility. These conclusions concern supplied ports.
* **Original graph.** For the reviewed compiler geometry with hub distance $L$, [the per-graph balance bit](clock.md) needs only counts capped at two at radius $6L$. If accepted sides are unbounded, even exact counts at $`6L-1`$ can fail at the same size. Exchanging distant joins of identical side types preserves every smaller ball and breaks commutation. This is distinct from recoding the witness.

## Evidence and decision

The [earlier review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and current universal review cover premises. The deductions here await independent review. The PRIOR lane also developed the short-cycle and deletion arguments and flagged the colored pairing literature. Count this overlap once. [Adler, Köhler and Peng, Section 7.2, Lemma 7.12](https://arxiv.org/pdf/2304.03810v1#page=47) already bound a root type by one in a union of profiles. The additional specification here is a single graph profile preserving every prescribed size of this compiler. Priority remains open.

The linked notes compare primary statements, including the one-parameter periodicity theorem, colored pairings and bounded-width decomposition. Search used the shared program and historical indexes, semantic matches, academic titles, and sampled references and citations under preprint and published identifiers. Topics included rooted neighborhood realization, short cycles and grid commutation, and Presburger spectra. The historical index was stale. Local coverage included the November 10, 2026 CS snapshot with citing years from 2020 and abstracts from 2018, arXiv updates through December 25 and July 2026 Crossref data. Some identifiers lacked local matches. Searches and online version checks leave gaps in editions and forward citations.

**Recommendation.** Test the two directions of the unique fork construction on malformed graphs and the radius boundary independently. Keep the question of simultaneous overlap at unrestricted width open. These results alone give neither a general decision algorithm nor a lower bound on unrestricted decision time.

## Reproduce from the repository root

```sh
set -e
D=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-realize
node graph/github_math.cjs "$D"/*.md
for file in cycles glue fraction fork plaquette
do
  python3 -B "$D/$file.py"
done
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
for file in Pump Layout
do
  "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true --stdin < "../$D/$file.lean"
done
```

The notes give fixture sizes and counts. Python checks finite graphs and toy encodings only. With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, [Pump](Pump.lean) checks the final semilinear arithmetic and [Layout](Layout.lean) checks code capacity, recovery, vertex budget, range and a transposition lemma. Axiom reports use only `propext`, `Classical.choice` and `Quot.sound`. The graph and compiler arguments remain informal.
