# Evidence for the two census reductions

DECIDE · [Uniform statements and converse](uniform.md) · [Exact identity](isolate.md) · [Decision obligation](../../../../../../OBLIGATIONS.md)

**Status.** Candidate proof, pending independent review. The prediction was that two length-dependent start delays could exploit the factor of four between adjacent deadlines. The test was whether the two versions could agree at every shorter length even if the last transition were decisive. This works with the exact time $`\max(P+t,Dt)`$ and separate adjustments for the two table lengths. No bits are added to the data. Just adding a delay to a slowed computation loses the last permitted transition.

The converse uses the known charge for short histories, then clips **every** remaining estimate. A fixed number of accurate offsets suffices for each tolerance in the proof. A fixed number chosen once in the computation need not suffice. The tests with growing parameters delimit the guarantee of direct subtraction.

These are reductions between two additive approximation statements for the inner CLOCK test. Neither estimator is constructed unconditionally. No implication from an aggregate prefix error is assumed or proved. The sprint still asks for a size-only decision on the existence of one graph in which exactly half the marks succeed. The permitted error can exceed one, so distinguishing a change at a single word needs a further argument. The next review should check that the delayed tables really charge the original rows on the indicated transitions and that one exponential constant covers both conversions.

## Earlier results and exact dependencies

* The [CLOCK table grammar and deadline](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#one-binary-language) specify the initial word, legal simultaneous moves, acceptance at time zero and acceptance on the last allowed transition. No cost of a graph compiler enters.
* The [short-history bound](https://github.com/amcnamara/research-complexity/blob/aaf0162b402d2512ded54f3cad21c1728e96e53d/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-scale/mass.md#a-polynomial-size-bound-on-all-short-histories) applies here with $`h=\ell`$. Its truncation gives a big-O bound. The new implication uses all remaining lengths and a geometric tail to obtain little-o under the single-deadline hypothesis. The [two prefix intervals](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#two-long-intervals-of-prefix-arguments) concern a different observation along the full order.
* The [earlier census argument](https://github.com/amcnamara/research-complexity/blob/843fa70730832fd2cb083357f68532803c49bb9a/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-count/census.md#exact-inclusive-and-unambiguous) distinguishes words from histories and extracts exact counts along an increasing map. The [recoding argument](https://github.com/amcnamara/research-complexity/blob/3784ee4dc593133f82d4bf6ad5f537e45825850c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-recoding/tally.md#necessity-by-two-separated-counts) uses separated counts to transmit a tally integer. Here each observation mixes lengths with different budgets. Their agreement at shorter lengths needs a proof for each word.
* The [query comparison](https://github.com/amcnamara/research-complexity/blob/d91c3f54d1cefa8b5bd9fd57161531cd0f215f97/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth/queries.md#which-queries-preserve-the-comparison) uses a finite set of target descriptions to control per-description polynomial time. Here finiteness for fixed $e$ and a bounded positive ratio interval controls per-description **accuracy** despite a common time exponent.

## External comparison and priority

[Goldsmith, Ogihara and Rothe, Theorems 3.4 and 3.5](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=11) relate exact length censuses for polynomial-time and nondeterministic polynomial-time languages to unary counting classes. [Theorem 4.2](https://www.cs.uky.edu/~goldsmit/papers/tallysets.pdf#page=16) uses lists containing the exact value. Compare the [preprint](https://arxiv.org/pdf/cs/9809002v1#page=9) and [journal record](https://doi.org/10.1006/inco.1999.2810). Here additive errors are permitted at every length and the observed sum mixes several deadlines.

[Hartmanis and Stearns, Theorem 2, p. 290](https://www3.risc.jku.at/people/schreine/courses/compcomp/HartmanisStearns1965.pdf#page=7) study invariance of sequence generation classes under constant time rescaling. The proof here needs the exact finishing time on an external word for every accepting path. It uses only delays. [Chen, Müller and Yokoyama, preprint v1, Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) relate fixed-parameter tractability of a blank halting problem to $`\mathrm{NE}\subseteq\mathrm{E}`$. That comparison concerns decision with a machine parameter. No approximation theorem is invoked here.

I checked the program index, local history, semantic searches and primary texts under census, unary counting, ranking, multitape timing, start delay and linear speedup. The older local index flagged staleness. The academic graph included S2AG CS v2 of 10 November 2026, arXiv 316 with updates through 25 December and Crossref-to-arXiv links of July 2026. I checked references and citing records by preprint and journal identifiers where available. The local S2 graph restricts citing years to 2020 onward. It found one citing record and no references for the census paper. The [halting journal record](https://doi.org/10.1017/jsl.2024.44) and preprint had different coverage. I used the cited preprint numbering and sampled later citations of the time rescaling paper. Priority remains open.

## Reproducible checks

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked the following statements. The nine `#print axioms` outputs use `propext` and `Quot.sound`. Only `isolate` and the three tail results also use `Classical.choice`.

| File | Coverage |
|---|---|
| [Delay.lean](Delay.lean) | `charge` and `prelude` check the cost after quotient and remainder accounting. |
| [Isolation.lean](Isolation.lean) | `sameSmall`, `noLarge`, `target` and `isolate` prove the bin identity from the delay formula for arbitrary relations of fixed-width words and event times. |
| [Tail.lean](Tail.lean) | `firstBudget` checks the factor of four. `geometric` and `offsets` bound the sum of clipped errors with a more accurate final segment. |

The table realization, control size, choice of parameters, resource caps, limiting arguments and moving-parameter examples are by hand.

* [delay.py](delay.py) checked 14,440 timing cases and 242,319 length and time comparisons. All 63 pairs of synthetic mixed counts agreed. Omitting the length adjustment gave 49 errors. At $`r=7,a=3,t=8`$ one extra halt tick loses the target.
* [bounds.py](bounds.py) checked 1,770 bins having remaining lengths, 41,308 finite error bounds and 149 moving-parameter comparisons using illustrative table lengths. It cancels common powers before integer shifts to keep these tests finite in practice. Both scripts use prescribed times or arithmetic bounds. Neither runs an input table.

Replay from the repository root with the pinned local dependencies.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census
python3 -B "$here/delay.py"
python3 -B "$here/bounds.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Delay Isolation Tail; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
