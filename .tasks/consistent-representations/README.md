# The complexity of consistent representations

**Planned · awaiting separate authorization.** No start time, run, staffing or tickets are assigned. The previous [information window](../information-dec20b/README.md) has expired. This document authorizes no execution. The [program](../../PROGRAM.md) governs scope and the [supervisor brief](../../SUPERVISOR.md) governs operations.

> When can a computation use one efficient representation that works across every part of a problem? When does enforcing that consistency make conversion expensive?

Spend one eight-hour window testing this question against a published circuit problem, an independent measurement problem and a collective model. Keep the Glasser draft as it stands. The original class program remains inactive. Report changes to representation size separately from simulation time, learning cost and information cost.

## Lead question

[Loconte, Mengel and Vergari, §6, Open Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) ask whether every polynomial-size monotone structured-decomposable probabilistic circuit admits a polynomial-size sum of compatible squares. First reconcile the final [AAAI paper](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6), its input conventions and later results. The last [status search](../../metrics/information-dec20b/j20-timing-monotone-status.md) left priority open. [Gonçalves and Zuidberg Dos Mártires, Appendix](https://arxiv.org/pdf/2612.18359#page=10) embed both classes in a larger one. That comparison leaves the direction here undecided.

For the Boolean test, let $P$ be the output of a smooth monotone structured circuit with $S$ edges on $d$ variables. Seek pointwise equality

```math
P(x)=\sum_{j=1}^{m} f_j(x)^2 .
```

Allow signed real amplitudes, arbitrary univariate input tables, complete redesign and any one common target decomposition tree, even when it differs from the source tree. Count total edges for the explicit squared circuits and their sum under Definitions 1–4. Count sharing according to those definitions. A polynomial simulation must cover every eligible source. A separation must rule out every polynomial-size target. A Boolean counterexample suffices for a negative answer. Check the published domain before claiming a general positive answer from a Boolean construction.

### What the previous window established

* The [Boolean construction](../../metrics/information-dec20b/j20-coins-monotone.md) costs $`2^{O(\sqrt{d\log(S+2)})}`$ edges. Its lower bound restricts degree by layer. A higher-degree square passes the sparse controls. Require a new argument about unrestricted circuits before returning to that test.
* The [signed-source result](../../metrics/information-dec20b/j20-coins-socs.md) and its [independent check](../../metrics/information-dec20b/j20-check-socs.md) address Question 2. The subtraction in that source prevents a direct transfer. [Relative approximation](../../metrics/information-dec20b/j20-coins-inception.md) also leaves exact equality open.
* The [Glasser draft](../../preprints/Glasser.pdf) and [independent checks](../../metrics/information-dec20b/j20-check-born-tv.md) distinguish one complex amplitude from a two-state classical source. At fixed whole-word error, the [compiler](../../metrics/information-dec20b/j20-check-compile.md) gives squared-logarithmic width for explicit two-state trains. Exponential decay of overlap at fixed width gives no exponential width lower bound. Reopen Glasser only if the mechanism reaches a richer model. Count the three starred comparisons once.

## Eight independent assignments

These are proposed responsibilities. Board families identify seats. Use fresh IDs and named owners only after authorization. The first two seats have opposite proof goals. The next four have distinct decisions even if the lead question closes early.

| Seat and family | Decision | First test and useful handback |
|---|---|---|
| 1 · TIMING | Can every eligible monotone circuit be converted exactly? | Replace enumeration of cut-edge labels in the Boolean construction with shared computations. Account for every square, tree split and edge. Show where the cost becomes polynomial or exhibit a family that defeats the proposed construction. |
| 2 · COINS | Can an explicit monotone family force superpolynomial total size? | Allow high-degree corrections and a new common tree. Stress the candidate on inputs with many simultaneous paths. A restriction on how the source paths are reused needs a proof from the target size bound. |
| 3 · VALUE | What makes separate representations consistent across a tree? | Give a checkable condition with a composition bound, or separate two families with the same proposed invariant. Test whether witnesses on overlapping subtrees can be chosen together. Send a prediction to RANK before testing the receiving case. |
| 4 · RANK | Which sequential obstruction survives several output amplitudes? | Starting from the [stationary comparison](../../metrics/information-dec20b/j20-check-ratio.md), allow a vector of amplitudes whose squared norms are summed. Charge both memory width and output dimension. Test the VALUE prediction on a fresh source with declared order and error. Preserve a counterexample if the obstruction disappears. |
| 5 · MIX | Does knowing the balanced partition before measurement reduce exposure? | Compare early and late acquisition in the same physical experiment below. Permit adaptive acquisition and joint decoding. Supply a matched bound or identify an explicit regime of strict improvement. |
| 6 · DEPEND | When can one mixture reuse components across collective levels? | Start from the [checked spectral thresholds](../../metrics/information-dec20b/j20-check-spectral-profile-limit.md) and [collective objective](../../PROGRAM.md#general-representation-theorem). Allow one quadratic component to serve several levels. Seek a computable converse or matched examples refuting a proposed criterion at fixed whole-law error. |
| 7 · CHECK | Does the hidden-partition argument hold? | Independently reconstruct the late-disclosure bounds below. Link to MIX's opening ticket and pin the supervisor proof separately. Record prior exposure and a falsification test before reading the derivation. Then rotate to the strongest consequential claim while admissions permit. |
| 8 · SYNTH | Which claims survive comparison with external results? | First check Question 1 against follow-ups, giving TIMING and COINS exact theorem locations and the first missing hypothesis. Then test a named sketching or measurement problem against MIX's observation model. Record the recipient's decision. Keep literature findings separate from CHECK's verdict. |

### A concrete consistency test

For a trial representation let $v(x)$ collect its real amplitudes, with $`\lVert v(x)\rVert^2=P(x)`$. Across a split $A,B$, make the matrix with row $a$ and column $(b,j)$ equal to $`v_j(a,b)`$. On a single split a nonnegative factorization $`P(a,b)=\sum_j u_j(a)w_j(b)`$ gives a witness $`v_j(a,b)=\sqrt{u_j(a)w_j(b)}`$ with rank at most the number of terms, since each column is a multiple of one vector.

The quantifier to test is whether **one** choice of $v$ keeps these ranks small at **every** edge of **one** tree. VALUE should first price conversion in both directions between these ranks and circuit size, including the output index. A reformulation alone earns no transfer claim. Seek a criterion computable from the source without optimizing over all target amplitudes. Record a composition rule, its assumptions and a prediction for a second model before revealing that test's result. Include a case where dropping a premise breaks the prediction.

### Hidden partitions and measurement timing

The [post-window supervisor argument](../../metrics/information-dec20b/j20-supervisor-report-check.md) is a hand proof awaiting independent review. Preserve its [two-pool response model](../../metrics/information-dec20b/j20-coins-pool-duration-cap.md), site-mass cap, unknown damping and efficiency, integer duration cap $T$, total duration charged, success probability and joint additive tolerance. The partition is fixed independently of protocol randomness given the input. Demand simultaneous answers for every union of its cells. A single subset answer would change the task.

For $n$ sites, $d$ balanced cells in the lower-bound range and tolerance $`\varepsilon`$, the proposed late exposure is $`\Theta(n^3 d/(T^2\varepsilon^3))`$. Test the same worst-case family at three disclosure times.

| Disclosure | What the experiment isolates |
|---|---|
| Before the first measurement | The partition can influence the choice of pools, durations and report. Optimal exposure is open. |
| After the last measurement, before encoding | Acquisition is blind. The encoder can aggregate the estimate into cell masses. This isolates storage savings. |
| After the report is fixed | Both acquisition and encoding are blind. The argument claims logarithmic storage in $n$ at fixed admissible $d$ and fixed tolerance, compared with constant storage when known at encoding. |

CHECK should challenge the independence of physical blocks **before** revealing permutations, the conditional information inequality, balanced padding, interference between bit columns and the positive report construction. Verify exposure and storage separately. MIX should compare exposure with storage unrestricted first, then state any simultaneous guarantee. A storage saving alone leaves the acquisition question open. For an application, name an external observation protocol and prove what changes under its actual assumptions.

## Clock and decisions

Only a new user launch instruction sets elapsed time zero. Record the actual UTC start, fixed admission cutoff at six hours and soft review at eight hours together. Use one supervisor and one schedule. Do not resume the old clock, unclaimed reservations or audit prompts.

| Elapsed time | Supervisor decision |
|---|---|
| 0–1 hour | Confirm the published target and prior art, record the six starting comparisons, test for duplication and verify each first checkpoint. Disclose an earlier resolution immediately and redirect only affected work. |
| 1–4 hours | Protect independent attempts. At hour two record the strongest attempted falsification. Keep a linked graph of prior results, new evidence, failures and verification status. |
| Hour 4 | Compare each route with its best counterexample and the closest published result. Protect promising unresolved proofs. Retire tests that only refine constants, logarithms or isolated examples without deciding a broader claim. |
| 4–6 hours | Concentrate on the consequential gaps. Assign any needed independent reviews before cutoff and identify remaining dependencies. |
| Hour 6 | Stop new tickets, claims and reassignment, including verification. Preserve issued work and allow owners to finish. |
| 6–8 hours | Complete existing checks and compare proofs with the original questions. At hour eight publish the decision and outstanding handbacks, then end scheduled supervision. |
| Late returns | Accept evidence on existing assignments. Record a bounded closeout update for actual returns. No recurring audits, new investigations or automatic extension. |

## What earns another investment

Any one of the following would justify a serious continuation review.

1. Resolve the published monotone simulation question under its actual conventions.
2. Establish a quantitative compatibility theorem with a composition law and a successful prediction across two distinct models.
3. Prove a significant representation separation that survives a materially greater freedom, such as redesigned amplitudes and an optimized common tree.
4. Independently verify the partition theorem and demonstrate a material consequence for a recognized external observation model.

At closeout name the strongest verified claim, strongest counterevidence, closest prior theorem, remaining unproved step and one recommendation under the [external decision rule](../../metrics/2026-12-20-external-benchmarks.md#bounded-next-investigation). Report correctness, formal coverage, priority, impact and staffing separately. If only restricted results survive, preserve them and narrow the program. If existing techniques already explain the apparent gains, recommend moving on. No automatic follow-on sprint.
