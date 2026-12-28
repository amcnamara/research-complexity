# Checks on the full-rank comparison

The [linear guest](rank.md) at `f42e7f25477773bc7721ce5aafc037df31ffdc39` and [published columns analysis](bases.md) at `71465bd935efcdfcddaec5341b0a74065b52b81e` are hand proofs using external results. The Lean checks below are new and have no independent review.

## Scope of the formal checks

* [Gate.lean](Gate.lean) models a list of binary AND/OR gates with two input wires per gate. Each wire may be an input predicate or any earlier value. One gate can feed arbitrarily many later occurrences. Constants can be inputs. `RankSource.directed` bounds a directed error on the output by summing over gates once, using only errors with no previous discrepancy in that direction.
* `RankSource.shortTerm` applies the two directions separately. It uses only monotonicity, finite subadditivity and the mass of the empty event for each law. Its inputs include the approximating values, the estimates on local losses and gains, and the width and DNF description at the output. A strict surplus of true acceptance over total loss implies that the final DNF has some term. If each such term has mass at least $`\tau`$ on the second law, true acceptance plus total gain there must reach $`\tau`$. This proves the contradiction without a distributional lower bound on the advantage of every DNF.
* [Margins.lean](Margins.lean) checks the arithmetic supplying both strict inequalities. For $`B=2^w`$, $`w\ge2`$ and $`m\le B`$ gates, the per-gate budgets are $`2/B^{15}`$ and $`2w/B^{90}`$. The positive probability is at least one half and $`2^{-r}\le1/B^2`$. The theorem `RankSource.margins` uses $`\tau=1/B`$, so even that weaker short-term probability suffices. Here $m$ counts gates, independent of how the field length is named in the proof.
* `RankSource.swapStep` checks the weighted two-coordinate product inequality used in [the exchange](bases.md#sample-an-entire-basis-with-small-containment-probabilities). `RankSource.transfer` checks the scalar contradiction for $`2^w\lt D`$, $`D+1\le rs+r`$, $`s\le P^8`$ and $`r(P^8+1)\le2^w`$.

Probabilities used in these statements may be rational. Both uniform sampling and swap rounding starting with equal rational weights have finite rational laws. The code does not construct those laws. Independence, the distance and encoder arguments, existence of exchange partners, the local compression lemma and its conversion to the two per-gate budgets, the circuit realizing rank, placement, the host projection, and the asymptotic calculations remain outside these formal checks. No claim about their formalization follows from the printed axioms. In particular the Lean statements in [Sheshadri's own Section 13](https://arxiv.org/pdf/2608.07611v2#page=34) were not imported or replayed here.

## Replay

From the checkout root with Lean 4.19.0 and mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`, already built locally, run

```sh
ticket=programs/complexity-transfer/sprints/beyond-monotone/runs/lift2-dec27/tickets/l2-rank-source
node graph/github_math.cjs "$ticket"/*.md
(
  export LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)"
  cd lean || exit 1
  for file in Gate.lean Margins.lean
  do
    "$HOME/.elan/bin/lean" --trust=0 -j 2 -DwarningAsError=true "../$ticket/$file" || exit 1
  done
)
```

Both files passed. `#print axioms` reported `propext`, `Classical.choice` and `Quot.sound` for `directed`, `shortTerm`, `swapStep` and `margins`. It reported `propext` and `Quot.sound` for `transfer`.
