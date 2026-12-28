# Evidence for the bit and fraction comparison

DECIDE · [Proof](bit.md) · [Literal table](table.md) · [Decision obligation](../../../../../../OBLIGATIONS.md)

**Candidate.** The predicted equivalence survives the high tape count test. The construction pays for storing every source bit once up to a constant factor. It pays for every source tape again in **time** when checking a shared sequence of joint transitions. A simultaneous onset for the logarithmic family and the extra power in the single deadline cover two distinct costs. The proof compares existence statements and supplies no estimate for arbitrary inputs.

## Earlier evidence

* [The rate result](https://github.com/amcnamara/research-complexity/blob/ddd15b13c4e46fdd42beb96066d3bc0491b0c94a/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-rate/rates.md#quantitative-conclusion) fixes the fraction problem and supplies the conditional graph application. The direct comparison here uses no graph construction, prefix recovery or interpolation. Any issue with the earlier comparison affects the batch conclusion separately.
* [One deadline](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md#recovering-accuracy-from-the-gap-bit) supplies the sliding windows, threshold population, constants and use of the last positive reply. Its guarantee for each fixed description at $`16\cdot 2^{\lceil\log_2 R\rceil}`$ yields no common onset over the growing descriptions here. The fixed grouped table there permits unrestricted dependence of listing cost on the group and source. Even the [general CLOCK simulation bound](https://github.com/amcnamara/research-complexity/blob/bab9e693be0929557b1865c31e2ba1d4125ccc46/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-clock/proof.md#uniform-simulation-cost) with a sixth power does not certify (7) for small $\eta$.
* The [earlier linear listing](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/fields.md#a-linear-table-in-clocks-unary-syntax) and its [review](https://github.com/amcnamara/research-complexity/blob/0a160719bf12b336cfb2687c16a046ca151ffdef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-prefix/review.md#checking-the-shared-label) concern a word stored on blank address tapes. The new payload contains the source and three binary parameters. The fixed interpreter must process the actual external seed and a source with growing tape count. Encoding $r$ directly would cost order $`\log_2 R`$ bits even at very small $\epsilon$. Recovering it from $L$ avoids that term.
* [Eventual totality](https://github.com/amcnamara/research-complexity/blob/3e358d952717ae098b485a1b107c1b05189c2f88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap/gap.md) treated restricting the admissible tables to ones that eventually stay outside the middle. [Selection of lengths](https://github.com/amcnamara/research-complexity/blob/e7cd199f1606cdb9f2a4c047cb5cd3e2e7bbc76c/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-synth-gap/rows.md) treated recovering statistics under exceptional lengths with positive selection probability. Here every sufficiently large length is covered and a table may return to the middle arbitrarily often. No transfer to those weaker hypotheses is claimed.

## Primary comparisons and search limits

[Chor and Goldreich, *On the Power of Two-Point Based Sampling*, 1989](https://www.sciencedirect.com/science/article/pii/0885064X89900150) discuss pairwise independent samples from two random points. I checked the bibliographic record and abstract only. The population identity (8) follows directly from the earlier window construction and is proved again here. No theorem from an inaccessible full text is needed.

[Gurevich and Shelah, *Nearly Linear Time*, Section 3, Theorem 2](https://www.khoury.northeastern.edu/~viola/classes/papers/GurevichShelah89nearly.pdf#page=6) compare nondeterministic RAM and multitape time in the nearly linear range. See the [published record](https://doi.org/10.1007/3-540-51237-3_10). Their consistency check uses a trace sorted by address. For the present joint rows, one sequential replay per tape suffices because the unary header bounds the tape count by $k$. We also need the price of the entire varying table, exact cutoff of the source path and one shared onset for the resulting bit tests.

I checked pinned project evidence, semantic program and paper searches, title searches for time simulation and sampling, and reference and citation records under both publication identifiers. The shared offline index included S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and Crossref-to-arXiv links from July 2026. The CS citation graph limits citing years to 2020 onward. I found no outgoing reference lists there under the two identifiers or separate verified preprint identifiers. The search leaves priority open, including possible earlier presentations of the window scheme.

## Controls

* One joint row on $t$ tapes reading and writing blank and staying on each, with two states and three symbols, has $`5t+13`$ bits including its header. Reproducing all those tapes in every digit row for an unbounded number of digits would spoil the linear price. The [payload construction](table.md#paying-for-the-payload-in-unary-syntax) moves the entire source into data. Only the dedicated blank tapes and a fixed interpreter appear in the new rows.
* Independent row choices per tape fail on the two conflicting rows in [the projection test](table.md#one-shared-row-sequence). At a supplied first success time zero the whole row list is empty. At $H$ the final row must still be included, while a first success at $`H+1`$ must be excluded even if the target has spare time.
* A [scaled square spectrum](https://github.com/amcnamara/research-complexity/blob/9ba0de6dc8b9d50cc00623363709273bf118bdf2/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#why-bounded-treewidth-cannot-supply-infinitely-many-square-witnesses) is recognizable by counting the unary input, testing divisibility by the fixed scale, taking an integer square root and testing equality and the allowed initial root. All this costs polynomial time in the unary input. An easy source accepting immediately gives fraction one for every deadline. Neither the table verification cost nor the cost of constructing a graph is an unconditional cost of the size decision.

[controls.py](controls.py) uses integer arithmetic, supplied success sets and supplied event times only. No simulation or acceptance search is implemented.

| Test | Checked |
|---|---|
| $`q=2`$, $`r=2,3`$ | All 28 index pairs at each length and every predicate on the word space, 16 and 256 respectively. The effective populations have 2,048 and 8,192 seeds. Equal completion factors account for the remaining bits. |
| $`q=4`$, $`r=16`$ | Exactly count the $`2^{68}`$ seeds for each of 16 predicates depending on two letters, grouping by mask, previous letter and hit count. All three thresholds include tests of equality at interior fractions. |
| Readout | 10,454 combinations of fractions and replies compatible with the forced grid implications through $`q=128`$, including 1,650 with a zero followed by a one. |
| Charges | 192 lengths at and beside powers of two for illustrative $`\epsilon=1/16`$ and $`\eta=1/4`$. Integer rounding, seed capacity and event comparisons include zero, last and first late ticks. Fifteen payload prices use up to 262,144 source tapes. No finite estimate of the interpreter constants is inferred. |
| Square control | Three scales on sizes zero through 65,536 with positive roots. |

I also replayed [the earlier finite controls](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one_deadline.py), including 104,956 timing cases, 175 pairs over 43,524 difference seeds and 16,894 grid cases.

## Formal boundary and replay

Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` checked seven declarations. The table gives the `#print axioms` results.

| File | Coverage and dependencies |
|---|---|
| [Projection.lean](Projection.lean) | `project` gives the per-tape equivalence on a shared list with `propext`. `bounded` includes the common control predicate and length bound with `propext` and `Quot.sound`. `separateFails` uses no axioms. |
| [Samples.lean](Samples.lean) | `windows` proves the uniqueness part of (8). `bracket` derives the two integer error bounds from adjacent replies. Both use `propext` and `Quot.sound`. |
| [Variance.lean](Variance.lean) | `variance` sums the supplied pair moments. `eighth` proves the far-set bound given the second moment and pointwise lower bound. Both use `propext`, `Classical.choice` and `Quot.sound`. |

The path-to-row interpretation, population counts, machine implementation, asymptotic prices and common quantifiers remain hand arguments. A fresh review should challenge whether a single fixed interpreter can perform all list resets and block moves within (3), check the full unary row charge (1), and try to break simultaneous coverage in (6) and (7). The first missing algorithmic implication is the bit procedure itself.

Replay from the repository root with the pinned dependencies.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-bit
python3 -B "$here/controls.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Projection Samples Variance; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
python3 -B "programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one_deadline.py"
node --test graph/test_markdown_math.cjs
```
