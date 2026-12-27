# Verification and remaining review

[Lower bound](intervals.md) · [Upper bound and controls](upper.md) · [Number of words](census.md) · [Prior comparison](prior.md)

These are candidates for the oracle obligation. The base proofs and checks appear at `e28671b114038dc62b8e009e3a4e8eaeb81a17fb` and the size criterion at `d381253b166e0c58dbe32f0d6f38585f5eddec7f`. Replay all files at the revision of this handback. The verification below is by the author. It supplies no independent verdict or priority finding.

## Reproduction

Run from the repository root with the pinned Lean toolchain and the repository's Markdown dependencies.

```sh
set -eu
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
d=$p/tickets/logic-oracle-intervals
python3 -B "$d/checks.py"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  for file in Chain.lean Blocks.lean Census.lean
  do
    "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/$file"
  done
)
node graph/github_math.cjs "$d"/*.md
```

## What Lean checks

[Chain.lean](Chain.lean) uses natural numbers for edges and one Boolean sequence per summary. The time index starts at the first trial in the selected half. A marked edge means some lower bit changed.

* `replay` and `positivePath` verify adaptive replay and persistence of a positive bit using a selected branch. The hypotheses specify which probes are fresh, which others agree and which branches certify acceptance.
* `charge` bounds the extra rises of one bit away from marked edges by charging a loss only at a mark. `oneLevel` and `runs` give the product for one plus the number of changed edges. `powerBound`, `room`, `error` and `stage` specialize to the stage parameters and force a parity error, allowing a separate failure result. In `stage` the level count, width, persistence and stability of the output on unchanged summary vectors are hypotheses. The proof in [successive trials](intervals.md#successive-trials-at-one-length) supplies them.

[Blocks.lean](Blocks.lean) uses a block sequence indexed by the naturals, observing only positions below $m$. `clock` proves the earlier simulated calls fit given the binary lengths of their unary indices. `absent` and `recover` give the empty case and every minimum block from the test semantics. The latter uses the property that a lexicographic minimum cannot be beaten at a position with its earlier prefix fixed. The formal test requires a witnessing word whose earlier blocks are exactly the first accepted thresholds there. That is equivalent to reconstructing those blocks before guessing the word once the calls complete correctly.

[Census.lean](Census.lean) checks that minimizing the reversed count maximizes feasible list length. It also proves that every nonempty, strictly increasing list achieving that maximum below saturation begins with the minimum accepted word. The density calculations, feasibility test, compact encoding, fallback at saturation and modified padding argument for the converse remain paper proofs.

Lean 4.19.0 checked all three files with warnings as errors. The `#print axioms` reports for the named results use only `propext`, `Quot.sound` and `Classical.choice`, with no dependencies for `absent`. The formalization leaves machine encoding and simulation costs, choice and enumeration of unused addresses, compilation to finite trees, recursive extension, the reduction to final intervals, and asymptotic translation to the written proofs.

## Adverse examples and enumeration

[checks.py](checks.py) tests the following finite consequences.

* Compare exponents for $`12\le q\le512`$ and the level inequalities for sample machine exponents at caps with $`1\le R\le256`$.
* In a toy table with 128 words, a positive path for one word requires a negative probe about the next smaller word. Higher levels choose their thresholds from the lower replies. The target makes a separate direct probe. On 65 consecutive rows the widths $`1,3,3`$ attain 32 runs with 24 individual legal resets. Removing protection of the positive paths gives seven illegal drops. Removing protection of the deterministic transcript gives 31 changes at unchanged summaries.
* Check 340,382 round trips of numerical codes and their clock inequalities, including padding failures and invalid block positions. The description is opaque in this check. Re-encode every accepted number below $`2^{16}`$.
* Compare recovered words with true minima on 76,681 slices, including all subsets through length four and subsets of size through two at lengths five to seven. Separately check all 263 final intervals through length seven, with binary search and comparison in both directions. Include empty slices, the empty word and leading zeros.

The count extension checks 32,388 compact row ranges and 3,360 bounds on the number of runs for the shorter trial sequences. For each of six combinations of block width and number of positions it checks count recovery and saturation on every subset of eight words, giving 1,536 cases.

These are finite truth tables and arithmetic checks. No construction of a full stage oracle is attempted.

## Decision

The singleton control extends through every computable size cap satisfying (1) in [the size criterion](census.md). Above that guarantee a relative counterexample is possible even with per-word unambiguity. For all oracles satisfying the collapse the candidate upper bound matches the order of the inner exponent, without a claim about the best constant. The ordinary graph and unrelativized questions remain open here.

The first independent checks should target adaptive negative queries during an extension and the order of choosing the single unary predicate, its decider and the padding constant. For the size criterion also check rare large values of the cap and the powers of two at the padding boundaries. A distinct question after review is whether a weaker unary hypothesis restricted to bounded numbers of accepting paths can force the same recovery guarantee. This proof applies the collapse to tests that can have many accepting paths even for a small number of accepted words.
