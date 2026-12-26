# The cost of one opportunity for feedback

MIX · rep-dec25 · cr-batches · candidate for independent review

**Two batches require and suffice for $`\Theta_\theta(k\ln\ln k)`$ worst expected rows.** Take $k$ positives among $`2k`$ sites and a known fixed detection probability $`0\lt\theta\lt1`$. One binary mask returns one count of independently detected positives. Demand exact support with probability at least $`2/3`$ on every input. In the singleton-cell case of [partition](../../../../../../OBLIGATIONS.md) this is exactly simultaneous recovery of every union mass. Only rows are priced.

| Allowed measurement schedule | Order of expected rows |
|---|---|
| One batch | $`k\ln k`$ |
| Two batches | $`k\ln\ln k`$ |
| Unrestricted feedback | $k$ |

* [Main proof](proof.md) gives the budget inequality (1) for arbitrary first records and variable second lengths. A linear first batch still requires order $`k\ln k`$ rows afterward. A first batch of order $`k\ln\ln k`$ suffices with only a linear second batch, even under a hard cap.
* [Endpoint comparison](rounds.md) shows that linear expected cost requires at least $`\log^*(k+1)-O(1)`$ batches and is attainable within $`2\log^*k`$. It leaves the exact intermediate tradeoffs open.
* [Observation and literature comparison](sources.md) distinguishes independently thinned counts, OR of detected items and misses applied after a noiseless OR. The two-batch order holds for all three.

## Decision and adverse case

The prediction was the middle row of the table. The first challenge was a highly concentrated posterior that could direct the second batch to the true missing site cheaply. The bound controls the probability of reaching a useful list, allowing exceptional histories. It uses the average list size under the actual first record. A restored experiment is used only for the output probabilities of a fixed batch.

The one-batch argument alone would give a false prediction after full feedback. For a known set of $`k+1`$ candidates with one uniformly missing member, use singleton observations cyclically until every present member has been detected. Each pass through the remaining sites spends at most one row on the missing member and at least one on a present one. Expected rows are at most $`2k/\theta`$. The record identifies the deletion with certainty. At $`k=1024`$ and detection $`1/2`$ this gives 6.932448 nats, exceeding the 3.996098 bound one would get from incorrectly applying (3) to the entire adaptive run.

For two batches, even allowing a policy to stop early within a predetermined row order would give the same order. Cap the total at six times its expectation under the uniform support, preserving average success at least $`1/2`$. Run each predetermined sequence up to that cap in one batch and ignore the suffix after the simulated stop. With at most two batches this costs at most twelve times the original expectation. The vanishing-success bound in the proof now applies. This extension concerns stopping only. Actual changes of masks within a batch would give additional feedback.

For the [loss diagnostic](../../../../observation-loss.md), a complete, uncompressed record below the two-batch order has posterior disagreement tending to one at zero tolerance under the uniform support. An independent posterior draw is itself a decoder, whose chance of matching the true support tends to zero by the proof. Any two different supports disagree on a singleton union. Direct observation of the support has zero disagreement. The measurement obstruction holds with all data retained.

## Verification

[Check.lean](Check.lean) proves a binary event bound, the finite list-size bound for divergences dominating the event divergences, coverage with arbitrary index weights and the exponential lower bound on the mean list fraction. The four printed declarations use only `propext`, `Classical.choice` and `Quot.sound`. The channel and information identities, application to random records, constants in the iteration, upper bounds and endpoint comparisons remain hand proofs.

[checks.py](checks.py) uses rational finite probability tables for the small experiments and floating-point logarithms and information bounds. It checks 450 deletion cases, 495 affinity cases and 17 possible first records at each detection value in an overlapping-mask example with second lengths zero, two, four or five. At detection $`4/5`$ this example gives success 0.78254 and mean second length 2.32640. The scale check sums the binomial law of the size of an unresolved set among 4,096 candidates using integer weights and floating event probabilities. It gives success 0.778842 and first information 1.385928 nats. These are finite controls for the proof.

Run from the repository root with assertions enabled. The final command uses Lean 4.19.0 and the built sibling mathlib checkout at `c44e0c8ee63ca166450922a373c7409c5d26b00b`.

```sh
dir=programs/representation-complexity/sprints/consistent-representations/runs/rep-dec25/tickets/cr-batches
python3 -B "$dir/checks.py"
python3 -B "$dir/../cr-channel/deletion.py"
python3 -B "$dir/../../reports/hour_one_checks.py"
node graph/github_math.cjs "$dir"/*.md
node --test graph/test_markdown_math.cjs
src="$PWD/$dir/Check.lean"
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" \
  ~/.elan/bin/lean --trust=0 -DwarningAsError=true "$src")
```

**Next decision.** Independently check the first-history list construction, the distinction between the real and restored measures when averaging costs, and the second-stage affinity bound conditional on screening. Priority is open. No uniform claim is intended for detection probabilities approaching either endpoint.
