# Verification of the unit-weight boundary

The [threshold](proof.md) and [rate](rate.md) are candidate deductions. The formal checks address the one-bit inequalities. The finite tests exercise the extremal cases and the profile argument. Neither supplies independent review.

Run from the repository root.

```sh
d=programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-unit-error
sh "$d/verify.sh"
python3 -B "$d/replay.py"
node graph/github_math.cjs "$d"/*.md
node --test graph/test_markdown_math.cjs
```

## Formal statements

The [isolated build](verify.sh) uses Lean 4.19.0 and Mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b`. Set `MATH_PACKAGES` to the parent directory of the packages if necessary. Both modules passed with `--trust=0` and warnings as errors. The ten printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`.

[Star.lean](Star.lean) reuses the elementary finite expectation definitions from the [previous check](https://github.com/amcnamara/research-complexity/blob/0380bd2ecca484ca9454b06c61788e05461c4e34/programs/structural-barriers/sprints/necessary-information/runs/sb-dec27/tickets/sb-noisy-second/Scores.lean). The statements are in `UnitError`.

* `support` proves the two-class inequality with arbitrary accepted mass in each class. `tape` proves (2) of the threshold proof for any deterministic encoder and decoder. Each message has an arbitrary Boolean response at every question. The symbol law can be nonuniform.
* `equality` assumes finite laws on symbols and public tapes and the diagonal and off-diagonal pointwise constraints. If the largest symbol mass is at most $`\eta`$ it proves $`1/2\le(1+\lambda)e+\eta`$. Setting $`\eta=1/N`$ gives (3). The parameter named `δ` in that declaration denotes the mass bound. In the rate note $`\delta`$ instead denotes distance to the threshold.
* `boundary` and `rates` verify the threshold identities, valid probabilities and both errors in (4). `dyadic` verifies the simpler rational example. `finiteImprovement` checks the strict finite-alphabet improvement before approximation with $`x=1/(h+1)`$. Producing independent colors and sampling the balanced partition are protocol arguments.

[Prefix.lean](Prefix.lean) gives a separate proof of the two-message score bound used for the threshold and the mistake tree. A pair of predictions at each internal node can depend arbitrarily on the preceding edges. Leaves return the larger of the accumulated scores. This permits any encoder, since on each realized path it can choose at most the better of two messages. At scores $x,y$ consider

```math
V(x,y)=(x+y)/2+(x-y)^2/24+3/2 .
```

Completing the square gives $`\max(x,y)\le V(x,y)`$. The next fair bit changes the mean of $V$ by at most $1/6$ because the difference of the score increments has magnitude at most two and mean zero. `maxTree` proves the resulting bound by induction. `nine` obtains $`3/2+9/6=3`$ at zero initial scores. `mixedNine` deduces $`e\ge1/3`$ given the required lower bound $`9(1-2e)`$ on the mean of the maximal score over a tape mixture.

The arguments assigning a supplier to each path and deriving that mean requirement from the pointwise guarantee are in the text. The Ramsey extraction, profile induction, representative selection and independence, amplification, dyadic approximation, counting of lengths, redesign lower bound and limiting order of costs also use mathematical proofs.

## Exact finite replay

[replay.py](replay.py) uses integers and rational arithmetic. It produced the following results.

| Test | Cases | Outcome |
|---|---|---|
| Arbitrary deterministic one-bit maps | 299,584 on alphabets of sizes two through six | (2) passed after isolating the radical and checking its sign before squaring |
| Optimal finite star tests | 63 alphabet sizes, two through 64 | Monotone errors strictly below $E$ and satisfying (3) |
| Two prediction trees | 16,384 ordered pairs at depth three | Best expected score $3/2$ over uniform paths after picking the better tree on each path |
| Threshold reduction | 4,608 word and position pairs | The prefix followed by one and zeros extracts the correct bit in every case |
| Profile families | All 65,535 nonempty sets of distinct profiles on four questions | Depth counts $16,872,31140,33506,1$ for depths zero through four. The sparse graph bound and polynomial size inequality passed |
| Two possible reader strings | 43,945 unordered menus with repeats over class sizes one through eight | Even after choosing the better string from the full table, mean score is at most the square root of the class size |

**Finite optimum calculation.** Randomly permuting symbols makes the diagonal and off-diagonal errors individually constant. For a given deterministic class split, suppressing acceptance of the message outside the question's own class never hurts. For class sizes $`k,N-k`$ with $a,b$ admitted diagonal entries, independent acceptance has numerator $`ka+(N-k)b`$ over $`N^2`$. Minimize that numerator at fixed $a+b$ over integer choices. The program checks these minima against the full decoder enumeration through six symbols. The minimum maximum error of a mixture of the resulting points occurs at a vertex or on a segment where the two errors coincide, since the objective is linear in each of the two half-planes. This calculation allows arbitrary mixture weights. It gives the infimum for dyadic weights by continuity.

| $N$ | 2 | 3 | 4 | 8 | 16 | 32 | 64 |
|---|---|---|---|---|---|---|---|
| Error | $0$ | $2/9$ | $3/13$ | $9/32$ | $77/257$ | $345/1121$ | $1395/4477$ |

**Profile test.** The replay computes the maximum complete tree depth by recursion on nonconstant questions. A set of at least three rows forms a star after question flips precisely when each row can be isolated by some question. Two rows need two distinct separating questions. A single separating question can isolate either one separately. The program takes the maximum star size over subsets and checks the small-side induction using actual dimensions. It builds the directed graphs, with 1,212,600 arcs across all families, and verifies that the independent sets selected by minimum degree give stars. The reader test is confined to one class with two possible reports. Equation (5) in the proof handles arbitrary encodings at both boundaries.

**Review order.** Test a decoder with a constant answer on many questions against (2). Check that the finite perturbation makes both error inequalities strict, including the irrational endpoint. Then check that each selected representative agrees with the original supplier on every required question and the second tape is sampled independently of the profile choice. In the converse the observer can use the whole table and its input message. The reader has no access to the supplier's message.
