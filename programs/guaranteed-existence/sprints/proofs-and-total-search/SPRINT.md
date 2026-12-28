# The cost of certifying guaranteed answers

**Opening brief and run-specific priorities.** [Program](../../README.md) · [Register](../../OBLIGATIONS.md) · [Roster template](../../../../harness/programs/guaranteed-existence/sprints/proofs-and-total-search/sprint.json) · [Run workflow](../../../../harness/README.md)

## total-dec25 priorities

The [mid-sprint allocation](../../../README.md#december-26-mid-sprint-priorities) puts attribution and two independent verification efforts alongside the theorem work.

* **SYNTH** compares the [reviewed separation](runs/total-dec25/tickets/ge-check-nine/review.md) and [joint regularity candidate](runs/total-dec25/reports/2026-12-26-065058-alignment.md) against the earliest cited proof and later versions. The qualitative separation has prior attribution. Compare degree, support, coefficient encoding, auxiliary variables, clause width, occurrence count and simultaneous upper bounds on the same formula. Record what is known, new or unresolved for each claim.
* **CHECK** retains statement-first review of the strongest unverified separation. **PARITY** is the temporary second replication role after its current handback, starting with the [real degree reduction](runs/total-dec25/tickets/ge-primal-degree/record.md) if unexposed. Record exposure and an adverse test before inspecting the proof, reconstruct independently against a fixed revision, and report a discrepancy or replication separately. Prior exposure or authorship requires a different claim for independent credit. This work cannot close a CHECK obligation.
* **ORDER and PRIMAL** seek conditions under which the ordering argument extends to a second class of combinatorial principles. **SURPLUS and UNARY** test those conditions on pigeonhole and count identities. A common explanation should predict a lower bound on an independent family and explain a failure when a premise is dropped. Keep degree, support, real mass and integer mass distinct.
* **LIFT** tests the [transfer to mixtures](../../../README.md#cross-program-challenge). A tighter leading constant or another surplus case merits more time only if it changes the mechanism or the comparison with published work.

Primary benchmark · Göös et al. §2.5 question 3. Independent benchmark · Potechin and Zhang §4 question 2. Work on the stated proof systems and query models. Use [the certificate ledger](../../STRATEGY.md) for every conversion. Reviewers receive a statement without derivation. Assignments are independent even if a control fails.

## Independent opening decisions

| Seat | Question | First test and evidence to return |
|---|---|---|
| 1 · ORDER | Which tournament symmetries let a signed witness survive every weakening? | Derive orbit totals for the smallest signed improvement. Return exact constraint checks, or a weakening that refutes an ansatz based only on degree sequences. |
| 2 · PRIMAL | Can the recursive ordering proof reuse a correction across insertions? | Reconstruct the recurrence in Appendix C. Work on an upper bound independently of ORDER. Count signed multiplicities after cancellation, and verify pointwise equality including mixed triples. |
| 3 · UNARY | Can a structural restriction on support yield a polynomial conversion? | Test dependent columns beyond the minor criterion. Separate finding a basis from bounding an existing identity. Preserve degree, integrality and binary size. Return an explicit transformation or an obstruction. |
| 4 · SURPLUS | Which dual constraints fail when an extra pigeon is admitted? | Compare the first failing event for the two functionality conventions in Potechin and Zhang §4. Count the inputs and axioms. Give an extension criterion or an exact failure for the attempted lift. |
| 5 · PARITY | Can a field-specific certificate retain a directed endpoint guarantee? | Freeze one encoding, one allowed decoder and the permitted auxiliary variables. Test all valid outputs on one parity control. Isolate the first step that uses orientation rather than oddness. |
| 6 · LIFT | Does an existing characterization preserve the cost we actually bound? | Use the exact relation from one theorem. Write both cost inequalities, the direction of reduction and the communication partition. Identify the first width, alphabet or uniformity loss. |
| 7 · CHECK | Is the stated ordering control valid for the full column family? | Freeze independently, reconstruct the dual comparison and distinguish finite enumeration from a general proof. |
| 8 · SYNTH | Which simulation and intersection questions remain after the latest transfers? | Compare Göös et al. questions 3–6 to Buss et al., Li et al. and Alekseev–Gaevoy, then check later citations. Record versions, exact conventions and the receiving decision. |

## Statement for the reviewer

On $n\ge1$ labels take tournament stars with all outgoing edges and each orientation of a directed triangle as violations. Allow every subcube obtained by adding literals to a violation. For weights $y$ on tournaments whose sum on every such subcube lies between minus one and one, the maximum total weight under nonnegativity is $M=n+2\binom n3$. For signed weights the objective is at most $M+\sum_x(v(x)-1)\max(0,-y_x)$ where $v(x)$ counts violations.

The supervisor first gives CHECK only this statement on a ticket verifying the ORDER parent. Record prior exposure and a falsifier before disclosing the source. After freeze pin [metrics/2026-12-25-total-search/ordering.md](../../../../metrics/2026-12-25-total-search/ordering.md) at `0973310e48aeda02d2b3d6c5df159930118f523f`. Require an independent derivation or a counterexample. Separate the external premises, hand argument and finite tests. A new claim needs its own freeze and pin.

## Decisions on the clock

On a separately authorized start use one supervisor and eight distinct owners for this run. Check staffing and review queues every quarter hour. At hours two and four compare the strongest surviving claims to their closest published results. Publish hourly reports with exact revisions, contrary evidence and unresolved assumptions. Rotate work only when a decision changes. A blocked ticket should return the failed implication and a reproducible control.

Stop issuing and claiming at hour six. Use the remaining two hours for work already claimed, review and synthesis. At hour eight give a recommendation, list outstanding owners and stop recurring work. Accept late evidence without reopening.

Continue for a proved new range on a published problem, a verifiable obstruction to an entire simulation, or an explicit transfer with a meaningful cost. A large coefficient in one proof, small numerical LP improvements and black-box evidence relabeled as ordinary hardness do not qualify. Report the cheapest competing certificate.
