# How hard is it to certify independence from the input order?

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Research sources](../../LITERATURE.md) · [Roster template](../../../../harness/programs/uniformity-logic/sprints/bounded-invariance/sprint.json) · [Workflow](../../../../harness/README.md)

**First priority.** Decide whether a sharply restricted family of order tests still captures the full cost of checking every bounded size. Compare it to a nearby family for which a uniform checker can be proved. The second priority is a speedup or model limitation that survives a change of encoding. Record the description, size bound, clock, and dependence of the running time on the description.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · PATH | How far can the path test compress a general counterexample? | Check the digraph extension with permutation matrices. Improve its bound or identify the precise encoding cost. |
| 2 · SYNTAX | Can the two-head path evaluator capture the full inspector with a square-root head-distance cap? | Attack malformed computations and the lag calculation in the [candidate](../../TWO-HEADS.md). Verify the smaller-cap algorithm and compare with a decidable logical fragment. |
| 3 · CLOCK | Does the unary halting reduction preserve one polynomial per description under tighter distance caps? | Check the exact length map and both problem polarities. Try smaller caps with verified padding. Keep the compiler independent of the bound. |
| 4 · PROOF | Can the path language uniformly inspect the soundness of all clocked proof producers? | Include malformed outputs, falsifying assignments and padding. Contrast translation time with one known mass separation. |
| 5 · SYMMETRY | Does any known obstruction to a symmetric evaluator restrict a general inspector? | Pin the permitted queries. Exhibit an uncharged preprocessing step or prove that the encoding controls it. |
| 6 · ORACLE | Where must a proposed nonexistence proof use more than oracle access? | Choose a published oracle, match access for evaluator and translator and test one implication at a time. |
| 7 · CHECK | Is the bounded path statement correct in every stated parameter, including its labelling fraction? | Freeze previous exposure and an adverse test before any proof is supplied. Return a verdict just on the assigned statement. |
| 8 · SYNTH | Which exact restrictions would make a path or halting result an advance on the published equivalences? | Check theorem versions and distinguish effective exponents, length optimality and query closure. Record the nearest prior result for each claim. |

## Independent review

Opening parent **PATH**. Send the following statement alone with the model to CHECK.

Let $r$ be a fixed positive integer and $B(x,y)$ a deterministic polynomial-time predicate supplied with a clock, for bit strings of lengths $m$ and $m^r$ with $m\ge 1$. One can effectively build a fixed polynomial-time bit program on labelled digraphs, zero off directed paths, such that for every $n\ge 1$ a path of at most $2(1+n+n^r)$ vertices has two labellings with different answers iff $B$ has an accepting pair for some $m\le n$. In the positive case swapping just labels 1 and 2 at the first two path positions can witness the difference. At size $2(1+m+m^r)$ the acceptance fraction among uniform path labellings is the number of accepting pairs divided by $2^{1+m+m^r}$. No density or time lower bound is asserted.

## Supervisor instructions

Issue the parent first. Link CHECK using `--verifies`. Withhold reasoning, sources, status, other role assignments and test suggestions until exposure and an adverse test are frozen. Then pin only `programs/uniformity-logic/BASELINE.md` at the full launch revision on origin/main. The independent verdict covers this statement alone. Later claims require their own statement and review.

Give the two-head reduction a separate review linked to SYNTAX. After a fresh freeze, use `programs/uniformity-logic/TWO-HEADS.md` at the launch revision for the original claim. If SYNTAX changes the claim, pin the revised published proof separately. Record any prior exposure and distinguish the reduction from the smaller-cap algorithm.

## 12 hours from a separate launch

Use a fresh run ID, one supervisor and eight distinct researchers. Verify owners and first checkpoints, use the existing 15-minute staffing checks and publish hourly evidence through the shared workflow. Prefix supervisor events with **[Uniformity, Logic and Computational Self-Reference]**. Keep assignments across reviews unless a result or failed premise changes the decision. Compare published evidence only after freezes. No peer launch is required.

| Elapsed | Decision |
|---|---|
| First hour | Pin the target and the comparison versions. Check the priority exclusions in the literature record. |
| Hour 2 | Freeze the translations, unary size and allowed dependence on the description. Separate global invariance from bounded inspection. |
| Hour 5 | Decide whether the two-head comparison survives. Require a fresh review before credit. Keep other fragments only with a uniform translation or algorithm. |
| Hour 8 | Spend remaining admissions on the cleanest boundary with two directions, or on an explicit barrier to its proof. |
| Hour 10 | Close new tickets and claims. Preserve existing owners. |
| Hour 12 | Report evidence by obligation, including failures, unresolved premises, review scope, attribution and any outstanding handbacks. End recurring work. |

Retire any claimed separation that needs a computable exponent, a fixed logic for the inspector or arbitrary preprocessing unless that restriction is derived from the target. Preserve a proved fragment result in its own scope. No additional run is implied by this brief.
