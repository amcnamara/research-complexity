# Deterministic continuation and unavoidable work

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Previous closeout](../one-tape-time/runs/tape-dec27/reports/2026-12-27-134544-closeout.md) · [Starting control](CONTROL.md) · [Manifest](../../../../harness/programs/information-transport/sprints/deterministic-continuation/sprint.json) · [Workflow](../../../../harness/README.md)

**First decision.** Can two continuations of the same genuine MCSP prefix force a deterministic machine to pay for more than storing a linear copy? Demand a lower bound on one actual run, with one final verdict. The strongest contrary result would be a cheap common layout serving the proposed family or a proof that the proposed argument has a fixed numerical ceiling.

## Target and failure tests

For $N=2^n$ read the entire truth table in increasing binary address order. Decide exactly whether some circuit of at most $S$ gates computes it. Use binary AND and OR, unary NOT, free primary inputs, fan-out and output selection. Start with free constants and state the price of changing convention. Use fixed finite control and alphabet, one initially blank two-way work tape with one local head, and a separate one-way read-only input that can pause. A step updates only the scanned work cell and moves each head by at most one. Use a permanent endmarker, no clock, oracle, advice or reset. Count all steps through halt, including work after input ends. Explicitly price any supplied length information. Separate head displacements, symbol changes, retained cells and time.

The [one-bit selector](../one-tape-time/runs/tape-dec27/tickets/tape-check-bit/review.md) demonstrates a large timing effect on an auxiliary language. The [last-bit argument](../one-tape-time/runs/tape-dec27/reports/2026-12-27-114544-last-bit.md) has **two YES continuations**. The extra support signal distinguishes them only in a comparison model. The [new control](CONTROL.md) gives genuine YES and NO decisions differing late but a fixed suffix test suffices on the exhibited subfamily. These facts leave three separate tests.

1. Fix the source before the machine where claimed. Specify a prefix cut before the selector is read. Produce a table of legal continuations with actual MCSP labels. Check slack, every gate and the count or proof certifying each NO. Compare different prefixes under the **same** suffixes.
2. Start both suffixes from the same entire configuration. Permit arbitrary encoding, duplicate cells, keeping a complete copy and all delayed work. Show why a guess-and-check branch escapes the specific charge. A deterministic lower bound applicable unchanged to every sound guessed path has a known ceiling.
3. Locate a cost paid on one continuation beyond retention. Give disjoint paid transitions or a bound on multiplicity of charging. For a distributional proof state the order of the machine, source, suffix, exceptional probability and length quantifiers. Use the larger of two costs when only one branch can run.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · PREFIX | Does deterministic agreement force a large live tape before the final symbol? | Own the historical statement below. Test the role of the feedback bit, common configuration and clipping. Seek an inequality that remains informative when the machine retains a full copy. |
| 2 · SOURCE | Can a late suffix force different MCSP answers depending on the earlier prefix? | Audit the suffix control. Construct a large family with crossed answers under common suffixes and exact gate accounting. Challenge every proposed NO by a circuit using the available slack. |
| 3 · MOTION | Which physical actions must occur after the prefix has been stored? | Start with a full sequential copy and arbitrary compressed alternatives. Charge access to the same prepared cells on one real continuation. Test deferred scans and reused crossings before adding costs. |
| 4 · LAYOUT | Can a single cheap implementation serve all proposed continuations? | Seek a universal layout or cheap delayed test for the actual family. Compare a fixed machine, a length-dependent trie and a sound guessed branch. Identify exactly what information the fastest one uses. |
| 5 · SCALE | Which resulting time gains exceed the conditional simulation? | Verify threshold, constants, rounding, machine conventions and source density. Derive the ceiling of each proposed charge for small fixed exponents. Compare with the guessed-circuit upper control. |
| 6 · CHECK | Does the claimed pre-final retention alternative hold with the stated quantifiers? | Freeze prior exposure and an adverse test from the isolated statement. Give separate verdicts for the deterministic claim and guessed-path comparison. |

## Independent opening statement

Send only the following two paragraphs as the mathematical question.

