# Dependencies, controls and verification

DECIDE · [Rate equivalence](rates.md) · [Short CLOCK tables](gate.md) · [Decision obligation](../../../../../../OBLIGATIONS.md)

**Status.** Candidate for fresh review. The prediction was that separate storage for the varying scale could keep the two descriptions short enough for a uniform rate. The main falsifiers were the last legal transition and the cost of naming every tape in every initialization row. Equation (4) in [the timing proof](gate.md#preserving-time-exactly) handles the endpoint. Equation (5) there accounts for the repeated tape fields. The exact scale factor for subtraction is [equation (6)](rates.md#from-mixed-to-one-deadline). The result compares observables. It does not give any of the estimators whose existence is compared.

## What changed

* The [earlier two-table argument](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/isolate.md#effect-on-additive-error) proves a fixed-description limit on compact ratio intervals. Its [moving-parameter controls](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/uniform.md#why-the-direct-subtraction-has-narrower-uniformity) show how a whole population can fit within a vanishing mixed error under those weaker quantifiers. Here a common inverse-polynomial rate is available. The scale is prepared from the binary deadline exponent before the data are touched. The [previous exact charge lemma](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/Delay.lean) applies to an arbitrary preparation duration.
* The [linear table for a fixed seed](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax) uses many address tapes to store a word, then runs a fixed interpreter. Here the growing source itself has arbitrary tapes and state numbers. Each original row must retain its transition charge. The [one-deadline comparison](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#exact-comparison-of-deadlines) permits a large fixed compilation for each scale. A bound uniform in the size of that compilation is needed for this rate.
* [Mixed totals and batch placement](https://github.com/amcnamara/research-complexity/blob/7a8ec2e40dd724bdea53082bfa275ed605f4f07a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/census.md) supply the empty quarters and position error. [The unary grammar and short-history bounds](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md) supply the summable mass and the charged exact part. Interpolating the two clipping bounds quantifies the loss in both directions. The [independent prefix review](https://github.com/amcnamara/research-complexity/blob/0a160719bf12b336cfb2687c16a046ca151ffdef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-prefix/review.md) concerns a fixed power saving in the horizon. A fixed power of the logarithm here does not meet that premise.

## External comparison

[Goldsmith, Ogihara and Rothe, Theorems 3.4 and 3.5](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=11) relate exact length censuses for polynomial-time and nondeterministic polynomial-time languages to unary counting classes. Compare the [preprint](https://arxiv.org/abs/cs/9809002) and [publication](https://doi.org/10.1006/inco.1999.2810). Here a word with several accepting histories contributes once. We compare two additive precision scales with overlapping deadline exponents and a growing range of descriptions.

[Costa, 2012, Section 5, pp. 144–146 and Figure 12](https://revistas.rcaap.pt/boletimspm/article/download/3873/2912#page=24) gives a three-tape witness for the time constructibility of $`2^n`$ as a function of input length. In this argument the exponent is a parameter **inside** the table. It suffices to build the marks in $`O(2^a)`$ time because the actual elapsed time is credited exactly. The price in this unary description format and preservation of all shorter deadlines are additional requirements.

I checked pinned project evidence, program and paper semantic searches and the offline academic graph for exact delay, time constructibility, unary table length, census and clocks. The snapshots included S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and July 2026 Crossref-to-arXiv links. I checked reference and citation records under the census preprint and DOI, Costa's corpus record and [Kobayashi's DOI](https://doi.org/10.1016/0304-3975%2885%2990015-5). The local S2 graph restricts citing years to 2020 onward. It gave no outgoing references for these records and no citations for Costa. I could not verify the full Kobayashi text from that link. No clock theorem from it is assumed. The searches leave priority open.

## Adverse controls

1. A two-state table with one row reading and writing blank and staying on every tape can have $t$ identical blank work tapes besides its input. Its unary size is $`5t+18`$. Including every tape in every digit row would charge $`\Omega(tL)`$, already too large at $t=a$ growing without bound. These work tapes reduce to a single column. This example challenges the listing, independent of how easy the table is.
2. With the same $`D=2^b`$ and source time $`t=2^a`$, a final tick after acceptance would lose the target. Using the same bin length for unequal new description sizes changes the budget. Both mistakes were tested. An immediate acceptor checks that the entire shorter population still cancels.
3. The [scaled square control](https://github.com/amcnamara/research-complexity/blob/9ba0de6dc8b9d50cc00623363709273bf118bdf2/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#why-bounded-treewidth-cannot-supply-infinitely-many-square-witnesses) is decidable by scale divisibility, exact square comparison and the allowed small-root convention, with counting the input charged. A polynomial unary decider for any fixed spectrum also gives exact batch output by repeated decisions and cumulative addition in time polynomial in the horizon. This is consistent with all implications above. No cost of witness construction is charged to a size-only decider.

## Checks and limits

[arithmetic.py](arithmetic.py) uses synthetic columns, supplied event times and integer population bounds only. It checked 4,352 column inequalities and 280,584 timing cases including 10,450 exact earlier endpoints. All 780 aligned bin pairs agreed. Deliberate failure to adjust the second length gave 741 errors. At $`\epsilon=1/2`$ it checked 536 bins, including 437 in the large-description case, 99 with a long tail in the small-description case and 143 covered residual terms, five exactly at the deadline endpoint. The illustrative slowdown in the script checks the allowed interval of setup times. It does not certify a concrete compiler. No acceptance search is implemented.

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the following. All ten `#print axioms` outputs use `propext` and `Quot.sound`. The declarations `columns`, `isolate`, `full`, `mass`, `clipped` and `longDeadline` also use `Classical.choice`.

| File | Formal coverage |
|---|---|
| [Columns.lean](Columns.lean) | Distinct column charge given the binary codes and summed lengths, and the symbol product inequality. |
| [Gate.lean](Gate.lean) | Under the exact timed relation and start bounds, all earlier deadlines, the start exclusion and the two-bin identity counting existential word indicators. |
| [Weights.lean](Weights.lean) | Capacity of a length prefix, its squared normalized bounds for the two tails and the arithmetic condition for a large data length. |

The table realizations, duplication of heads, digit expansion, exact machine costs, input and output accounting, limits and analytic interpolation are hand proofs. The batch application assumes the graph image. The next independent test should check the new table lengths in the literal unary grammar, all simultaneous quantifiers and the two distinct losses from description length in (6) and (8).

Replay at the repository root with the pinned dependencies.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate
python3 -B "$here/arithmetic.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Columns Gate Weights; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
