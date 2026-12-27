# Verification and source record

The candidate [separation](separation.md) is a hand proof with a formalized diagonal. The [degree and translation bounds](sharpness.md) are further hand deductions. They use the same oracle. No independent review or priority claim is included.

## Reproduce the checks

From the repository root run

```sh
d=programs/uniformity-logic/sprints/bounded-invariance/runs/logic-dec27/tickets/logic-oracle-space
python3 -B "$d/checks.py"
(cd lean && "$HOME/.elan/bin/lean" -DwarningAsError=true "../$d/Space.lean")
node graph/github_math.cjs "$d/separation.md" "$d/sharpness.md" "$d/verification.md"
```

## What Lean checks

[Space.lean](Space.lean) uses Lean 4.19.0 and `Std.Tactic`. The following declarations are in `SpaceDiagonal`.

* `sqrt_spec` and `width` justify the ceiling root and the column width at every active length.
* `answer` recurses on length. A summary can apply an arbitrary function of all replies through the declared radius. `sameBelow` and `summaryStable` prove the two prefix claims, including dependencies through arbitrarily nested summaries.
* `Trial` is an adaptive decision tree. A true leaf means **returned no within budget**. `preserve` proves agreement of this flag from agreement below the current raw length and on all direct raw probes made on the provisional path.
* `budget` counts reservations with multiplicity, including earlier stages and timeouts. `vacant`, `pick` and `construct` implement the increasing-length recursion and selection of a free payload. `recorded` and `replay` prove that each relevant flag survives all subsequent placements.
* `mark_iff` identifies the final marks. `separation` constructs one raw table for the entire family. Every placed payload is legal. In every column where timely negatives are sound, acceptance is always false and no timely negative occurs at any length $`m\ge37`$ with $`m\gt i^2`$. This weaker soundness premise is what allows the partial program in the degree lower bound.

The axiom reports for `sqrt_spec`, `summaryStable`, `preserve`, `budget` and `replay` list `propext` and `Quot.sound`. Those for `mark_iff` and `separation` also list `Classical.choice`. There are no proof placeholders.

### Machine interpretation by hand

A raw site is the triple of word length, column number and integer payload, with leading zeros recovered from its prescribed width. Each cell of the raw table is empty or stores one payload. Evaluate malformed addresses and words outside the columns as constant no. For a summary use the canonical header as a natural-number identifier. Its rule is the finite accepting-run test with the indicated time and cell constraints. The length guards of `Query.summary` hold by construction. Replies beyond the radius are immaterial because the test discards a run before it could require one.

For a trial unfold a deterministic computation for the stated number of transitions, branching on oracle answers. Fold constant replies into the control. A cutoff and any result other than a negative answer become false leaves. The number of questions and each individual question length are bounded by the number of transitions, since all writes are charged. This gives the formal tree even on branches with inconsistent answers. No future table entry is supplied to build it. Inactive indices can use a false leaf.

The formal proof does not implement a Turing machine interpreter, the encoding, the enumeration, the clocks or the conversion just described. Effectivity for these particular rules and trials, sparsity, the running-time estimates, and the meaning of waiting on the original tapes are hand arguments.

## Finite controls

[checks.py](checks.py) uses integer arithmetic. It tests the following boundaries.

* The 26-step and 31-step runs distinguish the actual-time budget from prefix and final-bound alternatives. There are 61,440 address checks and 117 examples where dropping the dependency padding would make a large-coefficient address too short.
* The union of all possible raw lengths reached through nested calls is computed under just the two length guards, for lengths through 8,192. The first **permitted** length for radius $m$ in this relaxation is $`\max\{m+1,2^{K(m)}\}`$. In the 169 cutoff checks, the strict decrease guard alone raises the threshold at $`m\in\{4,8,9,16\}`$. This corrects the tempting equality with the exponential term at every size. The lower bound uses only the exclusion below that term and begins at 37. Other header fields can increase the length of a real address.
* The 16,348 cumulative reservation bounds cover every stage from 37 to 16,384. Two negative controls drop a prior probe or a timed-out trial's probe at a future length. The first available payload would then change a past reply.
* There are 14,400 waiting bounds and 246 budget splits. In 524,352 timer checks there are 523,084 adjacent steps with equal counter width. The delay is charged once per width. Even on these plateaus the simulated time must increase. These are arithmetic tests of an idealized tick count. The machine proof separately charges the actual work.

## Source coverage and next test

The [precedents](separation.md#precedents) give primary locators. In particular the published comparison includes [Baker, Gill and Solovay, Theorem 5](https://cse.ucdenver.edu/~cscialtman/complexity/Relativizations%20of%20the%20P%3DNP%20Question%20%28Original%29.pdf#page=7) for the combination of coding and reservations. Neither reservations nor decreasing-length coding is claimed as a new method. The [earlier ticket](../logic-oracle/length.md) at `30ac8bea3cc542906c8df498449c5f2fb1647bf4` protected earlier probes at one length. Its query cap and oracle are absent here.

Searches used the program and historical indexes, the academic graph and external sources on bounded halting, relativization, query length and optimal proof systems. Identifier checks included [the 1975 paper](https://doi.org/10.1137/0204037), [the parameterized halting paper](https://doi.org/10.1017/jsl.2024.44) and [Egidy's preprint](https://arxiv.org/abs/2602.02294v1). The last comparison uses version 1, without assuming later publication text is identical. On 27 December 2026 the local graph covered S2AG CS v2 dated November 10, July Crossref links and arXiv release 316 through December 25. Historical semantic vectors were stale. Citation coverage was partial. The comparison leaves priority unresolved.

A separate review should attack the passage from charged machine runs to the short-summary rule first, then test the simultaneous timeout schedule for the degree claim. The finite-target assumption is needed for the substitution argument as stated. Dropping it would require control of the cost across changing descriptions. There is no inference here about unrelativized acceptance or a simulation by two heads.
