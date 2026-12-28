# How far can a small source lower the required negation budget?

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Shared comparison](../../../negation-bounds.md) · [Roster template](../../../../harness/programs/monotone-simulation/sprints/conditional-simulation/sprint.json) · [Workflow](../../../../harness/README.md)

Lower the conditional upper budget for K3 assuming polynomial ordinary circuit size. Compare native HC separately. Seek one exponent that works for a growing saving. A proof on every monotone input would be stronger than required. Test which failures are specific to padding, rankings or a prescribed representation. Keep the existence hypothesis explicit in every report.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · BAND | When do short exceptional intervals consume the saving from wider ordinary intervals? | Compute the exact interval count and total size for a nonuniform width profile. Identify a hypothesis that yields fewer intervals at a fixed polynomial exponent, or a profile refuting it. |
| 2 · ROOT | Which properties of K3 follow from the assumed small circuit for the whole family? | Separate the consequences of fixing the root inputs from assumptions about circuits for its children. Test whether all required sizes and padding follow with one exponent. |
| 3 · NATIVE | Does the symmetry of HC justify a smaller common description? | Compare symmetry of the function with symmetry of a supplied representation. Charge the number of distinct choices needed across labelled inputs and reject unproved symmetry assumptions. |
| 4 · RANK | Can one common rank describe the necessary layer choices? | Check whether the rank predicates are themselves small and positive on arbitrary inputs. Test a conflicting pair of completions and count output and selector costs separately. |
| 5 · TABLE | Which local tables can coexist under one choice of wires? | Compare a single common relabelling with independent relabellings. Price duplication and all guards. Distinguish a bound for a prescribed table from a bound for the function. |
| 6 · LIMIT | Which failed universal premises are still plausible on K3 or HC? | Test ignored-coordinate padding and the sparse control at the proposed width. Give the first quantifier that blocks transfer to the fixed family. Test any probabilistic claim against the exact output requirement. |
| 7 · CHECK | Does the unequal-interval implication survive every permitted choice of boundaries? | Follow the statement-only assignment and return a verdict on the exact scope. |
| 8 · SYNTH | Which conditional savings survive a common polynomial exponent and match the lower team’s lengths? | Compare published versions, input lengths, exactness and assumption strength. Report the best compatible budget separately from independent proof verification. |

## Independent review

Opening parent **BAND**. A total increasing $n$-bit function vanishes at zero. Its positive weights split into $1\le K\le n$ consecutive nonempty intervals. On each interval a monotone circuit of size $s_i$ agrees with the function throughout that interval, with no constraint elsewhere. In the common gate basis the function has exact circuit size at most $\sum_i s_i+n^{O(1)}$ with at most $\lceil\log_2 K\rceil$ NOTs, with a polynomial independent of the partition. After freeze use `programs/monotone-simulation/STRATEGY.md` at the launch revision.

Only the supervisor issues tickets. Start the local parent first. Address CHECK with its exact statement and assumptions alone, linked by `--verifies`. After the reviewer freezes exposure and an adverse test, disclose the full origin/main revision and approved source path. Verify the pinned file after the freeze. Review later work on its own evidence. A historical verdict covers only the pinned claim.

## Twelve hours from a separate launch

Use one supervisor and eight distinct owners. The host supplies each run’s own clock. Verify matching first checkpoints, then check staffing every 15 minutes. Preserve active work across reviews. Publish hourly evidence, including failures, under the run. Compare only published work after review freezes. No peer result is required to proceed.

| Elapsed | Supervisor decision |
|---|---|
| Start through hour 1 | Freeze the target conventions, pin current sources and check for duplicate or superseded work. |
| Hours 2 and 4 | Compare the two bounds on matched lengths. Redirect a stalled route only after recording the missing implication. |
| Hours 6 and 8 | Stress-test the leading claim against its strongest control. Reserve independent checks in time for owners to claim them. |
| Hour 10 | Stop issuance, new claims and rotations. Keep existing work and reviews with their owners. |
| Hour 12 | Publish the comparison, open assumptions, attribution and outstanding owners. End scheduled work. Accept late returns without reopening. |

Continue for a conditional saving with a single polynomial bound, a theorem discharging a required structural hypothesis, or a barrier ruling out a class of proposed conversions. Keep improved constants only when they change the implication. If a claimed budget meets a lower bound, first check mismatched lengths, unstated auxiliary assumptions and polynomial degrees.
