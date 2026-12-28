# Checks for the noisy second cut

The [conversion](proof.md) and [pair lemma](pairs.md) are candidates. The next independent check should try to separate the signs of two true representatives on a hypothetical column. Step 2 requires one endpoint with both tiles true. Two different endpoints would leave the argument for (3) incomplete. For the actual column the step-zero signs have to persist. The common endpoint alone would allow both signs to reverse.

Run from the repository root.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-second
sh "$d/verify.sh"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal coverage

The [isolated build](verify.sh) uses Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATH_PACKAGES` to the parent directory of the packages if needed. The modules passed with `--trust=0` and warnings as errors. The 19 printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The namespace is `PairScores`.

* [Scores.lean](Scores.lean) defines expectation over a finite law and its iterates under one fresh sample at a time. `rowStep` bounds the exponential moment using a far partner and a close bit function. `survival` iterates this estimate through any number of rounds. `paidStep` charges a group of pairs sharing one sample. `costBound` and `cap` bound the probability that a round is still needed after the fixed cap. The formal argument bounds that probability by induction using the absorbing stopped states, giving the same cap estimate as the expected round count in the text.
* [Signs.lean](Signs.lean) interprets false as the positive sign. `orient` bounds the error between a signed decoder column and the random input bit, using two legal witnesses of opposite outputs at that question. `shared` gives the distance for a pair with a common code. `hitError` and `defaultError` check the two error calculations at the reader given the relevant distances. For a hit different from the true row the two comparisons must use the same vote.
* [Matching.lean](Matching.lean) implements disjoint pairs of active rows of positive score, with a single message function from a true active row when one exists. `Batch.single` shows that each row changes according to at most one pair. `total` proves the pathwise charge, summing over pairs and rows in reverse orders. `follows` and `spends` verify the two hypotheses from the first module for the **same** policy. `protocol` gives both bounds from initial score 64.
* [Screen.lean](Screen.lean) proves `packOrSmall` by extracting disjoint pairs until there are $t$ of them or fewer than $2t$ exceptions suffice. `Table.plan` uses the common table and the current scores. `Table.oneBit` and `Table.wholeString` prove that a decoder with no truth set can reproduce the score vector using one bit per sample, including padding. `Table.stopped` supplies the exceptions bound in every column on stopping. `Table.tableProtocol` obtains the two probability bounds for this policy.

The last module uses a public choice of any available matching of size $t$. The text uses the first $t$ edges of a fixed greedy maximal matching and can stop earlier if that matching is small. Either choice meets the assumptions of `protocol`. For either stopping rule the observer can compute a greedy maximal matching and use its endpoints. The abstract choice in Lean is available as a finite table under the protocol's free description convention.

The signed functions and diameter for the table theorem are inputs. The earlier transcript, retained starts, simultaneous returns, selected-index test and row synchronization are used as specified in the [proof](proof.md#the-synchronized-table). Joining those estimates to the table theorem, choosing the legal comparisons, forming the report and applying the conditional reader bounds are hand deductions. The branch simulation, probability bookkeeping across steps, minimax, dyadic approximation, amplification, cover sampling, asymptotic balance, cycle argument and inherited lower comparison also rely on written proofs. These checks give partial formal coverage. An independent verdict on the new conversion remains open.

## Finite tests

The [replay](replay.py) uses exact integer counts and rational inequalities. Its only floating-point calculation formats one probability for display.

| Test | Result |
|---|---|
| Cycle | 128 bad tape-triples out of 33,024. Each of the first 128 head inputs fails on exactly one tape. Explicit parity checks for 128 and 129 vertices |
| Orientation | All 64 choices of two decoder values, actual target and three supplied bits satisfy the pointwise union bound before averaging |
| Worst update probabilities | With gain, loss and hold probabilities $19/100,6/100,75/100$ for 256 rounds, the exact nonzero probability of removal is below $`(4/5)^{64}`$. Its displayed approximation is $`1.54\cdot10^{-12}`$ |
| Shared sample | Seven rows and three columns, with two pairs chosen per live round. Over ten rounds, 14 different pre-round states and two distinct selected columns, with positive loss probability on nine row and round combinations |
| Overlap | 2,304,000 cases, including 1,637,925 listed hits. At most 30 errors per 100 atoms after checks. In 190,170 cases the unchecked first hit would exceed 31 |
| Lengths | 11,497 positive sizes through 10,000 and near powers of two through exponent 512. Integer cap, row-name block, list cost and rounding tests passed |

The seven-row example uses initial score three to expose actual deletions in a small tree. Its first matching can simultaneously reward one true row and penalize another. Its state counts aggregate sample histories with identical scores. The worst-rate calculation uses the full starting score and no assumption that partners run out.

In the overlap test a bit mask gives a sign function on 100 atoms. One designated true row, the actual signed question and all signed votes on incident comparisons are within three atoms of a fixed code. False rows take either close or distant values. Each other row can be absent at reporting, survive without a hit or cover the question and face a comparison with the designated row. The test allows each such vote to vary independently and ignores any extra deletions from comparisons between false rows. This exercises the report estimates under just the local hypotheses used in them. It asserts no realization of every combination by a common first code.

The length tests use $`\ell=\lceil\log_2(n+1)\rceil`$ and $`t=\lceil\sqrt{n/\ell}\rceil`$. They check $`L+37\ell\le26\,000\,038\sqrt{n\ell}`$ and $`2+2t(\ell+1)\le10\sqrt{n\ell}`$ before amplification. These finite comparisons exclude the earlier transcript fields and repetition factors. The [prior comparison](comparison.md) records which conclusions survive redesign.
