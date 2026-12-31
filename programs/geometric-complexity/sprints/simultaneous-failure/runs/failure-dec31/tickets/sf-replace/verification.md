# Verification of the disjoint support estimate

**Author replay.** [The argument](support.md) at `f7b89984bd52a60765ee73878f0d3dda19a18bf4` remains unreviewed. Run the following from the repository root, using the checkout's Lean 4.19 toolchain and its prepared Mathlib dependency tree.

```sh
t=programs/geometric-complexity/sprints/simultaneous-failure/runs/failure-dec31/tickets/sf-replace
python3 -B "$t/check.py"
node graph/github_math.cjs "$t/support.md" "$t/verification.md"
node --test graph/test_markdown_math.cjs
cd lean
LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  "$HOME/.elan/bin/lean" -j2 --trust=0 -DwarningAsError=true "../$t/Support.lean"
```

## Lean coverage

[Support.lean](Support.lean) checks the following steps.

* `mask_count` proves the cardinality comparison in (7) on all mask and label pairs, for arbitrary finite labels, a fixed successful word and any success predicate. It proves the enlarged mask has a successful completion and forces the indicated zero. Erasing the inserted label recovers the old mask.
* `charge` proves the moment bound in (5) for every finite adaptive test tree. Its input is the maximum number of tested ones on a path.
* `inverse_factor` proves the inverse-weight estimate per independent position in (4) after averaging its revealed status. It allows a mixture of the two guesses for the undecided case.
* `paired_moments` proves (2) for any finite measure with the two moment bounds and the comparison of the unnormalized first moments of the log weights. Take the measure restricted to success. This proof uses $`e^{x-y}\ge1+x-y`$ and sums over two successful outcomes instead of conditioning and applying Jensen twice.
* `panel` checks the strict integer inequality after (10).

All five reports from `#print axioms` list `propext`, `Classical.choice` and `Quot.sound`. The reduction from the subspace problem to the two probability estimates, independence and conditioning, the dimension bound on paths, and the applications to the lift and block tables remain hand arguments.

## Finite checks

[check.py](check.py) uses exact rational elimination to test whether an evaluation vector lies outside the span of singleton hits. It exhausts the joint law for six families of spaces at each label count from one through six, including signed, truncated and degenerate examples. It checks the martingale identity, the false-positive charge, the two moments, the erasure comparison and the squared success bound. It also checks that the local negative-guess estimate would fail with base two on both error types.

The run checked 335,916 weighted outcomes. On six labels the observed covered fractions were $0$, $`64/729`$, $`65/729`$, $`104/729`$, $`14/243`$ and $1$ in source order. The last space contains the affine function $`B\mapsto 1-|A\cap B|`$ for each $A$ and is a control beyond the useful dimension regime. Separately the run checked 8,192 successful word and mask pairs over all 256 success families on three labels, including 984 individual miss toggles. These counts test the proof mechanics only.
