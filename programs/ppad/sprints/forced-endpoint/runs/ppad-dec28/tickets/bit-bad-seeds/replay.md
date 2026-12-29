# A linear bit bound with arbitrary failures

[Promise obligation](../../../../../../OBLIGATIONS.md) · [Exact-three inputs](cube.md) · [Lean replay](Replay.lean)

**Answer.** Yes. Even if every failed seed can give an unrestricted number of answers of either colour, at input locality two the worst-case probe budgets satisfy

```math
p+4q+e\ \ge\ (1/8-o(1))N
```

for per-input failure probability at most $1/3$, with $N$ the full binary length in the [specified format](cube.md#layout). The bound holds at every sufficiently large width. In fact on **each** input of the displayed cube, checking the correct answer conditional on a successful seed has this lower bound in expectation. No search for the answer is charged. This conclusion does not exclude a polynomial-time map that reads its input.

## Model

Use [the exact-three promise](../../../../../../CONTROL.md) and the [earlier bit access costs](../bit-three-to-one/bits.md) at `2b89cf0f1af9475c1a7ffc09e79913031baa5163`. A random seed is independent of the input. Fixing it determines the transformation, the proposed target pointers and any decoder. Probabilities of success are required separately for every promised description. The set of failed seeds can vary arbitrarily with the description.

* Shared preprocessing reads at most $p$ input bits. Each evaluation of one **whole** target proposal reads at most $q$ additional bits. Reusing preprocessing is allowed. All inspections of wiring and tables count. Computation between probes is free.
* At most $e$ additional probes report the answer bit for a proposed target endpoint. For direct colour use $e=0$. Any input-dependent information needed to interpret a target name must be paid for. The setup may determine the width. There is no chosen endpoint supplied to the transformation.
* On each seed the target is source-valid. On a successful seed it has one nonzero genuine endpoint and this reports the right bit. On failed seeds we charge no bound on the number of endpoints or their colours. We allow arbitrary finite target size in this lower bound, hence in particular polynomial printed length. The proofs require consistent answers to the same query on a fixed input and seed. No off-promise behaviour is needed.

For a fixed seed and a proposed nonzero target vertex, test membership in the target format, the two mutuality equations and the reported bit. Four proposal evaluations check the two compositions. Reject absent names. This is a deterministic test with budget $B=p+4q+e$. Only the cost on the promised inputs and the tested names matters. Even if costs are bounded just on successful runs at the chosen name, replay below uses only that run up to its last read.

## Fix one centre and condition on success

Let $X$ be any promised input. Denote its successful seeds by $G$, of probability $`\alpha\ge1-\epsilon`$ where $`0\le\epsilon\lt1/2`$ is the failure cap. For each seed $`r\in G`$ select its correct endpoint name **at $X$**, and let $`Q_r`$ be the distinct printed positions read in testing it and the bit of $X$. The name can depend on the entire centre for this counting argument. It stays fixed when testing a different input with the same seed.

Take a promised $Y$ of the other colour. If $`Q_r`$ avoids all differences between $X$ and $Y$, then every answer to a probe is the same. Induction on the adaptive test gives the identical next probe, setup, name interpretation and accepting result. A genuine answer on $Y$ then reports the bit of $X$, so $r$ must fail on $Y$. Therefore

```math
\Pr\bigl[ Q_r\cap\{i:X_i\ne Y_i\}=\varnothing \mid r\in G\bigr]
\ \le\ \frac{\Pr[r\text{ fails on }Y]}{\alpha}
\ \le\ \frac{\epsilon}{\alpha}. \qquad (1)
```

This uses a single event for each seed. It allows all the disagreements to charge exactly the same failed seeds. Even a successful target with several answers would suffice if there were at least one and **every** answer reported the correct bit on success. This observation uses the printed input family, with a different role for uniqueness than in the [pointer exchange](../bit-three-to-one/exchange.md).

For every one of the $d$ varying positions of [the cube](cube.md), flipping just that bit is a legal choice of $Y$. Summing (1) in its complementary form, without an independence assumption, gives

```math
B\ \ge\ \mathbb E[|Q_r|\mid r\in G]
\ \ge\ d\left(1-\frac{\epsilon}{\alpha}\right)
\ \ge\ d\,\frac{1-2\epsilon}{1-\epsilon}. \qquad (2)
```

At $`\epsilon=1/3`$ this is at least $d/2$. Since $`d/N\to1/4`$, this proves the claim. The same calculation gives a tail bound. For $`0\le c\lt1`$, any run in $G$ reading at most $cd$ positions misses at least $(1-c)d$ of the flips. Hence the unconditional probability of such successful runs is at most $`\epsilon/(1-c)`$.

More generally, weight any finite collection of opposite inputs $Y$ by nonnegative $`w_Y`$ so that for each position $i$ the sum over $`Y_i\ne X_i`$ is at most one. Each queried position then covers at most one unit of weight. By (1), the middle bound in (2) holds with $d$ replaced by $`\sum_Y w_Y`$. This is the fractional block sensitivity argument. In particular a constant number of repeated copies of a varying bit would cause no loss in its one-block contribution when the copied blocks are pairwise disjoint.

## Which reductions and which errors

The proof would fail if the seed were redrawn after seeing the candidate, if a target could depend on free additional bits of the input during verification, or if success allowed a wrong answer alongside a correct one. Those changes can destroy the implication from replay to failure. In contrast, the number of answers on unsuccessful seeds never enters (1). A permutation of printed bit positions fixed before seeing the input preserves the argument by moving the sensitive positions along with it.

The threshold for a positive linear bound as a function of **fixed** error is sharp. At error $1/2$ a fair coin can choose either of the source-valid two-bit graphs with the single edge $`00\to01`$ or $`00\to10`$, respectively, and all other ports self. This has constant printed length and zero input probes. For every fixed smaller error the displayed lower bound is linear. There is no claim of a sharp coefficient in (2) for transformations on the full promise.

The cost is also tight in order for unrestricted computation between probes. A complete read permits arbitrary functions of the input with no further probes. The argument supplies no way of separating polynomial time after that read. Even on this family the required colour equals parity of publicly specified positions. The obstruction concerns the observation budget of the test.

## Comparison and verification

[Aaronson, Quantum Certificate Complexity, CCC 2003, Definition 3 and Lemma 5](https://www.scottaaronson.com/papers/certif.pdf#page=2) studies verification relative to a fixed input with certain acceptance at the centre and rejection probability at least one half on opposite inputs. At error one third, conditioning on the centre's good seeds and checking for disagreements on their probe sets gives precisely such a randomized verifier. The elementary calculation here keeps the dependence on $`\alpha,\epsilon`$ and requires no efficient sampler for the conditional distribution. The earlier [weighted deletion argument](../bit-three-to-one/bits.md#weighted-bound) controls the expected total and wrong counts of names. That hypothesis can fail here. The conclusion above uses a different exact-three family and prices the same input observations.

[Replay.lean](Replay.lean) proves adaptive replay for binary decision trees, the per-flip inequality in unnormalized mass, the weighted sum of distinct read counts and $`d\le2B`$ for one-third error. Its hypotheses are that the chosen test accepts at the centre on each good seed, that its total accepting mass from these seeds on each opposite neighbour is at most $1/3$, and the stated success and read budgets. The hand argument supplies these facts by checking a fixed named endpoint. The formal proof uses finite seed sets with arbitrary nonnegative real weights. For other probability spaces the same finite sums of event probabilities give (1) and (2) assuming measurability. The fractional variant and tail estimate are hand deductions. Lean 4.19.0 at trust zero lists `propext`, `Classical.choice` and `Quot.sound` for all five printed theorems.

```sh
d=programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-bad-seeds
(cd lean && LEAN_PATH="$(printf '%s:' "$HOME"/Workspace/math/.lake/packages/*/.lake/build/lib/lean)" "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true "../$d/Replay.lean")
```
