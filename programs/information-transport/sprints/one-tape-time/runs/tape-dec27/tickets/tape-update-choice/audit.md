# Checking the lower bound with unlimited coins

These are author checks of two steps in the [linear bound](linear.md) at `2394be40d4e19a7432f7cfdc175874c2cbad1a17`. For the construction see the [separate checks](checks.md).

From this directory, with assertions enabled, run

```sh
lean +leanprover/lean4:v4.19.0 -DwarningAsError=true Support.lean
python3 -B pressure.py
```

## Lean coverage

[Support.lean](Support.lean) proves these finite identities and inequalities.

* `Active.mono`, `Active.noLoss` and `Active.drop` handle the loss of a crossing label in the [interval partition](intervals.md#proof-by-induction-on-the-count-at-cuts). Use integer units with denominator $D$ for coefficients and for kernel masses, with $`\eta=s/D`$. In one direction, sum the products of the first-crossing coefficients with the corresponding kernel masses. The hypothesis on the large interval is that this numerator exceeds $`2sD`$. On the piece it is at most $`s^2`$. The other hypotheses are nesting, the unit bound on each kernel and total coefficient at most $D$ in integer units. The number of labels with mass strictly above $`s/D`$ drops. Monotonicity applies to the opposite direction.
* `Split.preservation` handles the [path expectation](linear.md#step-4-one-sample-per-possible-gap-entry-and-local-length). Fix one history before drawing positions. Each required site lies in its open gap and lies outside every later gap. Hence its key, comprising the endpoints, entry mode and local length, is fresh in the remaining history. For each key use its own finite multiset as proposal. Over all joint draws, sum the indicator that every required site was selected, times the product of the proposal denominators. The result is the product of the required multiplicities times the number of joint draws. Dividing by the positive multiplicities and the number of draws gives expectation one for the product of importance factors. No requirement is placed on reuse of keys between different histories.

All four `#print axioms` reports give `[propext, Quot.sound]`. These checks use integer counts. The arguments for real measures, physical crossing and trip laws, approximation of long outcomes, density tails, path truncation, counting descriptions and the final uniform lower bound remain hand proofs.

## Exact finite tests

[pressure.py](pressure.py) uses rational arithmetic, including the geometric sums over unbounded silent time.

* Test 76 reflecting walks on 4, 7, 10 or 13 sites, including zero hazards, forced endpoints and asymmetric rare events. The first-crossing contribution is dominated on the whole line and exact on the far side in 11,400 comparisons. The partitions exhibit 116 strict decreases of the active set at internal cuts. There are 267 positive omitted tails in the recursive tests. Each satisfies the claimed mass bound.
* For each target, maximize the chance of visiting it within three event jumps by choosing either direction anew at every site. The tests check 7,478 instances of the [last entrance bound](density.md#summing-the-optimal-probabilities-of-visiting-individual-sites) against these dynamic maxima.
* On each failed excursion from an old anchor, toggle its bit, changing the distribution of the next departure. Nine combinations of left and right success probabilities from $`\{1/2,1/7,1/997\}`$ give the same final law by direct summation and by mixing the laws conditional on successful departure.
* Use two gaps in both possible orders, two possible sites per gap and two lengths per gap. The second true law depends on the first location. The four proposal samples are shared across orders. For each of eight test words and sixteen charge caps, averaging all sixteen joint draws with their probabilities gives the exact capped target. The code also checks the discounted row and score bounds. As a negative control, using the same importance factor twice with success probability $`1/5`$ gives expectation five. This is why the construction uses a sample only on a split.

These examples test the arithmetic of the proof. They give no independent verdict or general guarantee about arbitrary local walks.