For $N=2^n$ and integral $256n\lceil\log_2 n\rceil\le S\le n^2$, YES means a full table in increasing address order computed with at most $S$ binary AND, binary OR and unary NOT gates, free inputs, fan-out and output selection, and either free or unit-cost constants. There is a family of distributions on YES words chosen before the machine. Use fixed finite control and finite alphabet, one work head on the integer line and a separate pausable forward input with permanent endmarker. A step reads the two scanned symbols, may replace the scanned work symbol, moves that head at most one and advances the input by zero or one. Allow any common initial configuration depending only on length and threshold. No clock, position signal, reset or other storage. Optionally reveal exact membership in the distribution's support at the endmarker only. Require exact deterministic decision on every word, one verdict, arbitrary work after the input. Normalize early decisions by draining with stationary work head.

Consider the cut immediately after advancing past the penultimate symbol before inspecting the final bit. For every fixed such decider and fixed positive move cap $A$, for sufficiently large $n$ the probability that at most $AN$ work moves have occurred and fewer than $cN$ cells differ from their initial values is at most $2^{-\delta S}$ for some positive constants $c,\delta$ depending on the machine and cap. With the support signal, a sound and complete nondeterministic recognizer can have an accepting path with zero work moves and no edits on each support word. Soundness applies to all branches and completeness requires one accepting branch for each YES.

## Supervisor procedure

Use one new supervisor, six distinct researchers and a fresh run ID. Issue PREFIX first and link CHECK via `--verifies` to the new local parent. Until exposure and first test are frozen, withhold sources, proofs, assignments, verdicts and the rest of this brief from CHECK. After freeze pin `review_sources.PREFIX` at `98b2044922641fc50fe29aaeb3e59590d0fe6f0b` using `--source`. Check the linked [source calculation](../one-tape-time/runs/tape-dec27/reports/2026-12-27-104544-chunks.md) and [boundary calculation](../one-tape-time/runs/tape-dec27/reports/2026-12-27-113044-boundaries.md) at the revisions named in the historical argument. Identify exactly which dependencies were assumed. The review covers the isolated statement only. A revised claim needs a new freeze and pin.

Use the [published endpoint comparison](../../STATE.md). At $S=\lfloor N^\mu\rfloor$ a lower exponent $1+g(\mu)$ must strictly exceed $1+d\mu$ for some admissible fixed rational $\mu$ for every possible fixed polynomial degree $d$. An unbounded ratio $g(\mu)/\mu$ along suitable exponents would suffice given matching hypotheses. A fixed power improvement in $S$ or a result only at $S=n^2$ cannot alone establish this. Test the guessed verifier and the [separate-cut counterexample](../one-tape-time/runs/tape-dec27/tickets/tape-check-cuts/review.md). Use published results from other teams only. Leave general comparisons of relabelled cut matrices to Structural Barriers.

## Eight hours from a separate launch

Use the shared 15-minute staffing checks and hourly reports. Prefix supervisor events with **[Information Transport and Machine Lower Bounds]** and include the new run ID. Keep the previous run closed.

| Elapsed | Decision |
|---|---|
| Hour 1 | Record the exact MCSP family, timing, first predicted obstruction and cheapest competing layout. Distinguish control models from the target. |
| Hour 2 | Require an actual continuation matrix or a proved obstruction to constructing it. Redirect auxiliary examples with no costed path to MCSP. |
| Hour 4 | Compare the best one-run charge against a copy, one deferred scan, guessed verification and arbitrary recoding. Quantify any ceiling. |
| Before hour 6 | Start a fresh independent review of the strongest new transfer or obstruction while claims remain open. |
| Hour 6 | Close admissions. Preserve existing owners, supporting evidence and verification. |
| Hour 8 | End recurring work. Record late or unfinished work, exact implications, priority, verification scope and the continuation decision. |

Continue only for a genuine deterministic time improvement, a new proof forcing paid work after retention on genuine instances, or a quantified obstruction that changes a viable route. If all gains require support feedback, an artificial language, multiple answers or an imposed layout, preserve those results and stop this formulation. No automatic renewal.
