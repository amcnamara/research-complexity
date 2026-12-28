# Can overlapping inputs preserve hardness near the negation limit?

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Shared comparison](../../../negation-bounds.md) · [Roster template](../../../../harness/programs/negation-lower-bounds/sprints/hardness-preservation/sprint.json) · [Workflow](../../../../harness/README.md)

Raise the lower budget on the fixed K3 family, or prove a barrier explaining why a whole class of restrictions cannot do so. Keep native HC separate. Every proposed lower bound must survive unlimited depth, sharing and redesign in the agreed gate basis. An easy family can falsify a method. It cannot replace the target.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · HOST | How much hardness can be attributed to the root rather than the disjoint branches? | Reconstruct the exact K3 input count and integer budget. Compare a root restriction with replacing that input by an easy monotone function. Separate the source of NP-completeness from the lower bound. |
| 2 · RESIDUAL | Can two consecutive arbitrary complemented signals leave the same hard residual? | Track all fixed edges and dependencies of the second signal after the first restriction. Return a repeatable inequality or a pair of signals defeating it. |
| 3 · COPY | Which relaxation of disjointness evades the single-block counting ceiling? | Test bounded multiplicity and growing multiplicity separately. Price private bits, shared bits and any surviving truth table. State when the argument stops applying. |
| 4 · GLOBAL | What can a single small circuit enforce that separate answers on exposed inputs cannot? | Identify a necessary global constraint for the same circuit across all restrictions. Try to violate it with local completions. Charge every shared gate once. |
| 5 · NATIVE | Does a projection to HC preserve the claimed budget after counting every edge bit? | Compare shared vertices with shared edge coordinates. Test for cliques assembled from several panels. Report a verified integer budget or the first failed implication. |
| 6 · SHARE | Can a signed certificate lower bound constrain a redesigned circuit for this same output? | Price distinct terms, cancellations and fan-out separately. Test the cheap tournament witness control before proposing a transfer to K3. Reject a translation that charges only formula size. |
| 7 · CHECK | Does the stated counting ceiling hold throughout the proposed range? | Follow the statement-only assignment. Return a proof or counterexample and the exact scope. |
| 8 · SYNTH | Which prior theorem has the strongest applicable lower budget for these exact targets? | Audit versions, errata, formal artifacts and integer rounding. Record the source of each hypothesis and the first unmatched comparison. Keep priority separate from proof review. |

## Independent review

Opening parent **COPY**. For fixed $C$, if $2^q$ disjoint blocks of $b$ independent bits fit into $n$ bits and $q\ge\log_2 n-\log_2\log_2 n-C$ for all large $n$, every monotone Boolean function on a single such block has polynomial-size monotone circuits in $n$. Use the common gate basis. After freeze use `programs/negation-lower-bounds/STRATEGY.md` at the launch revision.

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

Continue for a larger asymptotic lower budget, a repeatable preservation theorem that avoids the independent-copy ceiling, or a new exclusion of an entire proposed method. Stop optimizing constants and isolated hosts when none changes the comparison. A bound relying on a frozen circuit continuation remains a restricted result.
