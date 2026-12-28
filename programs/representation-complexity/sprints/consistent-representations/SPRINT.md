# The complexity of consistent representations

**Opening brief and run-specific priorities.** The previous [information window](../../../../.tasks/information-dec20b/README.md) has expired. This document authorizes no execution. The [program](../../../../PROGRAM.md) governs scope and the [shared workflow](../../../../research/README.md) governs operations.

## rep-dec25 priorities

The [mid-sprint allocation](../../../README.md#december-26-mid-sprint-priorities) concentrates follow-ups on three questions.

1. **Compatible squares.** TIMING and COINS test the assumptions of the [reviewed tree simulation](runs/rep-dec25/tickets/cr-joins/review.md) independently. Hold bond dimension fixed while removing the log-range restriction, then allow growing bond at controlled range. A negative result must permit redesign of the common tree wherever the original question permits it.
2. **Collective variables.** DEPEND seeks a rule predicting the list-size exponent from the geometry and dependence of the constraints. Compare equal peak cell mass with different support geometry, and redundant constraints with independent ones. CHECK prioritizes the [general hierarchy](runs/rep-dec25/tickets/cr-dyadic/hierarchy.md) after the current review. Further block counts need to discriminate between competing rules.
3. **Information timing.** MIX tests whether the [early-disclosure criterion](runs/rep-dec25/tickets/cr-timing/review.md) survives a second observation channel. Match task, tolerance, expected duration, information available at each decision and feedback. Separate cost after disclosure from total cost. RANK retains an independent exploration of changing channel support.

VALUE tests the [shared-gate prediction](../../../README.md#cross-program-challenge). SYNTH checks the strongest claimed extension in each area against the closest result under matching assumptions. Defer isolated tolerance, rate and constant improvements unless they distinguish structural hypotheses.

## Opening objective

> When can a computation use one efficient representation that works across every part of a problem? When does enforcing that consistency make conversion expensive?

Spend one eight-hour window testing this question against a published circuit problem, an independent measurement problem and a collective model. Keep the Born machine draft as it stands. The original class program remains inactive. Report changes to representation size separately from simulation time, learning cost and information cost.

Use the [program register](../../OBLIGATIONS.md) for every handback. Name the precise claim, premises, evidence and outstanding implication. For a chain of conversions follow the [same-witness test](../../STRATEGY.md#comparing-conversions) on one instance throughout. Report separately the costs of changing the witness, composing errors and computing the conversion. A local fit at every step does not certify the chain.

## What the search changed

Start with the [23 December comparison](../../../../metrics/2026-12-23-literature.md) and [citation ledger](../../../../.tasks/consistent-representations/screen.tsv). The [full-text additions](../../../../.tasks/consistent-representations/documents.tsv) list the 39 newly indexed documents by URL, digest and page count. The screen found no matching solution to Question 1. Confirm recent changes before relying on that assessment. Credit the fixed-tensor construction and deterministic power rules to the cited authors. Preserve the distinction between exact conversion and inference on a given model. Use the [pinned implementation examples](../../../../graph/knowledge/artifacts.jsonl) to test conventions.

## Lead question

[Loconte, Mengel and Vergari, §6, Open Question 1](https://arxiv.org/pdf/2408.11778v3#page=6) ask whether every polynomial-size monotone structured-decomposable probabilistic circuit admits a polynomial-size sum of compatible squares. The final [AAAI paper](https://ojs.aaai.org/index.php/AAAI/article/download/34100/36255#page=6) and the preprint agree on the lead question. The earlier [status search](../../../../metrics/information-dec20b/j20-timing-monotone-status.md) left priority open. [Gonçalves and Zuidberg Dos Mártires, Appendix](https://arxiv.org/pdf/2612.18359#page=10) embed both classes in a larger one. That comparison leaves the direction here undecided.

For the Boolean test, let $P$ be the output of a smooth monotone structured circuit with $S$ edges on $d$ variables. Seek pointwise equality

```math
P(x)=\sum_{j=1}^{m} f_j(x)^2 .
```

Allow signed real amplitudes, arbitrary univariate input tables, complete redesign and any one common target decomposition tree, even when it differs from the source tree. Count total edges for the explicit squared circuits and their sum under Definitions 1–4. Count sharing according to those definitions. A polynomial simulation must cover every eligible source. A separation must rule out every polynomial-size target. A Boolean counterexample suffices for a negative answer. Check the published domain before claiming a general positive answer from a Boolean construction.

### What the previous window established

* The [Boolean construction](../../../../metrics/information-dec20b/j20-coins-monotone.md) costs $`2^{O(\sqrt{d\log(S+2)})}`$ edges. Its lower bound restricts degree by layer. A higher-degree square passes the sparse controls. Require a new argument about unrestricted circuits before returning to that test.
* The [signed-source result](../../../../metrics/information-dec20b/j20-coins-socs.md) and its [independent check](../../../../metrics/information-dec20b/j20-check-socs.md) address Question 2. The subtraction in that source prevents a direct transfer. [Relative approximation](../../../../metrics/information-dec20b/j20-coins-inception.md) also leaves exact equality open.
* The [Born machine draft](../../../../preprints/BornMachines.pdf) and [independent checks](../../../../metrics/information-dec20b/j20-check-born-tv.md) distinguish one complex amplitude from a two-state classical source. At fixed whole-word error, the [compiler](../../../../metrics/information-dec20b/j20-check-compile.md) gives squared-logarithmic width for explicit two-state trains. Exponential decay of overlap at fixed width gives no exponential width lower bound. Reopen the Born machine investigation only if the mechanism reaches a richer model. Count the three starred comparisons once.

## Eight independent assignments

These are proposed responsibilities. Board families identify seats. Use fresh IDs and named owners only after authorization. The first two seats have opposite proof goals. The next four have distinct decisions even if the lead question closes early.

| Seat and family | Decision | First test and useful handback |
|---|---|---|
| 1 · TIMING | Can every eligible monotone circuit be converted exactly? | Test sharing across separator choices or real bilinear compression at products. Charge list growth through depth. Account for every square, tree split and edge. Show where the cost becomes polynomial or exhibit a family that defeats the proposed construction. |
| 2 · COINS | Can an explicit monotone family force superpolynomial total size? | Allow high-degree corrections and a new common tree. Stress the candidate on inputs with many simultaneous paths. A restriction on how the source paths are reused needs a proof from the target size bound. |
| 3 · VALUE | What makes separate representations consistent across a tree? | Find a source condition predicting whether one amplitude vector exists at low cost. Price its composition or refute the condition with a matched pair. Test whether witnesses on overlapping subtrees can be chosen together. Send a prediction to RANK before testing the receiving case. |
| 4 · RANK | Can extra amplitudes reduce the width needed at fixed error as width grows? | Use the [fixed-width comparison](../../../../metrics/2026-12-23-tree-comparison.md) as a provisional baseline. Seek an effective width versus term-count bound or simulation with redesigned amplitudes. Test VALUE on a fresh source. Declare the tree, order freedom and error. Keep the [stationary case](../../../../metrics/information-dec20b/j20-check-ratio.md) separate. |
| 5 · MIX | Does knowing the balanced partition before measurement reduce exposure? | Compare early and late acquisition in the same physical experiment below. Permit adaptive acquisition and joint decoding. Supply a matched bound or identify an explicit regime of strict improvement. |
| 6 · DEPEND | When can one mixture reuse components across collective levels? | Start from the [checked spectral thresholds](../../../../metrics/information-dec20b/j20-check-spectral-profile-limit.md) and [collective objective](../../../../PROGRAM.md#general-representation-theorem). The count-level penalty already gives one component per count at positive error. Test genuine reuse across levels. Seek a computable converse or matched examples refuting a proposed criterion at fixed whole-law error. |
| 7 · CHECK | Does the hidden-partition argument hold? | Independently reconstruct the late-disclosure bounds below. Link to MIX's opening ticket and pin the supervisor proof separately. Record prior exposure and a falsification test before reading the derivation. Then challenge the branching-tree argument if still consequential and admissions permit. |
| 8 · SYNTH | Which claims survive comparison with external results? | Check new citations, corrections and target conventions since the screen. Send material changes to TIMING and COINS. Then test a named sketching or measurement problem against MIX's observation model. Record the recipient's decision. Keep literature findings separate from CHECK's verdict. |

### Independent review handoff

The supervisor gives CHECK only the mathematical statement before the [first test is frozen](../../../../research/README.md#independent-review). After freeze, supply the matching source and revision below. Use a separate ticket, freeze and pin for each review. The parent identifies the receiving investigation. The verdict covers the pinned source alone.

| Review | Parent | Obligation | Historical source | Full commit on main |
|---|---|---|---|---|
| Opening replication | MIX | partition | [Late disclosure](../../../../metrics/information-dec20b/j20-supervisor-report-check.md) | `d27f426d35af5163930612aee2e0b325535e9bec` |
| Follow-up if justified before cutoff | RANK | robust | [Branching trees](../../../../metrics/2026-12-23-tree-comparison.md) | `3b73557dcd0525ad70d0f40f9d61cf5d6ac6f06f` |

Use `pin` with `--source` for these historical comparisons. Check for later corrections. If the target changes, state the new claim and revision explicitly. At each review distinguish an accepted premise from its application to the larger question. Use the [decision report](../../../../research/REPORT.md) at closeout.

### A concrete consistency test

For a trial representation let $v(x)$ collect its real amplitudes, with $`\lVert v(x)\rVert^2=P(x)`$. Across a split $A,B$, make the matrix with row $a$ and column $(b,j)$ equal to $`v_j(a,b)`$. On a single split a nonnegative factorization $`P(a,b)=\sum_j u_j(a)w_j(b)`$ gives a witness $`v_j(a,b)=\sqrt{u_j(a)w_j(b)}`$ with rank at most the number of terms, since each column is a multiple of one vector.

The quantifier to test is whether **one** choice of $v$ keeps these ranks small at **every** edge of **one** tree. For a specified vector the tree-rank and circuit correspondence is established. Include the output dimension and square costs when using it. A reformulation alone earns no transfer claim. Seek a criterion computable from the source without optimizing over all target amplitudes. Record a composition rule, its assumptions and a prediction for a second model before revealing that test's result. Include a case where dropping a premise breaks the prediction.

### Hidden partitions and measurement timing

The [post-window supervisor argument](../../../../metrics/information-dec20b/j20-supervisor-report-check.md) is a hand proof awaiting independent review. Preserve its [two-pool response model](../../../../metrics/information-dec20b/j20-coins-pool-duration-cap.md), site-mass cap, unknown damping and efficiency, integer duration cap $T$, total duration charged, success probability and joint additive tolerance. The partition is fixed independently of protocol randomness given the input. Demand simultaneous answers for every union of its cells. A single subset answer would change the task.

For $n$ sites, $d$ balanced cells in the lower-bound range and tolerance $`\varepsilon`$, the proposed late exposure is $`\Theta(n^3 d/(T^2\varepsilon^3))`$. Test the same worst-case family at three disclosure times.

| Disclosure | What the experiment isolates |
|---|---|
| Before the first measurement | The partition can influence the choice of pools, durations and report. Optimal exposure is open. |
| After the last measurement, before encoding | Acquisition is blind. The encoder can aggregate the estimate into cell masses. This isolates storage savings. |
| After the report is fixed | Both acquisition and encoding are blind. The argument claims logarithmic storage in $n$ at fixed admissible $d$ and fixed tolerance, compared with constant storage when known at encoding. |

CHECK should challenge the independence of physical blocks **before** revealing permutations, the conditional information inequality, balanced padding, interference between bit columns and the positive report construction. Verify exposure and storage separately. MIX should use calibrated direct observations as a control, compare exposure with storage unrestricted first, then state any simultaneous guarantee. A storage saving alone leaves the acquisition question open. For an application, name an external observation protocol and prove what changes under its actual assumptions.

MIX should run the [observation loss comparison](observation-loss.md) on the same inputs, distinguishing acquisition, representation, computation and timing. Use posterior disagreement on all unions to test the actual tolerance. Treat Bayes squared error as a diagnostic. Preserve the worst-case guarantee and keep CHECK independent of this analysis until its first test is frozen.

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

At closeout name the strongest verified claim, strongest counterevidence, closest prior theorem, remaining unproved step and one recommendation under the [external decision rule](../../../../metrics/2026-12-20-external-benchmarks.md#bounded-next-investigation). Report correctness, formal coverage, priority, impact and staffing separately. If only restricted results survive, preserve them and narrow the program. If existing techniques already explain the apparent gains, recommend moving on. No automatic follow-on sprint.
