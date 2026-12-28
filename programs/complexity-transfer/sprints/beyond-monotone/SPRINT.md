# Lifting beyond monotone computation

[Program](../../README.md) · [Proof register](../../OBLIGATIONS.md) · [Previous closeout](../shared-computation/runs/lift-dec27/reports/2026-12-27-112445-closeout.md) · [Starting argument](CONTROL.md) · [Manifest](../../../../harness/programs/complexity-transfer/sprints/beyond-monotone/sprint.json) · [Workflow](../../../../harness/README.md)

**Closed on 28 December.** This brief preserves the revised assignments and original schedule. The [closeout](runs/lift2-dec27/reports/2026-12-28-034842-closeout.md) records the interruption, revised deadlines and final bounds.

## Revised mandate · close the negation budget gap

**Decision for `lift2-dec27` from hour two onward.** Can one polynomial-size family of separators for the full order-closed promise save a growing number of NOT gates below $\lceil\log_2 P\rceil$? The [one-NOT result](runs/lift2-dec27/tickets/l2-check-circuit/review.md) and the [simultaneous bound](runs/lift2-dec27/tickets/l2-check-uniform/review.md) are internally checked under their named premises. Use them as inputs, retain their conditions and keep the same graph and charge across all budgets at each size.

Fix a choice of the [four-regular family](runs/lift2-dec27/tickets/l2-uniform-host/proof.md) once for all comparisons. Record any choices in its construction and whether the claim holds for every such choice. Here $P=16v$. For each fixed exponent $a$ let $K_a(P)$ be the least number of NOTs at size at most $P^a$, or infinity if none exists. All comparison logs are binary.

* **Lower bound.** The checked inequality $\log_2(2C_k+1)\ge c(\log_2 v+v/2^k)$ forces $K_a(P)\ge\log_2 P-\log_2\log_2 P-O_a(1)$. Seek $K_a(P)\ge\lceil\log_2 P\rceil-O_a(1)$ for each fixed $a$, against arbitrary sharing and redesign.
* **Construction.** The [window construction](runs/lift2-dec27/tickets/l2-escape/bounds.md) allows each fixed saving with a polynomial degree that may grow with the saving. Seek one fixed $a$ and savings $s(P)$ tending to infinity with $K_a(P)\le\lceil\log_2 P\rceil-s(P)$ at every sufficiently large size. Prove acceptance and rejection on the full closures.
* **If neither side closes.** Give the tightest quantitative improvement or a ceiling on a specified method. A saving unbounded only on a subsequence refutes a constant-gap lower bound for that exponent but does not establish a growing saving at every size. State the size set explicitly.

## Team for the remainder of this run

Preserve the eight role identifiers, owners, claims, frozen reviews and original clock. Complete protected work. Use these decisions for subsequent assignments as each seat becomes available. No reopening of the historical host review. The register defaults remain available for existing handbacks. For redirected work use the obligation below explicitly. CHECK takes the reviewed parent's actual obligation.

| Seat | Question | First test and return |
|---|---|---|
| 1 · GLOBAL | Can the exponent improve when the extracted instance has only logarithmic size? | Lower bound, `circuit`. At a fixed size cap quantify the information lost at each negation elimination. Seek a stronger residual cost or prove the limit of that recurrence. |
| 2 · REVERSE | Can expensive repairs be forced across one shared implementation? | Lower bound, `reuse`. Permit arbitrary rewiring and auxiliary signals. Bound the cost on the same separator after optimizing all repairs, counting each physical gate once. |
| 3 · SUPPORT | Can widths grow while one polynomial degree covers every weight window? | Construction, `circuit`. Include threshold selection, storage, shared subcircuits and all complements. Translate window width into a saving at a fixed size exponent. |
| 4 · ESCAPE | Can a direct separator exploit free answers outside the promise to save more NOTs? | Construction, `circuit`. Avoid computing a specified total extension when possible. Stress both full closures. Give the savings, exponent and every permitted input, or the first obstruction. |
| 5 · SYNTH | How much can dependence between NOT gates buy? | Serial versus parallel, `circuit`. Compare at equal size on the same graph. Resolve the cost of unrestricted producers and distinguish weighted threshold results from arbitrary gates. |
| 6 · LOSS | Can the linear lower exponent extend to every bounded-degree expander? | General hosts, `gadget`. Target a log-size lower bound proportional to $v/2^k$. Separate barriers for particular embeddings from bounds for arbitrary circuits. |
| 7 · HOST | Which parts of the budget tradeoff go beyond earlier results? | Attribution, `compare`. Reconcile theorem versions, hypotheses and prior savings at a common polynomial cap. Flag any argument changing graph with budget or degree with saving. |
| 8 · CHECK | Does the strongest new bound hold with the same family and fixed size convention? | Independent verification. Finish the current review. Use a new statement-only assignment, record exposure and freeze the adverse test before a new pin. |

