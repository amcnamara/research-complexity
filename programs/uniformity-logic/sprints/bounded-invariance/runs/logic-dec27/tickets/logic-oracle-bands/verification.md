# Verification and scope

[Separation](bands.md) · [Upper bound](upper.md) · [Indexed comparison](indices.md) · [Prior work](prior.md)

These are author checks of a candidate for the oracle obligation. They do not establish independent confirmation or priority. The two main proofs are available together at `809d73635a74151e75d6f9f85a7d4d2c91dcd11e`. Replay the full evidence at the revision of the result record.

## Reproduce from the repository root

Use the repository's Lean toolchain and Markdown dependencies. Compare the reused lemma with the assigned revision before invoking Lean.

```sh
set -eu
p=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27
d=$p/tickets/logic-oracle-bands
parent=$p/tickets/logic-proof-prescribed/Diagonal.lean
pin=87f1db8bf0b914aab37c79a0bba67e709e592126
git show "$pin:$parent" | cmp - "$parent"
python3 -B "$d/checks.py"
(
  cd lean
  "$HOME/.elan/bin/lean" --version
  for file in "$parent" "$d/Cells.lean" "$d/Packing.lean" "$d/Count.lean"
  do
    "$HOME/.elan/bin/lean" -DwarningAsError=true "../$file"
  done
)
node graph/github_math.cjs "$d"/*.md
```

## Formal coverage

* [Cells.lean](Cells.lean) proves the floor bounds on the radius from the power-of-two rounding hypotheses. `endpoints` proves that a sufficiently wide interval hitting a nonempty cell sees one of its extrema. `injective` proves that the hit vector on all starts in every fifth cell determines the pattern including missing words. Its realization hypothesis describes the occupied cells at one length and excludes all other points through the next length.
* [Packing.lean](Packing.lean) proves coordinatewise minimality under independent field feasibility. `packing` bounds $`K(K-1)`$ by $`24F`$ given the total field load and the adjacent load inequalities. Here $K$ is one more than the argument `n` of the lemma. The greedy rule and the lower bound on the first attempted length supply those inequalities in the written proof.
* [Count.lean](Count.lean) counts occupied and empty choices including cells of width one. `morePatterns` proves that the product exceeds $`2^{R^2}`$ given the retained quarter of total weight and $`64R^2\le F`$. This uses integer powers throughout. `freshBudget` proves the second strict inequality on probe counts from the inequality on exponents.
* The [pinned adaptive trial lemma](https://github.com/amcnamara/research-complexity/blob/87f1db8bf0b914aab37c79a0bba67e709e592126/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-proof-prescribed/Diagonal.lean) supplies `Diagonal.stage`. For each assignment, fix the summary replies in a finite tree running all test inputs in sequence. Its probes are the direct raw probes, its leaf is the whole output vector and its query bound is $`2^H p`$. Use the distinct correct vectors as candidates. Index the disjoint raw lists by possible words in designated cells. Each list has $`2^{2F}`$ addresses. The lemma permits changing just the subset of selected addresses needed for the missing vector.

Lean 4.19.0 checks with warnings as errors. The new `#print axioms` reports use only `propext` and `Quot.sound` except that `endpoints` also uses `Classical.choice`. In the reused file `stable` uses `propext`, and `stage` uses all three. The composition into a machine construction, the encoding and construction costs, the assignment of a fresh range, recursive stabilization, growth estimates, and the extension to indexed queries are arguments in prose.

## Finite tests

[checks.py](checks.py) uses only the Python standard library. It does not construct an infinite oracle.

| Check | Observed coverage |
|---|---|
| Canonical intervals | 37,208 tables covering 148,120 starts. For $`1\le h\le3`$, all subsets at the two relevant lengths and denominators through $`2^h+1`$. Compare with extrema, including empty cells and length crossings. |
| Field choices | In 1,800 products compare the first concatenation against independently minimizing the two fields. |
| Lower bound | Recover all 7,671 tested placements through input length six. With a next-length word at eight, every doubling start at length three is positive. With adjacent cells, point ten can hide the optional point eight at denominator four. |
| Adaptive probes | Two cells of width two and four assignments. A toy program chooses its second raw probe according to its first reply. Plant a missing pattern away from the old probes and replay under every updated assignment. |
| Capacities | 822 layout prefixes covering 563,898 fields. Check 3,845 stage budgets by integer arithmetic, including doubling, the requested band, narrow queries only at powers of two, cells of width one and a quadratic denominator plus one. |
| Indexed reduction | 9,452 sections with 2,576,456 thresholds. Check the induced prefix at length $8h$ for sample minima and empty sections, including leading zeros. One small length and power pair fails the explicit fit test and uses the exception rule. Check 132 allocation prefixes for equal or consecutive powers. |

## What to check next

First challenge the exclusion of later positives at an already tested length when some eligible raw suffixes are longer than the current clock. Check that one common assignment covers all lengths and that reconstructing the product language costs only a linear exponent in its own word length. Independent review of those points would test the main conclusion.

The change from one to many indexed minima explains the difference between doubling and the narrower band. A distinct next question is whether a comparable criterion holds when the right endpoint varies irregularly within a binary length. The upper proof uses a uniform lower bound on span within a cell and the lower proof uses a uniform upper bound for isolating points. Neither proof classifies arbitrary endpoint maps.
