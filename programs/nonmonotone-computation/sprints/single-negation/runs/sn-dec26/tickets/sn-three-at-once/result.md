# Simultaneous triples already admit both requested laws

**The two premises are unconditional.** The requested converse in either version therefore has exactly the truth value of polynomial deletion of the last NOT itself. This is a candidate result for [reuse](../../../../../../OBLIGATIONS.md). The unrestricted deletion theorem and its negation remain open.

Use one total increasing answer $`f(x)=H(x,\neg G(x))`$, with positive $H,G$, joint price $B$ in binary gates and one shared NOT. A draw fixes a positive vector before the word or triple. At each pivot, simultaneously replace the three tested raw bits by the zero indicators of their signals evaluated on the original word. Count success pointwise by equality of the old and new guard. Allow arbitrary nonuniform redesign and support. Pay once per physical gate, with inputs, constants, wires, depth and fan-out free. Universal polynomial bounds use one polynomial in $`N+B+1`$.

| Pointwise success on every pivot and triple | Result for sufficiently large $N$ |
|---|---|
| $`1/2+1/N^2`$ at polynomial mean cost | [An explicit law](ordered.md) gives at least $`1/2+3/(N(N-1))`$ for all $`N\ge4`$. |
| Any strict excess over half with polynomial support and maximum cost | The same law uses at most $`2N(N-1)`$ draws and $NB$ binary gates per draw. |
| $`1/2+(84+\kappa)/N`$ for fixed $`\kappa\gt0`$ at polynomial mean cost | [Equivalent to polynomial exact deletion](linear.md) by extracting a shared positive decision from an enlarged source. |

## What changes after pairs

