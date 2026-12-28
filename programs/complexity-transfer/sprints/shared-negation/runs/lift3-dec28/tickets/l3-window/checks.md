# Verification and comparison for the shared affine computation

The [upper bound](proof.md) is a hand derivation. The estimate for all orders works on every supplied host satisfying the specified cut. I use no hardness assumption. An independent review of the new construction remains open.

## Replay

Run from the checkout root with Lean 4.19.0 and the sibling Mathlib build at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
d=programs/complexity-transfer/sprints/shared-negation/runs/lift3-dec28/tickets/l3-window
python3 -B "$d/replay.py"
export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
(cd lean && "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$d/Window.lean")
node graph/github_math.cjs "$d/proof.md" "$d/checks.md"
```

[Window.lean](Window.lean) verifies the maximum over allowed guesses and the true and false inequalities in (2). The child assumptions only apply at the actual bin score. It also checks the exterior threshold update, uniqueness and equality transfer, an abstract rank comparison given strict loss and preservation, and saving seventeen from the 32-cycle cut at width eight. The axiom reports for `accept`, `reject`, `unique`, `sameRank` and `budget` use `propext`, `Classical.choice` and `Quot.sound`. Those for `parent` and `outside` use `propext` and `Quot.sound`. This leaves the bin graph, linear algebra, application to the host and gate estimates to the hand proof.

[replay.py](replay.py) uses one bit of a Python integer per raw word. It builds gates on all local point flags for dimensions one and two. It forms affine hulls, sums dimensions, selects a window with one NOT per level, and computes every offset. It compares the answer with direct enumeration of assignments for a fixed affine relation at each dimension. Each run includes all subsets of every local list, including empty ones. For the finite control it projects **truth tables** using signed local membership, checking both rails on matched live words. This avoids presuming a particular elimination implementation and incurs an exponential price at that step. The cubic elimination used in the asymptotic argument is separate. Arbitrary input complements are used only in the diagnostics. No assertion on the physical graph is inferred from the examples.

| Local dimensions | $g$ | Words per choice of parent | Accepted | NOTs | Terminals |
|---|---:|---:|---:|---:|---:|
| Six ones | 1 | 4096 | 375 | 2 | 6 |
| Six ones | 2 | 4096 | 375 | 2 | 15 |
| 2, 1, 1, 2, 1 | 2 | 16384 | 4239 | 2 | 10 |
| 2, 1, 1, 1, 1, 1 | 3 | 16384 | 2367 | 1 | 20 |
| Seven ones | 5 | 16384 | 1233 | 1 | 21 |
| Eight ones | 7 | 65536 | 4113 | 1 | 8 |

Every output agreed with direct feasibility for both first and last incoming edges in the recorded order, 245,760 word evaluations in total. The replay checks the node counts and the selector depth. The two choices need not differ at every node.

## What changed

* [Kardeş v1, Lemma 5.1 and Theorem 5.2, p. 10](https://arxiv.org/pdf/2612.00464v1#page=10), submitted 30 November 2026, already gives arbitrary **fixed** savings for polynomial-size increasing families if the polynomial can depend on the saving. That proof uses restricted negative literals. Its estimate does not give a uniform degree for growing intervals.
* [Lift2 rank construction](https://github.com/amcnamara/research-complexity/blob/0a2da9124592e0ddc1f568b36a2af4256162a328/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-170342-rank-budget.md) supplies the local affine hulls, rank and shared choice of interval. Its price for $`g+1`$ ranks is $`O_g(P^{g+3})`$. The [split review](https://github.com/amcnamara/research-complexity/blob/de55634e3846fbf18b511be095f06b05d4f2645f/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-check-split/review.md) supplied the cut and sixteen at eight. The [earlier seventeen](https://github.com/amcnamara/research-complexity/blob/76ade5f30716fcf83726aa5f753b6155c06051d0/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/reports/2026-12-27-174842-hour-three.md) used a subsequence at that cap.
* Lift2 [residue masks](https://github.com/amcnamara/research-complexity/blob/75750e6b5bf25d6d545066215361fe927c9c09ee/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/residues.md) recover outside signs away from up to $g$ blocks. The [mixed test](https://github.com/amcnamara/research-complexity/blob/685558f9f1265721a25f2ae2574cf9103f21e98e/programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-odd-test/blocksize.md) compresses an instance by a quotient with signed access outside a prescribed block. Here a threshold over certified bin weights combines all omissions, and the same projected equations are passed down one incoming edge per union at every scale. This pays the original-order cubic price only near the root. There is no assumption about predicting signs from an erased word.
* I searched program and history records, including semantic results, using weight intervals, windows, deletion thresholds, residue masks and inversion complexity. I checked the indexed primary Kardeş text, the [current submission record](https://arxiv.org/abs/2612.00464), public searches for monotone circuits on consecutive layers, and both citation directions under the arXiv and DOI spellings. The local index reports partial S2AG CS data dated 10 November 2026, Crossref links through July, arXiv changes through 25 December and selected further updates. Five OpenAlex citing titles appeared in the 26 December record, with no resolved S2AG references. The [Beimel–Nir multislice report](https://eccc.weizmann.ac.il/report/2026/213/) had a search abstract concerning formulas over multislice gates but the primary site returned maintenance. I have no complete edition or priority check. These searches do not establish novelty.