## Common experiment

Use the [vertex ports](CONTROL.md#the-promise-matters) at two addresses. Accept every word above some Alice image and reject every word below some Bob image. For a specified graph family, let $C_k$ be minimum size over circuits correct on these two sets with at most $k$ unary NOT gates, including negated inputs. Count physical gates once, binary AND and OR, free constants, wires, depth and fan-out. Ignore answers outside the promise. The port length is $P=\sum_v 2^{d_v}$ where $d_v$ is degree. Record graph order, port count and exponent together.

The [earlier receiver](../shared-computation/runs/lift-dec27/tickets/lift-game/tseitin.md) distinguishes the raw images, this order closure and a particular total span extension. A cheap unrestricted span computation gives an upper control on the closure. The four-gate raw separator does not decide it. A bound on a fixed extension need not hold for all separators. At zero NOTs monotonicity preserves closure for free. The [small support deduction](CONTROL.md) gives a stronger conditional starting point. A single NOT can have global support.

## Historical opening statement · completed

Retained for audit of the launch assignment. The [historical replication](runs/lift2-dec27/tickets/l2-check/review.md) has returned.

Fix integer $\Delta\ge3$ and real $\alpha\gt0$. For every sufficiently large simple undirected graph on $v$ vertices of maximum degree at most $\Delta$ with at least $\alpha s$ edges leaving every set of $s\le v/2$ vertices, assign any public bits of odd total to its vertices. On each edge either (i) Alice has one address bit and Bob has two data bits, selecting the addressed entry, or (ii) each party has two bits and the edge value is their inner product modulo two. Use the same version on all edges and the full Cartesian product of private assignments. Output any vertex where incident values sum modulo two to a bit different from its charge. A finite rooted binary DAG has a rectangle at each vertex, the full product at its root, children whose union contains the parent, and one answer valid everywhere on each sink. Overlap, enlargement and reuse are unrestricted. Count all physical vertices including sinks. For both versions the minimum is at least $2^{cv/\log_2 v}$ for some $c\gt0$ and size threshold depending only on $\Delta,\alpha$. Identify any external mathematical assumptions needed.

## Supervisor procedure

Use the current run only. At the next accepted staffing or alignment pass, reconcile the live board with the revised team table. Record the active carryovers and the two best bounds at a common exponent in the next report. For CHECK link a new local parent using `--verifies`, disclose only the quantified statement and model before freeze, then pin the exact published evidence. Keep the launch review source unchanged. No new sessions, clock changes or replay of earlier slots.

**External comparison.** Match the [public question](https://opengoat.com/c/pnp/t/3100e2def1a84a373b68133b22b63686b9ea3fc79191038f1f65e294a3a13b11), [degree release](https://github.com/shmcg/lifting/tree/1c9f5388130f439e65dc1f7cbf900ff4863ad0df/PCDAG) and [minor theorem](https://arxiv.org/abs/1901.09349v2). Distinguish cited results from locally checked implications, prior contributions and any independent reproduction. A stale listing cannot establish priority. Compare the [single-negation findings](../../../nonmonotone-computation/sprints/single-negation/runs/sn-dec26/reports/2026-12-27-041346-closeout.md) before investing in a deletion argument. The [pyramid counterexample](../shared-computation/runs/lift-dec27/tickets/lift-check-bare/review.md) rules out unrestricted inference from signed term count.

## Original eight-hour window · 27 December 2026 UTC

Use the shared 15-minute staffing checks and hourly reports. Prefix supervisor events with **[Communication Complexity and Proof-to-Circuit Lifting]** and include the new run ID. Keep old runs closed. Cite published evidence only. Record exact premises, attribution, verification and the effect on the circuit obligation separately.

| Elapsed | Decision |
|---|---|
| Hours 1–2 | Preserve the completed reviews and record remaining assumptions. Apply the revised priorities to available seats. |
| Hour 3 | Compare the two proposed lower bounds and both constructions at a shared polynomial cap. Name the first loss and the cheapest surviving alternative. |
| Hour 4 | Check the arbitrary-producer case, serial dependence and host choice. Concentrate subsequent returns on the strongest threat to the other side. |
| Hour 5 | Reserve independent review of the strongest new result. Start the review before admissions close. |
| Hour 6 · 20:48:42 UTC | Close admissions. Preserve current owners and verification through completion. |
| Hour 8 · 22:48:42 UTC | End recurring work. Report the gap, fixed degree, family, assumptions, independent checks, contrary evidence and any unfinished claims. |

Report the general-host result separately. Do not infer a lower bound for unrestricted Boolean circuits from this promise. No automatic renewal.
