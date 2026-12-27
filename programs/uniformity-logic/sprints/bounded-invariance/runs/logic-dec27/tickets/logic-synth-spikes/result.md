# How often must a large update budget occur?

**SYNTH · [proof obligation](../../../../../../OBLIGATIONS.md) · candidate for independent review.** All four assigned implications have the **same** threshold. A single large length can serve many source lengths. Its joint answer can see a later error. A uniform search recovers the lost clean prefixes within the allowed per-description clock. Requiring a **computable** degree on every such prefix changes the answer.

## Criterion

Keep $`L(t)=\lceil\log_2(t+2)\rceil`$, $`w(t)=\max(1,\lfloor L(t)^3/8\rfloor)`$ and $N(t)=2tw(t)$. In $D$, $t$ blocks interleave successive old and new rows, with the next old row identical to the previous new one. $Y[h]$ permits a change only in column $`i\bmod w(t)`$ of block $i$ for $`0\le i\lt h(t)`$. The integer cap is fixed, $`0\le h(t)\le t`$, computable on unary input in polynomial time and logarithmic work. No monotonicity is needed.

For each assertion below, the implication from $Y[h]$ to $D$ holds at **every common charged oracle** iff

```math
 \exists\delta\gt0\qquad H(X)=\max_{1\le T\le X} h(T)=\Omega(X^\delta). \qquad (1)
```

Equivalently for some fixed $d$ and every sufficiently large $x$, at least one $`T\le x^d`$ satisfies $`h(T)\ge x`$. All sufficient directions also work for ordinary machines. The reverse implications from $D$ to $Y[h]$ always hold. [One recursive oracle when (1) fails](converse.md) grants deterministic joint inspection for $Y[h]$ and defeats even common proof length for $D$, hence witnesses all four failures simultaneously. **Ordinary necessity for these implications is open.**

| Assertion | Why sharing a length works |
|---|---|
| Pointwise absence | The supplied word has an immutable tag giving its parameter. The answer is exact on that word, even at a mixed length. The shortest accepting time is polynomial at clean bounds. |
| Joint absence | Accept a positive grouped answer. Also seek the first source error, comparing its position to the original inclusive bound. On each eventually faulty tester that search has fixed finite cost. |
| Common short proofs | There is one compiled globally sound competitor per globally sound producer. A single unrestricted target serving the compiled class supplies a short proof of each exact output on every full proof. |
| Exact proof writers | Compose the given deterministic writer with the actual proof encoding. This requires the writer hypothesis. The length hypothesis gives no procedure to select a short proof. |

Use [the original charges and encoding](routing.md) and [the four arguments](answers.md). The tested forward machine has a polynomial clock and squared-logarithmic visited work per tape. The shared oracle charges the query tape, bit writes, replies and literal interpretation. The unrestricted recognizer must be correct everywhere, with polynomial shortest affirmative time per fixed description under the indicated timing promise. There is no algorithm for the degree built into that promise.

## Two different costs of a collision

The first eligible $T$ satisfies $`(t+2)^8\le T`$ and $`tw(T)\le h(T)`$. Every smaller positive source parameter fits there too. Freeze the tag in each row, and use one full cyclic sweep per arbitrary source block. The designated pairs recover both endpoints. Validate everything, even after printing, including the old host and final moves. An invalid late step discards the whole output.

