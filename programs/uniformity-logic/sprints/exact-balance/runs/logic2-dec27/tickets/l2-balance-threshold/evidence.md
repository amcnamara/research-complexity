# The remaining arithmetic question and checks

[Result and reduction](result.md) · [Control lengths](schedule.md) · [Four-term proof](four.md)

## Where the threshold proof stops

Let $M=c-1$. To make $M$ sharp as an eventual all-yes tolerance on scheduled orders, it suffices and is necessary to have arbitrarily large rejecting indices with no representation by two through $M$ accepted areas. Excluding such representations at **every** rejection on a complete padded slice would give the stronger complexity conclusion there. Neither assertion follows from the corner construction alone.

Here is the first missing step for the padding argument. Use [the same notation](four.md), increasing $B$ so that $`2^B>(M+1)(C+p)`$ and requiring $`L\ge T^{[3M+1]}(N)`$. Keep the seven earlier intervals for the input length. As $M$ is fixed, this still costs linear output length. Suppose there are $r$ summands with $`5\le r\le M`$. At most $3M$ marks obstruct the fine intervals. Choose an empty one and round as before. The error in leading powers is at most $`(M+1)(C+p)S_0R^k\lt Q^p`$. Thus with $I$ the positive survivors and $J$ the dropped positions we must have

```math
H^p=\sum_{i\in I}u_i^p,\qquad 3\le |I|\lt r,\qquad \Delta=\sum_{i\in I}(u_i^p-h_i^p)\ge ZQ^k=2^B R^k .
```

Indeed a single term would disagree at a delimiter and two violate Fermat's Last Theorem. All exact survivors already give too much by strict decrease of $`F(y)/y^p`$, even before adding any dropped terms. At least one survivor therefore rounds strictly up. If nothing drops, this change outweighs all lower terms, so $J$ is nonempty. Both arguments use positivity of the original heights.

Put $`E_F(y)=F(y)-y^p`$. The dropped terms would have to satisfy

```math
\sum_{i\in J}F(h_i)=\Delta+E_F(H)-\sum_{i\in I}E_F(h_i)\in [\Delta-MCR^k,\ \Delta+CR^k].
```

**Missing sufficient premise.** For targets on this strengthened slice, rule out sums of the dropped valid areas in that interval for the surviving endpoint equations and actual mark constraints above. This version can be tested without any acceptance assumption. For the sharpness question alone it would suffice to rule out equality with the indicated correction for accepted summands at unbounded rejecting targets. An intersection with the interval by itself would give no false positive.

The first new split is five summands with three survivors and two drops, or four survivors and one drop. The original area test modulo four now allows all five indices to be odd. Divisibility of the sum of four squares by four also allows four odd bases. At the coarser precision four units can contribute one modulo three. These residue tests no longer justify the unique survivor and cancellation arguments of the four-term proof. This identifies the lost implications without asserting existence of a mixed solution.

There is **no extra arithmetic conjecture** in either proved result. Simply extending Fermat's theorem to three arbitrary summands would already fail for the example [attributed to Frye, equation (7)](https://mathworld.wolfram.com/EulerQuarticConjecture.html),

```math
95800^4+217519^4+414560^4=422481^4 .
```

This example tests a possible inference at exponent four. It makes no claim about actual frames or the fixed clock exponent.

## Dependencies and attribution

