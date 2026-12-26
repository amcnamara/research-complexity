# CHECK verdict on amplification for arbitrary trees

**Confirmed.** I reviewed [equation (1) of cr-width](https://github.com/amcnamara/research-complexity/blob/b3668b1cb35d9da71248c3bd95af031a2cac651c/programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-width/amplification.md#statement) at `b3668b1cb35d9da71248c3bd95af031a2cac651c` for the [robust obligation](../../../../../../OBLIGATIONS.md). The three pinned files were unchanged at review. This verdict excludes later applications and the separate December 23 argument.

For $s$ independent copies of the finite control and payload law, times any independent remainder, the two assumed **mean squared** gaps imply

```math
 (1-\mathrm{TV}(P,Q))^2\le A(P,Q)^2\le M e^{-s\gamma},
 \qquad
 \gamma=\min\{\alpha/4,\beta/\max(1,8\ln(W)/\alpha)\}.
```

Here the split bound is $`\mathbb E\|B_C\|_{\rm op}^2\le e^{-\alpha}`$ for each nontrivial split, and the rooted bound is $`\mathbb E a_U(C)^2\le e^{-\beta}`$ for each fixed rooted topology. The virtual widths and the extra rooted output dimension are at most $W$, with that leg counted toward maximum degree three. Each of the $M$ complex scalar amplitudes can use its own tree, phases and leaf order. The sum of squared moduli has positive mass and no free internal discards. TV is half the whole-law one-norm. In particular error at most $`\delta\lt1`$ requires $`M\ge(1-\delta)^2 e^{s\gamma}`$. There is no cost for coordinating trees in this argument.

## What was tested

During the earlier partition ticket I saw the sprint overview, historical tree reference, previous width summaries and the same-witness discussion. I had no known exposure to this parent proof before freezing the new test. I recorded the deepest-hull and two-child cut route before opening the pinned files. That route coincided with the parent, so I also checked the exponent with a [one-edge postorder construction](proof.md), projection on the complex column space and direct unnormalized recursion.

* **Small packing.** In the pinned proof every removed hull contains the chosen top, by comparability of the two ancestors of an intersection point. At this nonleaf it uses at least two directions and so crosses at least one of the two child edges. Cutting them at every chosen top separates at least one leaf pair per copy into different components. One coloring hits at least half the pairs by averaging, including repeated pairs. Thus rank costs at most $`W^{2k}`$ for $k$ selected hulls. The independent construction splits at least $`(s+k)/2`$ copies using only $k$ edges. In either calculation the coloring is fixed before observing controls.
* **Large packing.** No future selected hull can meet the current descendant cone. It would pass through the top or have a deeper top at the moment of selection. Fixing omitted and earlier variables leaves one external bond. The future map may have rank greater than one, but its range has dimension at most $W$. Taking coordinates on that range or taking the positive square root of its Gram matrix preserves the required marginal. The rooted topology does not depend on earlier values or on the control.
* **Where the argument stops.** [The controls](controls.md) exhibit a width-two comb with rank four if exposed in the wrong order, and a control-dependent change of tree that would defeat the conclusion. For the latter example the maximum fixed-tree mean squared affinity is $`3/4`$, while the mean after adaptive tree selection is one. Neither violates the statement. There is no unsupported implication inside the assigned inequality. For a growing-width application one still has to prove the two uniform gaps at the relevant widths and compare $`s\gamma`$ with $`\ln M`$. No such estimates are inferred here.

## Verification and replay

The [Lean file](Prefix.lean) proves `Prefix.suffix` from local bounds at every prefix and `Prefix.control` from the per-fiber bound and norm budget. Both allow zeros. At trust zero both print only `propext`, `Classical.choice` and `Quot.sound`. The parent's `ForestCut.half` replay printed `propext` and `Quot.sound`. The tree constructions, passage to rooted laws, matrix arguments, independence and assembly of the rate remain hand proofs.

The [independent Python tests](check.py) passed for 330,018 plane tree and grouping combinations, 948,946 cut choices, two 24-leaf extremes, the order and control examples, four complex phase tests and 48 mixture and threshold cases. These are finite diagnostics. The pinned replay passed 945 and 10,395 trees, 156 complex tests and 121 reweightings plus its suffix check.

Run from the repository root with Python 3.13, NumPy 2.3.4, Lean 4.19.0 and sibling mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
base=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets
pin=b3668b1cb35d9da71248c3bd95af031a2cac651c
git show "$pin:$base/cr-width/forest.py" | python3.13 -B -
git show "$pin:$base/cr-width/ForestCut.lean" | (cd lean && ~/.elan/bin/lean --stdin --trust=0 -DwarningAsError=true)
python3.13 -B "$base/cr-amplify/check.py"
file="$PWD/$base/cr-amplify/Prefix.lean"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$file")
```

## Attribution

[Ye and Lim, Tensor network ranks, v2, 9 February 2019, Lemma 8.7 and Theorem 8.8](https://arxiv.org/pdf/1801.02662v2#page=25) treat edge flattenings of a specified tree tensor. The multi-edge upper bound here follows directly by expanding indices. Marosi's working manuscript at `1398572286ba53182f5d6f6faf85c02f4cd7df15` has the [amplitude-rank affinity estimate](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/04-affinity-across-an-interaction-cut.tex) and [different trees in a mixture](https://github.com/Mapika/parity-methods/blob/1398572286ba53182f5d6f6faf85c02f4cd7df15/preprints/Fast-parity-sampling-and-the-limits-of-structured-distributional-approximation-December-14-2026/build/sections/05-approximation-with-different-variable-trees.tex) for a Gibbs interaction cut. That comparison charges circuit gates against treewidth. The [earlier permutation check](https://github.com/amcnamara/research-complexity/blob/7df678544604025dcfa2670b9ef3e3c380dc0e4d/metrics/information-dec20b/j20-check-free-order.md#conditional-losses) already uses conditional reweighting and a projector for copied pairs.

I checked the local program and historical index, the indexed Marosi source, the Ye–Lim primary text, paper vectors and partial citation lists (S2AG CS 10 November, arXiv updates and selected OpenAlex records through 23 December 2026). The reference coverage is incomplete. No priority or external application claim follows. Retain the amplification implication separately from any proposed source of the two gaps.