The compiled joint answer is the source answer through the **largest** parameter covered so far. For $h(T)=T$ on $`T=2^{2^j}`$ and zero elsewhere, parameters one and two both first fit at $65536$. A tester first failing at two defeats simply copying the joint answer at one. The [first-failure search](answers.md#joint-absence) recovers this answer. It never uses a negative result of a nondeterministic absence recognizer to certify the opposite.

The following stronger requirements instead have the threshold

```math
 \exists d\in\mathbb N_{\gt0}\quad
 \#\{T\le x^d:h(T)\ge x\}\ge x
 \quad\text{for all sufficiently large integers }x. \qquad (3)
```

* [Effective joint clocks](density.md). For an implication valid at every charged oracle, require a computable polynomial per tester on **every true pair**, or deterministic inspection on every pair. Greedy allocation of distinct lengths suffices. This also characterizes oracle-independent exact prefix transport with a computably polynomial time bound. [The counterexample](splitting.md) fixes the first large-length success for each relevant tester by binary questions while preserving a whole interval of possible source failures. For small budgets it uses the [pinned finite path bound](https://github.com/amcnamara/research-complexity/blob/cc179bed7aa6f620d8ba9d4c09f8a02fd54f65a5/programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-synth-updates/recombination.md#statement) on a still free row.
* [Ordinary direct simulation](direct.md). If the receiving producer itself must use $Y[h]$, (1) is necessary and sufficient for exact outputs. Adding the specified prefix requirement makes (3) necessary and sufficient. A single globally sound producer needs distinct strings for all row histories. The fresh-variable suffix charges the common truth-table branch. The count does not apply to a target free to verify a link and release a separately supplied original output.

At double-exponential points (1) holds and (3) fails. At $`T=2^{2^{j^2}}`$ with the same full-height spikes even (1) fails. [Examples and arithmetic](density.md#isolated-values-and-long-gaps). In the [stronger oracle example](intervals.md), for each correct joint recognizer and computable bound, infinitely many testers have a finite first error $M$ with an entire interval of $`M^{1-o(1)}`$ clean horizons immediately before it exceeding the bound. The testers vary.

## Decision for PROOF

Under (1) the update guard has the same common length and writer assertions as two forward proof heads at cubic-logarithmic gap. For the double-exponential support there is a common oracle where cubic gap, logarithmically many whole sweeps and logarithmically many crossings per cut all have exact writers with a computable clock on globally sound producers. Even short affirmative joint soundness with computable degree on all true pairs fails for each. [Maps, authenticated release and receiver status](receiver.md). This leaves the ordinary reverse writer comparisons open. Uptake is pending.

The [source record](sources.md) distinguishes the prior first-failure argument, the earlier monotone threshold, the signed path estimate and interval-packing precedents. Priority is unresolved. A distinct next test is to determine whether (1) or (3) controls the **pointwise** implication with a computable shortest-time bound required at every clean horizon. A large joint summary is insensitive to the supplied tag, while a supplied-word query can reveal that tag. The present effective lower bound is joint.

## Verification

From this directory use `python3 -B` on each file below. These finite checks passed.

| File | Coverage |
|---|---|
| [route.py](route.py) | 81,920 toy logs, 172 accepted, 172 broken matches, 172 late deviations. In 250,500 horizon tests, copying alone lost 58,882 clean prefixes. Recovery agreed in all cases. |
| [cover.py](cover.py) | 36,876 matching inputs with distinct signed outputs and 1,552 counting margins |
| [gaps.py](gaps.py) | 1,128,960 greedy prefix checks, isolated and dense supports, 400 slot layouts |
| [split.py](split.py) | 13,312 adaptive threshold tests and 17,640 signed path and row cases |
| [interval.py](interval.py) | 7,008 toy intervals and 360 logarithmic width budgets |

From the repository's `lean` directory invoke Lean 4.19.0 with `--trust=0 -DwarningAsError=true -j1` on each path. All passed. The three axioms below mean `propext`, `Classical.choice` and `Quot.sound`.

| File | Scope and axiom reports |
|---|---|
| [Prefixes.lean](Prefixes.lean) | Prefix, first failure and collision use no axioms. Recovery uses all three. |
| [Greedy.lean](Greedy.lean) | Coverage and strict ordering use `propext` and `Quot.sound`. Transport uses all three. |
| [Split.lean](Split.lean) | The half choice uses all three. Locating one threshold and fixing a list from the abstract split rule use `propext` and `Quot.sound`. |
| [Late.lean](Late.lean) | The path alternative uses all three. The span uses `propext` and `Quot.sound`. The exponent estimate uses `propext`. |

See also [pinned checks replayed](converse.md#replay). The machines, clocks, host and oracle constructions, probability bounds and asymptotics remain hand proofs. Review should challenge the dependence of nested calls, which slots can be successful after each split, and the order of the later planting, small replies and path choice. No independent review is claimed.
