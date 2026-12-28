# One reusable report or one question at a time?

**Closed on independent confirmation · 20 December 2026.** The [verified result](../../metrics/decision-comparison/README.md) is $`D_3=D_4=1/6`$. Launch was at 06:16:43 UTC, confirmation at 06:18:48 and admissions closed at 06:19:45. All eight owners returned their work by 06:21:10. The original scope, assignments and review times follow for reference.

Imagine two sensors. The first can match the second on any yes/no question chosen before the observation. How accurately can the first produce a single four-way report that works for **every** question asked afterward? The only resources varied here are the number of reports and the time at which the question becomes known. Unlimited computation is allowed.

## Success and scope

Determine the exact worst-case simulation error $D_4$ under the [finite model and total variation convention](../../metrics/decision-comparison/README.md#the-question). Supply a universal upper bound, an admissible matching example and an independent check. Opening bounds are $1/6$ and $1/4$. The [three-report argument](../../metrics/decision-comparison/README.md#upper-bound-by-combining-separately-valid-answers) gives $D_3=1/6$ pending independent review.

A strict improvement to either four-report bound counts as partial progress. A counterexample to an opening argument warrants immediate review. A numerical optimum or a result under a symmetry assumption alone does not close the question. If the exact constant is known, verify the correspondence and record it as prior work. Keep mathematical validity and novelty separate.

All inputs are explicitly specified finite probability tables. Use only their observations, event questions, randomized reporting rules and bounded decision payoffs. Exclude SAT, witness search, cryptographic problems and transfers to algorithms for those problems. Do not import the old generator, assignments or stopping conditions. This is an independent question in statistical decision theory. No result here changes [the class obligations](../../archive/ledgers/OBLIGATIONS.md) or [the project goal](../../GOAL.md).

## Opening work

The board opened at revision 1890 with no outstanding claims. Each seat has one addressed ticket. All eight owners posted matching first checkpoints before 06:18 UTC. No seat was vacant or between tickets. The independent reviewer should reconstruct both bounds separately from the authors.

| Seat | Work | Ticket | Session and board owner |
|---|---|---|---|
| 1 | Universal reporting rule | `dc-common-rule` | `01a29218-b147-79b2-8510-9f47fa52cf35` |
| 2 | Four-report example | `dc-example` | `01a29218-b186-7470-832a-4e1b5a3f8864` |
| 3 | Pattern geometry | `dc-patterns` | `01a29218-b1db-74e3-b4d3-6e217362c34e` |
| 4 | Rational lower certificate | `dc-dual` | `01a29218-b241-7d73-adab-024b63bb6317` |
| 5 | Decision payoffs | `dc-payoff` | `01a29218-b2c1-7b20-b984-35faa4d1cedc` |
| 6 | Lean averaging | `dc-lean` | `01a29218-b322-7a61-99f3-0557972eb93a` |
| 7 | Independent review | `dc-review` | `01a29218-b3cd-7410-a77e-f8909e087f99` |
| 8 | Prior theorems | `dc-priority` | `01a29218-b4ac-7fd2-97a8-c09319b60633` |

Supervisor `01a29218-414d-7f51-8b7f-67033ec47cc2` maintains the evidence log. Use the project ticket helper with the fixed six-hour cutoff. Only the supervisor may register further tests within these assignments. Check the board and log before each checkpoint. No new tickets after cutoff. Close issued work with evidence, including any late returns.

The two-hour review is at 08:16:43 UTC, followed by reviews at 10:16:43, 12:16:43 and 14:16:43. Supervision runs in one persistent session with UTC quarter-hour checks. The earlier sessions belonged to the former checkout.

## Questions

| Seat | Question | Required evidence |
|---|---|---|
| 1 · Construction | Can all seven binary questions reduce the upper bound below $1/4$? | A common reporting rule with a proved error on every state |
| 2 · Construction | Does a four-report experiment force more than $1/6$? | Explicit rows, binary rules for every subset, and a lower bound against every common rule |
| 3 · Geometry | Is the [128-pattern formulation](../../metrics/decision-comparison/README.md#a-finite-formulation-for-independent-review) exact? | Check both directions, including states with zero entries and the order of quantifiers |
| 4 · Lower bounds | What obstruction can certify an optimal error? | A rational inequality valid for every stochastic rule, checked on the proposed example |
| 5 · Decision theory | How much expected payoff can a user lose with payoffs in $[0,1]$? | Prove or refute the equality with the same TV constant when the prior and payoff table can vary. State the action count explicitly |
| 6 · Formalization | Which step of the universal bound carries the constant? | Extend the count lemmas to the real-valued averaging step, or formalize a new decisive inequality if the upper bound changes |
| 7 · Independent review | Can the three-report result or either four-report bound fail? | Reconstruct the argument without relying on the supplied checker. Test degenerate rows, mixtures, and state-dependent choices of rules |
| 8 · Prior work | Is this sharp comparison already known? | Compare the exact quantifiers with Blackwell comparison, zonotope order and Le Cam deficiency for finitely many actions. Record theorem numbers, normalizations and any missing hypotheses |

## Review and stop

- **At launch** confirm a fresh board window and the agreed staffing. Release only the assignments above. The supervisor owns the evidence log. A previous window cannot authorize work.
- **At two hours** review the three-report proof, literature match and finite formulation. If a premise fails, suspend dependent work and preserve the counterexample.
- **At four hours** compare certified bounds. Require a reproducible witness or a proof of a universal inequality for each claimed change. A floating-point result is a conjecture.
- **At six hours** close admissions. Exchange certificates for independent replay. Check the total variation factor of two, the shared rule across states and every event constraint.
- **By eight hours** close on a verified exact value, established prior resolution, documented obstruction or timeout. Stop early on a verified resolution. Do not automatically expand to five reports or resume any previous programme.

Record each result in [the working record](../../metrics/decision-comparison/README.md) or a linked note with assumptions, owner, revision, verification and nearest prior theorem. The final handback gives the best interval, what remains open, independent verification and novelty status separately. Report class obligations as unchanged.