In the [prescribed pair comparison](https://github.com/amcnamara/research-complexity/blob/b2c7d06b944ab6ec369ee903c197d216de389709/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-cut-laws/result.md) protecting one endpoint suffices. Here choose two positions in order. For the sign protecting guard zero, test the first cofactor with a growing prefix fixed to one at those positions. At every other position use the second cofactor with that position fixed to zero. The last actual insertion certifies **all** insertions jointly. At guard one, on a fully present triple it suffices that both selected positions belong to it. A single deletion elsewhere is safe. Mixing with the dual gives the first two rows. The [two-control family](controls.md#a-tight-family-for-the-two-ordered-replies) attains this bound for the displayed law and has a cheap perfect redesign.

Exact deletion always gives a perfect law by broadcasting the answer. Since the first two rows hold on every source, proving either converse would now prove exact deletion outright. Refuting either would require a separation. In particular the two rows cannot serve as additional unproved structural hypotheses. Failure of a cut argument alone leaves both implications open.

## How much order survives

* [Two shared endpoints](controls.md). The suggested absent and present triples with forced double changes cannot be ordered on two common endpoints with both images preserving both kinds of pivot when a low pivot exists. Even asking for only the respective signs already yields an exact predictor by one frozen cofactor.
* [One shared endpoint](transfer.md). Order the images for different triples sharing just one endpoint. A majority conflict there forces an edge meeting every marked edge in one of two graphs. Pair markers and the elementary intersecting bound give the first transfer at inverse square root advantage.
* [Linear number of added inputs](linear.md). Use line triples and share each direction bit across both controls. Every endpoint graph is a matching. With $M$ tags and $n$ seed bits the raw length is $`N=n+(7M-1)/2`$. The loss in positive prediction is at most $`24/(M-1)`$. At the stronger success in the last row, [the cost bound (8)](transfer.md#predicting-on-the-seed) includes all amplification gates, one cheap fixed list and one continuation. The list depends on the source alone.

**Next decision.** Seek a universal law at inverse linear advantage or reduce the prediction loss below this scale. A smaller loss needs control of conflicts across endpoints beyond the individual matching count. Audit the compulsory use of the same vector on both projections and the conditional split count first. The construction and the transfer leave a gap in the order of the advantage. They establish no lower bound against arbitrary positive redesign.

## Comparison and attribution

The [pair replies](https://github.com/amcnamara/research-complexity/blob/49b3e588e7c0e8241f9cc8b35f9ed10fbb80b09e/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-all-pairs/transfer.md) and [two signs in one source](https://github.com/amcnamara/research-complexity/blob/b94c8dde58a4333e0ce430f9dbae0533cf80c0b6/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-counted-inputs/projections.md) are prior ingredients. The ordered prefix handles the extra simultaneous move. The [supervisor's extension](https://github.com/amcnamara/research-complexity/blob/5e3bccc49129fc7388707c00e3a7325e7fa1f55b/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/ordered-sets.md) builds on the first publication of [the triple law](ordered.md). It handles all sizes up to $k$ at once without clipping and compresses the choices for $`k\le N/16`$. The [clipped variant](controls.md#larger-fixed-sets) here is only a separate verification of the prefix idea.

The intersecting step is the pair case of [Erdős, Ko and Rado](https://www.renyi.hu/~p_erdos/1961-07.pdf#page=1). The [line construction](linear.md#line-triples-and-shared-markers) uses classical affine lines. The source-specific claims here concern how the two projected majority tests interact and how many raw inputs and gates they require.

[Blais et al., Theorem 1.1](https://cs.uwaterloo.ca/~eblais/assets/pdf/few_negations.pdf#page=3) concerns alternation and monotone components without the required deletion size guarantee. [Kardeş v1, Theorem 5.2](https://arxiv.org/pdf/2612.00464v1#page=10) gives fixed savings from a logarithmic budget for monotone families in P/poly. [Corollary 6.4](https://arxiv.org/pdf/2612.00464v1#page=14) needs a separate threshold hypothesis. The [Cslib transfer](https://github.com/cslib-community/cslib-frontier/blob/377e003c2f0a2316cacab66131eab604dc40ad76/CslibFrontier/Computability/Circuit/Boolean/NegationTransfer/Transfer.lean#L18-L29) permits a nonmonotone output. None supplies a size bound here for removing the last NOT from one increasing answer.

**Priority remains open.** The search included shared semantic history, academic metadata and primary statements on few negations, simultaneous changes and intersecting families. The partial CS S2AG v2 snapshot of 10 November 2026 covers citing years from 2020 and abstracts from 2018. Crossref to arXiv coverage runs through July 2026 and arXiv metadata through 25 December 2026. The local reference and citation probes found zero outgoing and twelve incoming records for [the Blais et al. preprint](https://arxiv.org/abs/1410.8420). Its [published DOI](https://doi.org/10.4230/LIPIcs.APPROX-RANDOM.2015.512) and the Kardeş preprint lacked a local S2AG resolution. Edition coverage is incomplete.

## Reproduction

Run from the repository root with Python 3.10 or later, Lean 4.19.0 and the pinned sibling math checkout.

```sh
d=programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-three-at-once
python3 -B "$d/triples.py"
python3 -B "$d/projections.py"
set -eo pipefail
ev="$PWD/programs/nonmonotone-computation/sprints/single-negation/runs/sn-dec26/tickets/sn-three-at-once"
(
  export PATH="$HOME/.elan/bin:$PATH"
  cd ../math
  test "$(git -C .lake/packages/mathlib rev-parse HEAD)" = c44e0c8ee63ca166450922a373c7409c5d26b00b
  test -z "$(git -C .lake/packages/mathlib status --porcelain --untracked-files=no)"
  export LEAN_PATH="$(env -u LEAN_PATH lake env printenv LEAN_PATH | tr ':' '\n' | grep -v '^\./\./\.lake/build/lib/lean$' | paste -sd ':' -)"
  for file in Replies Overlap
  do
    lean -t0 -DwarningAsError=true -j 2 --root="$ev" "$ev/$file.lean"
  done
)
```

* [triples.py](triples.py) enumerated 571,684 compatible four-bit cofactor and guard choices with increasing answer, checking 179,950,080 tests across the two rules. It checked 990,000 tests on the tight family and numerical event bounds through 2048 positions for tested sizes up to 13 in the applicable range.
* [projections.py](projections.py) checked line incidence through 81 points, all 1,536 projected words and 8,748 cross orders at nine points, and the residual bound on 33,856 graphs. It also exhausted the allowed matching markings at nine points.
* [Replies.lean](Replies.lean) verifies the two pivot implications under the stated events and the image duality. [Overlap.lean](Overlap.lean) checks majority intersection, the disjointness alternative, the intersecting and matching counts, and the prediction arithmetic. For the first count label each graph separately with a common index set, giving the two leftover vertices the same labels. The matching bound applies separately to each side even with unequal orders. The printed axioms are contained in `propext`, `Classical.choice` and `Quot.sound`.
* Uniform probabilities, gate costs, projections in general dimension, the sampling argument and nonuniform amplification remain hand proofs. No independent verdict has been obtained.
