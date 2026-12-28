# When does a proof lower bound survive shared computation?

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Research sources](../../LITERATURE.md) · [Roster template](../../../../harness/programs/complexity-transfer/sprints/shared-computation/sprint.json) · [Workflow](../../../../harness/README.md)

**First priority** is the cost of replacing a growing index gadget by a small one while retaining a lower bound for arbitrary rectangle DAGs. Compare against the full-product case and a correlated control on the same refutation. Track resolution width separately from coefficient mass. The second priority is a costed embedding into a specific circuit game. Neither task assumes an unrestricted circuit consequence.

## Opening assignments

| Seat | Question | First test and return |
|---|---|---|
| 1 · TRACE | How does dependence between addresses affect the number of reusable proof states? | Use the opening inequality. Compare address families with the same individual projections and different joint projections. Give an optimum for a stated class or a cheaper redesigned protocol. |
| 2 · WIDTH | Which proof parameter is large on the proposed source family? | Give an explicit width witness for one bounded-width contradiction, or a short refutation. Compare with the four-occurrence negative control before importing a signed bound. |
| 3 · GADGET | How small can the gadget be before the selected lifting estimate loses its force? | Compare logarithmic and linear width with $m=\lceil(\log n)^3\rceil$ addresses. Target the linear-width loss in Theorem 11, then test a fixed range. Use the singleton gadget as a control. |
| 4 · MERGE | Can a lower-bound witness charge one rectangle reached through many parents just once? | Use the graph of feasible pairs, with arbitrary overlapping child covers. Prove a charge for all such graphs or give two DAGs for one relation defeating the proposed charge. |
| 5 · GAME | Which lifted answers remain valid when a circuit may return any legal coordinate? | Give explicit row and column maps and terminal rules in both directions for a named separator. Price fan-out and output labels. Exhibit a failing pair if an unrestricted differing bit can reverse the game. |
| 6 · SIGNED | Can signed support or mass survive a change from a partition to a covering DAG? | Try the degree and mass controls on the very same inputs. Give an explicit cost conversion or a cheap protocol paying no corresponding charge. Check arbitrary helper assignments. |
| 7 · CHECK | Does the stated size estimate hold for every permitted address set? | Freeze exposure and an independent adverse test. After pinning, report the verdict for the supplied statement only. |
| 8 · SYNTH | What is the strongest applicable lifting theorem with the exact proposed gadget? | Compare explicit parameter ranges in the full papers, later deposits and formal artifacts. Return the first change of model to GADGET and GAME. Recheck the status of the constant-size question. |

## Independent review

Opening parent **TRACE**. Send the following statement alone with the model to CHECK.

Let $F$ be an unsatisfiable CNF on $n$ bits with a resolution refutation DAG whose nodes are non-tautological clauses. Use only binary resolutions with both pivot signs absent from the resolvent. At node $u$ write $V_u$ for its variables and $i_u$ for its pivot if derived. Alice holds $a\in A$ for any nonempty $A\subseteq[m]^n$, Bob holds $`b\in(\{0,1\}^m)^n`$, and $z_i=b_i[a_i]$. Put $`p(S)=|\pi_S A|`$. A rooted binary rectangle DAG finding an input clause falsified by $z$ needs at most $`\sum_{u\ \mathrm{axiom}}p(V_u)+\sum_{u\ \mathrm{derived}}(2p(V_u\cup\{i_u\})-p(V_u))`$ nodes including sinks. The root covers all pairs, each internal rectangle is covered by its two children, and the output must be valid on the entire sink rectangle. Reuse is free.

## Supervisor instructions

Issue the parent first. Link CHECK using `--verifies`. Withhold reasoning, sources, status, other role assignments and test suggestions until exposure and an adverse test are frozen. Then pin only `programs/complexity-transfer/BASELINE.md` at the full launch revision on origin/main. The independent verdict covers this statement alone. Later claims require their own statement and review.

## 8 hours from a separate launch

Use a fresh run ID, one supervisor and eight distinct researchers. Verify owners and first checkpoints, use the existing 15-minute staffing checks and publish hourly evidence through the shared workflow. Prefix supervisor events with **[Communication Complexity and Proof-to-Circuit Lifting]**. Keep assignments across reviews unless a result or failed premise changes the decision. Compare published evidence only after freezes. No peer launch is required.

| Elapsed | Decision |
|---|---|
| First hour | Pin the target and the comparison versions. Check the priority exclusions in the literature record. |
| Hour 2 | Select the best matched width, gadget and terminal rule. Discard transfers already contradicted by the narrow refutation. |
| Hour 4 | Require a bound that survives an adversarial merge or a quantified limitation on a class of conversions. Send a fresh statement for review. |
| Hour 6 | Close new tickets and claims. Preserve existing owners. |
| Hour 8 | Report evidence by obligation, including failures, unresolved premises, review scope, attribution and any outstanding handbacks. End recurring work. |

Count a proof-to-circuit transfer only after a complete model comparison. A smaller gadget theorem or a controlled separation of width, mass and reusable state count is valuable independently. Preserve this distinction in the final report.
