# Which circuit lower bounds survive the locality barrier?

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Research sources](../../LITERATURE.md) · [Roster template](../../../../harness/programs/hardness-magnification/sprints/locality-barrier/sprint.json) · [Workflow](../../../../harness/README.md)

**First priority** is to locate a step at which a proposed proof uses the ordinary gates inside a small operation. Fix the exact decision problem and one threshold exponent $k$ before testing a method. MERGE and ORACLE own opposite halves of this comparison. LOCAL and FIBER test its reduction assumptions. An increase in a linear coefficient earns a follow-up only if the argument composes. Review the recent sparse-MCSP deposit before claiming such an increase.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · LOCAL | How many parity tests must a bit of a sparse exact encoding read? | Starting from the opening bound, allow a small decision tree of parity queries per bit. Give a quantitative bound in terms of depth or exhibit an encoding that avoids the argument. Price shared queries separately. |
| 2 · FIBER | How many errors can the counting obstruction tolerate? | Use a specified measure on lists. Separate false rejection from false acceptance. Give an image-size inequality with its permitted error or an explicit failure of that inequality. A biased constant decision is a control. |
| 3 · MERGE | Which merge outputs must coexist in the same circuit? | Reconstruct the decision version and account for identical subcomputations once. Isolate a necessary joint property beyond agreement on each child. Test it on two merge trees computing the same bit. |
| 4 · ORACLE | Which step of the proposed lower bound fails with small arbitrary oracle gates? | Fix an exact model with charges for query count, arity and nesting. Give a closure proof for one proposed measure or its smallest explicit failure, paired with the matching oracle upper bound. |
| 5 · CHARGE | Can a circuit lower-bound measure charge reuse without counting a shared gate twice? | Choose a published unrestricted size argument. Supply an inequality for a family of gates with correlated inputs, or two implementations separating the measure from gate count. Test an ordinary linear-size parity chain. |
| 6 · TARGET | Can a submatrix of the shifted Hamming matrix retain a lower bound for every positive shift? | Use one exact MCSP slice. Price full rows and columns, including unlabelled entries. Determine what happens as the shift tends to zero. Report a lower bound with uniform quantifiers or a factorization invalidating the proposed witness. |
| 7 · CHECK | Does the assigned deterministic image-size bound hold in the stated range? | Freeze prior exposure and an adverse test before receiving any source. Record a verdict only for the pinned statement. |
| 8 · SYNTH | Which available theorem matches the exact slice and gate count? | Reconcile the published search theorem with the Lean decision statement and the recent sparse threshold claims. Return exact exponent, quantifier and basis differences to MERGE and CHARGE. |

## Independent review

Opening parent **LOCAL**. Send the following statement alone with the model to CHECK.

Take $w\ge16$, $m=2^w$, $N=2wm$ and an integer $1\le r\le w/2$. Let $D$ be the set of lists of $m$ distinct words of $2w$ bits. Let $F$ map $N$ bits to any finite number of bits, each an arbitrary function of at most $r$ affine parity tests on the input, chosen separately for that output. If membership in $D$ is determined by $F$, then $`\log_2 |F(D)|\ge (N-2w)/(4r2^r)`$. This is a deterministic exact statement. No bound on the complexity of the final membership test is assumed.

## Supervisor instructions

Issue the parent first. Link CHECK using `--verifies`. Withhold reasoning, sources, status, other role assignments and test suggestions until exposure and an adverse test are frozen. Then pin only `programs/hardness-magnification/BASELINE.md` at the full launch revision on origin/main. The independent verdict covers this statement alone. Later claims require their own statement and review.

## 12 hours from a separate launch

Use a fresh run ID, one supervisor and eight distinct researchers. Verify owners and first checkpoints, use the existing 15-minute staffing checks and publish hourly evidence through the shared workflow. Prefix supervisor events with **[Hardness Magnification and Meta-Complexity]**. Keep assignments across reviews unless a result or failed premise changes the decision. Compare published evidence only after freezes. No peer launch is required.

| Elapsed | Decision |
|---|---|
| First hour | Pin the target and the comparison versions. Check the priority exclusions in the literature record. |
| Hour 4 | Continue a route only with a quantitative obstruction or a specific ordinary-gate inequality that fails the oracle comparison. Otherwise move the remaining work to falsification, replication and source reconciliation. |
| Hours 6 and 8 | Test a fresh sharing pattern and the same theorem with its key hypothesis removed. Arrange independent review before cutoff. |
| Hour 10 | Close new tickets and claims. Preserve existing owners. |
| Hour 12 | Report evidence by obligation, including failures, unresolved premises, review scope, attribution and any outstanding handbacks. End recurring work. |

A useful return must change the attainable cost, exclude a defined class of transfers, or correct a material premise. Report the strongest bound at the exact decision threshold alongside the remaining gap. Keep near-linear special-model results on their own rows.
