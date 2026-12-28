# Verification and comparison for many scheduled areas

[Decision statement](result.md) · [Upper obstruction](cover.md) · [Isolation](frames.md) · [Widths and graph accounts](thresholds.md)

**Status.** Candidate on the balance obligation. The three intermediate records on main are [the common obstruction](https://github.com/amcnamara/research-complexity/blob/c6bb01d52f6c5f232898320e037e920ec7fb55d8/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/cover.md), [the separated auxiliary frames](https://github.com/amcnamara/research-complexity/blob/325ab7b91f5b6aba2b4953d37d26dbc8c02aa708/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/frames.md) and [the width tests](https://github.com/amcnamara/research-complexity/blob/f4620711628de57cbaa5b3a15fee7f10d4809c1c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many/thresholds.md). The computations below are owner checks. The new implications and their analytic dependency remain for independent review.

## What changed

* [Inclusive slack](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) permits smaller orders, and the [sublinear minority review](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) treats a growing threshold on both signs. Here the shortfall is fixed before input and every singleton uses the prescribed order and the same edges.
* The [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/corner.md) and [original review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) treat exact images. The [clock layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) supplies the fixed test under that premise. Here we use the [full rescaling](https://github.com/amcnamara/research-complexity/blob/589d3badbb4d5987639004314620ca7bb60839bd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-scale/block.md), [ledger](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/ledger.md) and [one-failure geometry](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/geometry.md) at the new orders. The latter includes the missing-cut certificate and the treatment of leftover vertices.
* [The previous frame estimate](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/separation.md) handles up to three terms on the unscaled schedule. The [earlier threshold](https://github.com/amcnamara/research-complexity/blob/849eff792ce6774bce58349cb271bc1eb1e2d469/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-threshold/result.md) also concerns that schedule. [The fixed-pair argument](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/collision.md) excludes two competitors by one empty interval and a constant coefficient. A proper upward rounding and a dropped term can coexist for larger counts. The new proof budgets marks over several intervals so that the first projection has at most three available marks, even with arbitrarily many initial competitors. The power-of-two case uses descent.
* [The previous comparison](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/shifts.md) covers counts one and two. The new upper bound handles growing compiler-dependent counts, both neighboring choices of damaged cell count and the extra congruence at three. It depends on [the mixed-sums proof](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/supply.md) only to infer eventual coverage from a large compatible count. We do not infer representability for smaller counts. The finite tests used for detection proceed by necessary conditions on every possible competing graph.

## Primary statements and coverage

[Dawar and Kopczyński, Theorem 2.4](https://lmcs.episciences.org/4050/pdf#page=4) and the [version 4 preprint](https://arxiv.org/pdf/1609.01789v4#page=4) encode partial injections at affine orders in bounded-degree spectra using additional unary predicates. Here we keep the uncoloured sentence and count marked vertices. [Bell, Hare and Shallit, version 1, Theorem 1.1](https://arxiv.org/pdf/1710.08353v1#page=2) characterize asymptotic additive bases of automatic sets using nonsparsity and a gcd condition. We have no automaticity hypothesis and require precise individual arities and a prescribed damaged piece. [Nathanson, version 2, Theorem 1](https://arxiv.org/pdf/math/0302091v2#page=6) constructs sets of integers realizing prescribed representation functions with finitely many zeros. In the present problem the ambient summand set is already fixed. The target index must appear even against arbitrary framed competitors, with no freedom to delete any from that set.

**Priority open.** I searched the shared program and history index, including semantic retrieval where available, and checked the source records and the above primary statements. Queries concerned mixed sums of accepted squares, isolated binary frames, bounded degree spectra, automatic additive bases and representation functions. The shared history was stale and some searches were lexical only. The offline graph reported S2AG CS v2 of 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv of 2026-07.

Both directions were queried for `arXiv:1609.01789` and `10.23638/LMCS-13(4:6)2017`, with two S2AG citing leads and no S2AG references. For `arXiv:1710.08353` there were eight S2AG citing leads and no S2AG references. The DOI `10.1090/bproc/37` had three Crossref reference leads and no S2AG identifier. For `arXiv:math/0302091` no S2AG identifier or Crossref citations were found. I did not resolve a separate journal identifier for the latter. These are incomplete discovery sources. I used the indicated preprint versions for the two additive comparisons.

## Replay from the repository root

```sh
set -eo pipefail
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-many
for file in cover framechecks criterion
do
  python3 -B "$d/$file.py"
done
python3 -B "$d/../l2-balance-extra/checks.py"
python3 -B "$d/../l2-balance-window/checks.py"
python3 -B "$d/../l2-balance-window/arithmetic.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" --version
for file in Cover Marks Ledger Widths Interval
do
  "$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/$file.lean"
done
```

Use Lean 4.19.0 and built dependencies with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`. The declarations below use `#print axioms`. In this table the basic pair means `propext` and `Quot.sound`. The third axiom when present is `Classical.choice`.

| File | Verified statement | Axioms |
|---|---|---|
| [Cover.lean](Cover.lean) | `place`, `cover` give a count on either grid in a legal interval | Basic pair and choice |
| [Marks.lean](Marks.lean) | `firstBudget` bounds the first cut, `noPair` excludes a power-of-two difference | Basic pair for the first, also choice for the second |
| [Ledger.lean](Ledger.lean) | `clean` eliminates two cell counts, `bounded` handles the lost cuts, `upper` and `direct` account for isolates | Basic pair for `clean`, also choice for the others |
| [Widths.lean](Widths.lean) | `shrink` and `select` establish the width choice, `cost` and `costLower` transform both charges | Basic pair for the first two, also choice for the costs |
| [Interval.lean](Interval.lean) | `table` checks every missing residue, `interval` excludes the upper hit under divisibility by 1085 | None for the table, basic pair for the interval |

The graph extraction, the modular lifts, the mapping of bits to marks, the complete projection argument, the translated quadratic-character estimate, the mixed-sums analysis and the complexity implications are hand arguments or cited premises. No formal end-to-end graph or asymptotic theorem is claimed.

* [cover.py](cover.py) checked 156,250 placements and 102,960 lifts and accounts. It spans both rows, both directions and all three residues of $L$ modulo three. Testing a nominal count different from its small representative exposed the need to vary the class of the square argument when $`L\equiv2\pmod3`$.
* [framechecks.py](framechecks.py) checked 3,435 first projections, 390 rounding cases, 108 symbolic schedules and 960 payload choices. It imports the [clock controls](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py) after checking their digest. Sixteen malformed fixtures, the inclusive endpoint and the zero-transition halt are included. The large lengths are symbolic. The tests on actual strings use smaller independent parameters.
* [criterion.py](criterion.py) checked 42 residue exclusions, 11,256 feasible clean tuples, 42,744 possible numerical missing-cut tuples and 3,294 direct passes. It compared the unrearranged vote and vertex tests to the width rules over 91,728 choices. Both values occur at the exceptional widths. The counts vary toy parameters and the small-orbit cap independently. They test arithmetic and give no implementation-specific verdict.
* The [fixed-pair checks](https://github.com/amcnamara/research-complexity/blob/c91c16f417267f047e6d7379c0cd4babaa4092a0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-extra/checks.py), [parent geometry checks](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/checks.py) and [parent arithmetic checks](https://github.com/amcnamara/research-complexity/blob/8cbbbe11213db46074a2997a0a4c9fb00403c590/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-window/arithmetic.py) passed on replay. This includes the period certificate for 41 signed differences, 45 projected rectangles, 3,843,072 relaxed count tuples and 323,700 rectangle budgets.

**First adverse tests for review.** Try to spend four marks before the first cut with a dropped extra competitor at the last cut. In the alternative where every term survives, check the residue at height zero for the shift by one. Then compare widths two and three at $`y=1`$, and test a large nominal count differing from the small representative modulo three. For the first open case check whether a positive residue with $`1\le s\lt s_0`$ yields actual lower representations on the rejecting padded family. A result about unrestricted even orders needs a separate argument once these scheduled families pass.
