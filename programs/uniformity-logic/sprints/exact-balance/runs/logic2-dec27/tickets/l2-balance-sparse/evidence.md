# Verification and limits of the one-sided test

[Decision statement](result.md) · [Construction](cover.md) · [Digit argument](pure.md) · [Mixed test obstruction](mixed.md)

**Status.** Candidate on the decision obligation. The intermediate records are [the direct digit test](https://github.com/amcnamara/research-complexity/blob/a86aa40966fe49c1f664b89c537acf1500ec9c8f/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sparse/pure.md), [the full arithmetic cover](https://github.com/amcnamara/research-complexity/blob/b223178a626e14ea9f16771f5b239ce27db34174/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sparse/cover.md) and [the cost of choosing shifts](https://github.com/amcnamara/research-complexity/blob/4a0c34ed4f9b54f445944f2ee61df3a6fc82b051/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sparse/mixed.md). The tests and proofs here are owner checks. Independent review and priority remain open.

## What changes from the earlier results

* [Inclusive square-root slack](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) allows any positive size through a bound. The [sublinear minority algorithm](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) requires only a sublinear number of markings of each sign. We keep one graph at the exact even order and allow a fixed additive deviation from half.
* The [one-isolate construction](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and its [historical review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) concern exact images. The [universal frames](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language), [layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) and [rescaling](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md) fix the actual area polynomial. For arbitrary even sizes we use the [ledger](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md) and the [one-silent-cell geometry](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md). Only the necessary conditions are needed to cover. Assembly of the large shapes is used for the lower bounds.
* [The earlier density proof](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/orders.md#why-the-second-test-works) counts mixed targets by arity and gives a compactness proof of density zero for pure sums. The earlier mixed count saves a logarithm per term over our deliberately simple implementation bound. It is the pure part that needed a rate. [Frame separation](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/separation.md) and the [later projections](https://github.com/amcnamara/research-complexity/blob/72357104fcc0bbcffa59aeff4a95d4d0a25c9083/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/frames.md#projections-of-a-frame) aim to force a specified competitor in a representation. Here we keep every possible area, combine two endpoints per frame and bound a digit sum of the proposed total. No target frame needs to be identified.
* [The high-tolerance obstruction](https://github.com/amcnamara/research-complexity/blob/72357104fcc0bbcffa59aeff4a95d4d0a25c9083/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/cover.md) supplies large compatible counts on the honest residue classes. Its inference of eventual acceptance uses [the analytic sum lemma](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md). That inference is separate from this construction. The inclusion of rejected reduction images in the cover uses only the syntax and nominal counts from the [single](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md), [pair](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/pair.md) and [many-term](https://github.com/amcnamara/research-complexity/blob/72357104fcc0bbcffa59aeff4a95d4d0a25c9083/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/thresholds.md) arguments. Their **hardness** uses the earlier exact detection proofs.

## Primary comparisons

[Dawar and Kopczyński, Theorem 2.4 and Definition 2.3](https://lmcs.episciences.org/4050/pdf#page=4) transfer spectra with partial injections to affine orders at degree three with extra unary predicates. The vote problem has only the varying singleton on an uncoloured graph. An affine simulation alone gives no size test for this vote count.

[Bell, Hare and Shallit, version 1, Theorem 1.1](https://arxiv.org/pdf/1710.08353v1#page=2) characterize when an automatic set is an asymptotic additive basis by nonsparsity and a gcd condition. Here the framed areas have no automaticity assumption. The cover gives an effective upper bound for each fixed number of summands and a direct test on a candidate size. The mixed part allows an additional prescribed quadratic term.

[Cilleruelo and Granville, preliminary version 1, Theorem 1](https://arxiv.org/pdf/math/0608109v1#page=2) give Rudin's bound for the intersection of a $`\Lambda(p)`$ set with an arithmetic progression. Its use for squares there depends on an additional hypothesis. Our obstruction uses a fixed nonzero **difference** between two translated square tests and counts residue incidences of actual passing sequences. It uses neither a bound for arbitrary progressions of squares nor a conjectured estimate.

I searched the shared program and historical records by operation, including semantic retrieval, and inspected the cited evidence. The history index was stale. The offline literature search covered automatic additive bases, sparse sums, squares in progressions and sumsets. The snapshots were S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv of 2026-07. I checked the primary statements above against the online texts.

Both directions of citation search for `arXiv:1609.01789` and `10.23638/LMCS-13(4:6)2017` gave two S2AG citing leads and no S2AG references per identifier. For `arXiv:1710.08353` there were eight S2AG citing leads and no S2AG references. The DOI `10.1090/bproc/37` had three Crossref reference leads and no S2AG identifier. For `arXiv:math/0608109` there was no S2AG identifier or Crossref citing lead. A separate publication identifier for the last preprint remains unresolved. This coverage cannot establish novelty.

## Replay from the repository root

```sh
set -eo pipefail
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sparse
for file in test_pure test_cover test_selection
do
  python3 -B "$d/$file.py"
done
python3 -B "$d/../l2-balance-window/checks.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" --version
for file in Gap Digits Selection
do
  "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/$file.lean"
done
```

The command uses built dependencies with Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. For a single block use `Cover(c, d, L, x, h, residue, X, order=True)` in [cover.py](cover.py). Omit `order=True` for quotient coordinates. The method `intervals()` yields inclusive endpoints in order. The method `contains(value)` checks the same set without generating that list. The reference uses memory for the output sort. The bit bound in [the proof](cover.md#actual-order-output-and-single-queries) allows sequential sorting.

### Executable checks

* [test_pure.py](test_pure.py) compares [the digit code](pure.py) with direct enumeration in 206,592 small cases. It checks 988 staggered profiles with just one available gap, up to 100 terms. These are symbolic positions. On actual large strings the 120 in-range signed offsets all passed, including the short description with long data and the exceptional endpoints. All 40 additional fixed-seed sample integers were rejected. Sampling is only a control.
* [test_cover.py](test_cover.py) compares 131,054 possible syntax inputs across lengths, 24 ordered sum cases and 30,012 shape tests. It checks 42,600 numeric ledger tuples including 816 two-leftover cases. The mixed enumeration agreed at 489 distinct points, including count $P-1$. It checks a direct query with a positive count and no pure option, and rejection of an out-of-scope count $P$. There are 46,250 comparisons of direct and sorted membership across both coordinates and two additional bare-square cases.
* [test_selection.py](test_selection.py) checks the digest of the [clock controls](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py) and uses the literal one-state machine with no rows. All 140,460 unordered pairs checked within their respective blocks and 17,408 triples on two scales gave distinct sums within each test. The residue bound passed 4,455 checks including noncoprime steps. There were 944 nonmatching intersections with distinct difference labels within each comparison and 18 large-side cost checks.
* The [parent checks](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/checks.py) passed on replay, including 41 signed differences for the bounded orbit, 3,279 sign words, 45 projected rectangles with 49,566 cells and 3,843,072 ledger cases. The new finite examples vary small arithmetic parameters. They provide no numerical threshold for the actual compiler and do not construct its graphs.

### Formal coverage

All listed declarations are in `Sparse`. The axiom reports are from `#print axioms`.

| File | Declarations and scope | Axioms |
|---|---|---|
| [Gap.lean](Gap.lean) | `gap` proves existence of the empty interval. `project` derives the two alternatives from the length, divisibility and frame error bounds. | Both use `propext` and `Quot.sound`. Only `gap` adds `Classical.choice`. |
| [Digits.lean](Digits.lean) | `plusOne`, `plusPower`, `aligned`, `block` and `screen` prove the truncated weight bound and the test given the scaled error inequalities. `correction` handles both signs of rounding. | `propext` and `Quot.sound` throughout except `correction`, which uses only `propext`. |
| [Selection.lean](Selection.lean) | `forced` checks the combined collision budget in a rejecting state. `incidence` counts reachable shifts against accepting states and lists. | `propext`, `Classical.choice`, `Quot.sound` |

The encoding inequalities, polynomial estimates, graph geometry, distribution of immediate acceptances, divisor and residue bounds, algorithmic costs and decision implications remain hand arguments or cited premises. There is no end-to-end formalization.

**Adverse cases for review.** Leave the only empty gap at the last cut and use a late first field with a whole-power contribution exactly on the digit boundary. Test a missing-cut piece at the shifted cell counts and an upper rectangle with exactly two vertices left. In the selection argument try a modulus sharing factors with $g$, a very large negative translate and a state that accepts by default but rejects after the first hit. A method choosing shifts from arbitrary input bits lies beyond the lower bound.