* [The one-isolate review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) and the [clock layout review](https://github.com/amcnamara/research-complexity/blob/3d7716e17bb40eb0935bfe503e2a9d3b9e0b287c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-layout/review.md) delimit the prior compiler and timing premises. The small-deficit law and [the local headless audit](https://github.com/amcnamara/research-complexity/blob/d7797b5d7c0f32a83450ee869a32e83fdced2ed0/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-original/local.md) are also needed for the graph conclusions. The [prior inclusive slack construction](https://github.com/amcnamara/research-complexity/blob/b4173980cd93c3cbe330ade64c3b9e4a1fb37823/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-slack/result.md) allows a size bound. The [minority review](https://github.com/amcnamara/research-complexity/blob/99dcd500cdd93afb29bfef609abd23738844d0ed/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-degree/review.md) covers $o(n)$ votes of each sign. Here the size is fixed and both counts must lie within a constant of half.
* The supervisor proposed testing the period against the consecutive blocks from [the earlier modular obstruction](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/evidence.md). The finite subset recurrence is standard. Compare [To, v1, Theorem 1](https://arxiv.org/pdf/0812.1291v1#page=3) for a stronger progression bound and the correction discussed there. We need only the explicit elementary argument in [the scheduled proof](schedule.md).
* For two positive powers use [Wiles, Theorem 0.5](https://metaphor.ethz.ch/x/2026/hs/401-3005-00L/texts/wiles_1995_paper.pdf#page=7) with [Taylor and Wiles](https://annals.math.princeton.edu/1995/141-3/p02) for prime divisors at least five. Divisibility of the exponent by three or four uses the classical results linked in [the earlier separation lemma](https://github.com/amcnamara/research-complexity/blob/02afaea362bc7ea1a7d1a7ff69cc16492eb2e79a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-sums/separation.md). Each application here has exactly two positive bases on the summand side. The new arithmetic step treats the three surviving powers by exploiting the two length fields.

**Priority remains open.** The comparison used shared lexical and semantic evidence and the original published files. The academic index covered S2AG CS v2 dated 2026-11-10 with citing years from 2020, arXiv 316 through 2026-12-25 and Crossref to arXiv dated 2026-07. Reference and citation queries for arXiv 0812.1291 and DOI 10.1016/j.ipl.2009.06.005 gave the same 18 S2AG citation leads and no indexed references. Exact title search for “three fourth powers” missed the example above. The earlier Annals DOI searches had no S2AG coverage. The preprint supplies the automata numbering. Edition comparison and historical citation coverage are incomplete. The present candidates have no independent review here.

## Verification boundary

[The finite tests](threshold.py) import [CLOCK controls](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/controls.py) after checking their digest. They passed the following controls.

* Four consecutive genuine immediate acceptances and 396 scheduled lengths against a period-four walk constraint with missing time residues. The phase constraint is an abstract test of the argument. No assumption is made about the period of the actual implementation.
* 1,152 even-index valuation checks at $`d=2,3,7`$, including the syntax of a forbidden left boundary move. For $d=2$ an empty input reached valuation five. Discarding the extra factor $i+4$ in that case would give an invalid bound.
* 60 legal choices of description and 480 comparisons of the final power differences at $`d=2,3,4,7,13`$. The deadline tests operate on lengths only. The final comparisons use short fields to isolate the arithmetic step. The program also checks the fourth-power identity above and the residue of four units modulo three.

With Lean 4.19.0 and Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` both files passed with warnings as errors. Each theorem below reports `propext` and `Quot.sound` under `#print axioms`. The last column marks the only additional dependency, `Classical.choice`.

| File | Checked step | Uses choice |
|---|---|---|
| [Schedule.lean](Schedule.lean) | `Scheduled.scheduled` deduces all late scheduled times from the finite orbit and late interval hypothesis | Yes |
| [Schedule.lean](Schedule.lean) | `Scheduled.deficit` checks the vote identity | No |
| [Four.lean](Four.lean) | `TwoScales.threeSquares` and `fineDivisibility` give simultaneous divisibility | No |
| [Four.lean](Four.lean) | `TwoScales.atMostOne` checks cancellation conditions modulo three | Yes |
| [Four.lean](Four.lean) | `TwoScales.closePower`, `compareChanges` and `forbiddenScale` give the final numerical contradiction under the displayed hypotheses | Yes |

The frame interpretation, selection of the two precisions, valuation argument for the actual fields, use of Fermat's theorem, graph semantics and complexity reduction remain hand deductions. The original graph and clock are fixed throughout. For an independent check, focus on the last unary field at empty input, the minimum valuation after one drop, and whether both other terms must remain unchanged at the second precision.

Run from the repository root with built Lean dependencies in the indicated location.

```sh
d=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-balance-threshold
python3 -B "$d/threshold.py"
node graph/github_math.cjs "$d"/*.md
cd lean
export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/Schedule.lean"
"$HOME/.elan/bin/lean" -j1 -t0 -DwarningAsError=true -R "../$d" "../$d/Four.lean"
```
