# What the clock audit checks

[Statement](statement.md) · [Conditional proof](proof.md) · [Word and length lemmas](Encoding.lean) · [Finite controls](controls.py)

## Decision and sources

The universal step of the [historical argument](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/inspection.md#prescribed-sizes) passes this owner audit. It requires exact images, one blank machine with a fixed number of tapes, positive scale, and costs measured in actual binary and unary output lengths. The [one-isolate compiler](https://github.com/amcnamara/research-complexity/blob/96da699cad6b69a26b11155aaf0a87ba2b5b401c/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-clock-squares/squares.md#transition-counts-including-zero) is an input. Its transition convention allows the forced halts used here. The [earlier internal review](https://github.com/amcnamara/research-complexity/blob/fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-check-squares/review.md) covered that one-sided compiler and inspection via a machine for each language. It explicitly excluded the particular universal sentence.

Before comparison I predicted that separate time ranges for different words, with idling after a decision, would survive the square with linear bit cost. The [earlier parallel timer](https://github.com/amcnamara/research-complexity/blob/1c40eff9c4cafd828760b547b0fee358d5b69715/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-orders/trace.md#uniform-inspection-for-arbitrary-descriptions) gives a simpler implementation than reserving high bits of a countdown. Its strictly increasing times give singleton ranges. I used it to audit the actual historical map. The fresh checks concern the universal parser and cost, explicit false positives for a weakened timer and the length of the composition including the machine frame.

**Prior work.** The class and timing arguments have close published precedents.

* [Chen and Flum, LNCS 6300 (2010), pp. 268–269, Theorem 2, Lemmas 4–5 and equation (16)](https://shelah.logic.at/files/95653/953.pdf#page=277) relate exact empty-input acceptance to $`\mathrm E=\mathrm{NE}`$ even with separate polynomial algorithms per fixed machine. Lemma 5 already puts a binary word into an exact time for one machine per language. For strict timing here use the length inequalities in [the proof](proof.md#exact-outer-times). A leading one makes the value at least half the next power of two, with no exact equality to that power assumed.
* [Chen, Müller and Yokoyama, Journal of Symbolic Logic, online 30 September 2024](https://doi.org/10.1017/jsl.2024.44), `3.2, proof of Theorem 1.2(i), equation (2), likewise encode an arbitrary $`\mathrm{NE}`$ language into times of a fixed blank machine. Theorem 3.9 recalls the fixed-parameter criterion. Proposition 7.8 uses unrestricted first-order spectra for exact acceptance. The latter two locators are [Theorem 3.7](https://arxiv.org/pdf/2211.06121v1#page=10) and [Proposition 7.7](https://arxiv.org/pdf/2211.06121v1#page=23) in arXiv v1, 11 November 2022.
* The published comparisons explain why a fixed exact clock is plausible. The change of graph vocabulary, the joint singleton count on one degree-three graph and the precise size formula enter **only via the assumed compiler**. The proof uses no external theorem in place of that premise. The complete-language choice and tally argument carry no priority claim.

I searched the project indexes for exact accepting times, blank acceptance and unary halting, including the semantic pass. The local historical and DOI vectors were stale. I checked academic titles for parameterized halting and logic for PTIME and sampled both directions of the citation index for `10.1007/978-3-642-15025-8_14`, `2211.06121` and `10.1017/jsl.2024.44`. The snapshot used S2AG CS v2 of 10 November 2026 with citing years from 2020, arXiv release 316 with changes through 25 December, July Crossref links and a 27 December OpenAlex citation update for the chapter. I compared the chapter pages and the journal and preprint locators directly. The author link to the earlier LICS version was unavailable. Some reference and citation lists were empty, and the indexed editions differ. Priority remains open.

## Adverse tests

* **Missing sentinel.** As ordinary integers the words `1` and `01` agree. Prefixing the sentinel gives distinct positive indices $3$ and $5$. The empty test word has index $1$ and is malformed. In contrast the empty **source** word gives a valid frame and is tested on the blank first tape with the source budget.
* **Coincident endings.** Consider a toy unary test that first reads through the right delimiter. This takes $j+2$ test ticks starting at the left delimiter. With $d=2$, guesses $1$ and $2$ cost $5$ and $7$ setup ticks. Waiting three extra ticks for the first and none for the second allows both successes to finish at tick $11$. The actual gate instead permits stops at $14$ and $23$ respectively.
* **False positive.** Change the toy test to accept only $j=2$, three ticks after reading its right delimiter. If success immediately causes a stop, $7+4+3=14=T(1)$ even though $1$ must fail. The square would preserve that wrong answer. Both toy tests can reject other guesses on reaching a third mark, so the timer bound suffices on every branch. Multiple successes for the same guess are harmless under the exact gate.
* **Inner cutoff.** The fixtures supply a zero-transition acceptance, a dead state and a two-tape table with an accepting one-step path and an accepting two-step path on the same input. At $a=0$ only the first of the two paths fits. At $a=1$ the second hits the last permitted step. A left exit of the second head and a wrong read after the heads separate both fail.
* **Unpriced growth.** Changing the suffix to a binary encoding of $a$ could give $`a=2^h-1`$ in $h$ bits. On a fixed looping machine the specified simulation then takes at least $`2^{2^h-1}`$ steps with only $`h+O(1)`$ input bits. This defeats the simulation bound. Separately, even a canonical numeral consisting of one followed by $`m^2`$ zeros would require $`2^{m^2}`$ unary writes. The actual bound in the proof excludes that loss.

## Reproduction and limits

Run from the repository root with Lean 4.19.0 selected by `lean/lean-toolchain`. Both Lean files use only Std.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock
old=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets
git diff --exit-code 96da699cad6b69a26b11155aaf0a87ba2b5b401c -- "$old/logic-clock-squares"
git diff --exit-code fc49d11bdf3fbabbffe70ac59fdcfda44104bbb5 -- "$old/logic-check-squares/Timer.lean"
(cd "$old/logic-clock-squares" && python3 -B -c 'from boundary import times; times()')
python3 -B "$here/controls.py"
(
  cd lean
  for file in "../$old/logic-check-squares/Timer.lean" "../$here/Encoding.lean"
  do
    "$HOME/.elan/bin/lean" -t0 -j1 -DwarningAsError=true "$file"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```

The historical duration test passed all 80 cases. The new script checked 16 malformed fixtures, all 2,047 words of length at most ten and 12,282 framed round trips. It checks supplied traces only. The sample exponents and scales exercise arithmetic and do not claim to be parameters of the full compiler.

With zero trust and warnings as errors, the historical `Prescribed.first` verifies the first relay from the phase recurrence. The new `ExactBalance.band`, `separate` and `recover` cover word indexing and recovery. `margin` covers a strict timer reserve for a given polynomial majorant. `reduction` assumes the accepting-time and spectrum equalities. `length_bound` and `composed_length` check the bit bound, including the concrete frames. Printed axiom lists were subsets of `propext`, `Classical.choice` and `Quot.sound`. The tape implementation, running-time bounds, parsing argument, graph semantics and class implications are hand deductions. The compiler itself was not reverified here.

The result identifies one target for the [decision obligation](../../../../../../OBLIGATIONS.md). Whether an unrestricted deterministic unary algorithm exists is still open. Neither a new lower bound nor a reason to renew based only on hardness follows.
