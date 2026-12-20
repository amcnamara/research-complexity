# The computational value of information

> Develop a general mathematical theory of computational representation and information conversion that identifies the structural invariants governing representation, simulation, learning and information costs, establishes quantitative laws for their composition, and predicts the possibilities and limitations of efficient conversion across distinct mathematical settings.

**Standing research program · 20 December 2026.** The [first sensor sprint](metrics/decision-comparison/README.md) is complete. The [second sprint](.tasks/information-dec20b/README.md) continues from the [first window’s comparison](metrics/information-dec20/README.md#1345-utc--final-comparison). The [opening questions](metrics/information-dec20b/README.md#opening-comparison) supply baselines for the current priorities. The board records live leases. Follow the [research tree](https://amcnamara.github.io/research-p-vs-np/) from an open question to its earlier results, assumptions and evidence.

## External standard for continuation

The objective above is a hypothesis about what can be unified. The program earns further investment through results of independent importance. Finish the current sprint under its existing clock and preserve promising proofs. The [bounded external review](metrics/2026-12-20-external-benchmarks.md) takes precedence over routine generalizations when selecting successors and is the next substantial investigation. Its first priority is a published question whose resolution or prior solution can be checked.

* **Recognized open problem.** Give a primary source with a precise question, check later resolutions and map the proof to every hypothesis. Lead with the [three starred comparisons in Glasser et al.](metrics/information-dec20b/j20-bertini.md). Count their common mechanism once.
* **Conversion barrier.** Start from an established resource characterization. Price the same conversion under a natural restriction, including the cost unit, allowed randomness, simulation error and all free operations. Distinguish an exponential label count from the bits needed to select a label.
* **Consequence for another field.** Name the external task, current best method, available observations and the capability or limitation that changes. Require a match to the receiving field’s assumptions.

At the decision, expand for a significant resolved open problem, continue aggressively for a material strengthening of resource theory, narrow to independently significant results if unification fails, or move elsewhere if established methods explain most claims. Separate mathematical correctness, prior art, importance and verification. Preserve the discoveries under every outcome. The current clock authorizes no additional window.

## Transfer across computational models

The timing of decisions and the form of available information remain central. Collective variables are the first setting for developing this theory. Sequential generation and reusable reports supply independent tests of its reach.

**What counts as transfer.** State a principle once and derive a quantitative prediction in at least two computational models. Identify the common object, the conversion in each direction, and the error and resource losses. Test a boundary where a hypothesis fails. Distinguish a change of notation from a theorem that gives a new construction, converse or separation. A broad theory remains open.

### Testing a structural prediction

1. **Invariant.** Define a quantity from the source, the allowed operations and the target model. Specify the transformations under which it is unchanged or monotone. Separate a formula that optimizes over all solutions from one that can be evaluated independently of the conversion.
2. **Composition.** Give a rule or bound for combining instances in series or in parallel. Specify independence, shared inputs, reachability, approximation and which resources can be reused. Exhibit a failed converse when a restriction matters.
3. **Prediction.** For a fresh transfer, record the predicted regime, assumptions and a falsifying example or test before evaluating the receiving family. Then seek a construction and a converse at matched accuracy. Record prior exposure. Label results used to formulate the principle as retrospective evidence.
4. **Scope.** Report exactly which costs the same quantity controls. Look for tasks with equal invariant and different costs to locate missing hypotheses. The possibility that incompatible local descriptions drive global expense is a conjecture among several. Preserve counterexamples.

The [shared decoder test](metrics/information-dec20b/j20-check-transfer.md) relates several descriptions of one finite channel. The [sensor comparison](metrics/information-dec20b/j20-sensors.md) asks whether a quantity computed from separate observation devices predicts the ability to learn, simulate and recognize a representation obstruction under collective measurements. A further test is to determine what survives when the observations lose their site identities. The general theory remains open.

### Comparing costs

Track four costs on the same task wherever possible.

| Cost | What to specify |
|---|---|
| Representation | Description length and precision, number of components or states, and permitted latent structure |
| Simulation | Time, working memory, randomness, interaction and the error on the requested output |
| Learning | Unknown family, observations or queries, sample count, training time and the required output of the learner |
| Information | What is available to each party and when, information revealed, and physical communication separately |

Start with the [shared decoder comparison](metrics/information-dec20b/j20-transfer.md), which transfers a mixture bound to one-way simulation and a single memory cut. Its learning control varies the unknown family while keeping the individual representation costs fixed. Look for a principle that also handles consistency across many cuts or questions. These are program-wide tests. The four collective-variable outcomes below remain the specific goals of the current sprint.

## Priorities for the remaining sprint

Advance each question independently. Give a theorem with a stated range of models, a construction with a resource bound, or a counterexample that rules out a proposed general criterion. The opening tests below supply evidence and starting points. These priorities govern follow-ups.

1. **When do efficient representations admit efficient sequential realization?** RANK should extract a condition on the representations at successive cuts that can be tested without already knowing a generator. Bound the memory and whole-sequence error it guarantees. Seek a converse or exhibit the missing parameter. Test both [positive transitions](metrics/information-dec20/i20-synth-rank.md) and the [rank-two obstruction](metrics/information-dec20/i20-check-two.md). Allow the competing instrument to change at every time and horizon. Charge persistent classical control.
2. **What does it cost to convert question-specific information into reusable information?** Fix an experiment, a question family and an error test. Compare choosing an encoder after seeing the question with building a summary before it arrives. State whether answers must come from one common report and whether repeated questions are allowed. VALUE tests an operational measure and its behavior under composition. COINS seeks coding and converse bounds with explicit side information and seed budgets. TIMING tests what changes when communication can be delayed, pricing received information and wire traffic separately. Compare predictions on a common family, starting from [event simulation](metrics/information-dec20/i20-check-value.md) and [report coding](metrics/information-dec20/i20-check-private.md). A translation between their error criteria needs proof.
3. **Collective-variable representations.** Develop a quantitative theory of collective-variable representations that characterizes when higher-order interactions can be compressed into simpler computational models, and when irreducible microscopic dependencies force exponential representation costs.

## General representation theorem

**Target for the current sprint.** For a specified family of growing systems, derive matching upper and lower bounds on the number of visible lower-order components needed at fixed whole-word total variation error. Seek a criterion in terms of the information carried by the collective variables, the cost of imposing their level sets, and the microscopic dependence that remains within levels. Give a construction and a converse for the same comparator. Begin with pairwise Gibbs components, a single hidden mixture label, and unrestricted strengths. State any changes to the allowed graph, precision, latent variables, or error metric.

Make the proposed quantities checkable from the family description or specified observations. Minimize over an explicit class of summaries with a stated description budget. An arbitrary real number can encode the entire configuration. A formula that simply renames optimal mixture size does not resolve the target. Start with [conditional mixture bounds](metrics/information-dec20b/j20-representation.md) and test where shared components across levels invalidate a proposed converse. Report polynomial, intermediate and exponential regimes separately. If the two bounds fail to match, give a separating family or identify the precise missing implication.

### Four outcomes within the third objective

| Outcome | Test for this sprint | Earlier evidence and required controls |
|---|---|---|
| Geometry | Which level sets admit efficient pairwise representations uniformly over quadratic backgrounds? Find a verifiable criterion, with dependence on measurement resolution. | Compare [weighted intervals](metrics/information-dec20b/j20-mix-interval.md) with [central quadratic levels](metrics/information-dec20b/j20-check-level.md) and [bands](metrics/information-dec20b/j20-check-band.md). |
| Decomposition | Separate the cost of the summary from residual higher-order dependence. Prove an upper construction under explicit hypotheses and test the converse on the same laws. | The [checked entropy bound](metrics/information-dec20b/j20-check-summary.md) assumes a strong disjoint family, a bound on total squared top coefficients and bounded average log odds. Test the necessity of each assumption against [collective counts](metrics/information-dec20b/j20-depend.md). |
| Computational accessibility | On the same class, separately price description, learning from specified observations, sampling, and inference. Determine when a short description gives algorithms with explicit accuracy and runtime. | [Unknown blocks](metrics/information-dec20b/j20-check-learning.md) separate efficient learning and sampling from the number of pairwise labels. Test what happens with unknown potentials or partial observations. |
| Identifiability | For a specified measurement protocol, bound the range of representation costs compatible with its data. Find an additional observation that distinguishes easy and expensive laws, quantify sampling error, or prove that the proposed observations still fail. | [Matched fourth-order laws](metrics/information-dec20b/j20-check-matched.md) agree on the joint law of the count with each triple. Separate those tables from simultaneous full-word samples. Challenge the proposed test using a second family. |

The collective-variable theorem is an open target. Preserve independent work on sequential realization and reusable information. The [reset clock](.tasks/information-dec20b/README.md#board-clock-in-utc) governs the current sprint.

CHECK challenges a consequential implication by a distinct method. SYNTH tests a primary theorem against another owner's missing hypothesis. At each review identify which class of models is newly covered, which proposed implication failed, and what remains open. Preserve an unfinished general argument across routine reviews. Admit a secondary term, logarithmic improvement, smaller example or special constant only when its outcome decides a named structural question. Record that implication before spending another ticket on the refinement.

## Starting evidence for the three outcomes

| Outcome | Strongest starting evidence here | What would change our understanding |
|---|---|---|
| **Comparable performance across models** | [Family 885](branches/information-received-after-a-late-cubic-parity-challenge.md) bounds information received after a fresh question even with prior input-independent entanglement. An available protocol attains the order on independent columns. | Give a simulation or a matching converse for a growing family with **the same** inputs, success criterion, resource accounting and timing. A growing separation under those conditions is equally informative. |
| **Availability versus usefulness** | [Family 2246](metrics/decision-comparison/dc-patterns.md) fixes the sharp three- and four-report loss at one sixth. [Product examples](metrics/2026-12-20-report-communication.md) suggest almost complete loss despite greater mutual information. | Determine a sharp asymptotic dependence on report count or identify an operational quantity that predicts loss across experiments and composes under repetition. |
| **Limits of mixture representations** | [Families 442](branches/four-coupled-words-for-dense-pairwise-mixtures.md), [703](branches/optimal-pairwise-moment-on-triple-products.md) and [738](branches/pairwise-menus-for-positive-triples.md) give an exponential obstruction, an exact single-component optimum and a constructive mixture upper bound for positive triples. | Determine the optimal rate for growing products, or show which dependencies preserve or destroy the obstruction for genuinely interacting targets. |

The one-sixth theorem settles a finite extremum in the second row. The product construction only needs the example. Neither the late-message bound nor the mixture lower bound follows from the finite theorem. The [communication calculations](metrics/2026-12-20-report-communication.md) and [dependent-triple transfer](metrics/2026-12-20-dependent-triples.md) are handwritten proposals for independent checking. No priority claim follows from the local record.

Study finite probability laws, communication protocols, restricted randomized models, decision problems, information inequalities and representation costs. Work on derandomization, algebraic certificates or semidefinite representations when it changes a precise guarantee in these questions. Keep previous class objectives, solver research, cryptography and transfers to them outside this program. [GOAL.md](GOAL.md) and the [historical class register](OBLIGATIONS.md) are preserved. Success here is measured by the three outcomes above.

## Six investigations with different decisions

These are the original starting tests. The [new allocation](.tasks/information-dec20b/README.md#roster) supersedes them for the second window. The letters in parentheses are board families. Independently validate pending premises before building on them. Use the signed records for precise model definitions.

### Timing of a late question (TIMING)

Compare the [receiver information lower bound](branches/information-received-after-a-late-cubic-parity-challenge.md) with the [achievable message cost](branches/the-entropy-of-the-messages-after-a-cubic-challenge.md) for a fresh linear question about a cubic statistic. Fix independent fair bits at ordered sites. Charge every crossed cut, including repeated sends, and compare at the same bias. Can dependent **columns** force asymptotically more cost than independent columns of the same rank? Start with each basis vector repeated in two distant runs. Compare the sum of cut ranks and the cost of collecting a sufficient summary. A matching bound on repetitions should lead to an arbitrary-layout criterion. A failure should isolate a second parameter. Keep [correlated input flags](branches/what-a-correlated-success-flag-costs-at-the-late-cubic-question.md) separate.

### Shared and private randomness (COINS)

In the [three-label erasure problem](metrics/2026-12-20-report-communication.md#one-message-to-repair-the-product-experiment) Alice sees the whole word and Bob alone sees the erasures. Price one fixed-length message with vanishing worst-input **report-only** TV. Does private randomness reach the shared rate, or incur a positive excess? Try correlating outputs with the mask while preserving each target row. Bound the resulting conditional entropy loss or construct a protocol that exploits it. Requiring joint mask accuracy silently strengthens the problem. If the rate is found, determine how it varies with a limited shared seed.

### How much useful information survives? (VALUE)

For $K$ reports let $`D_K`$ be the largest worst-state simulation error when every advance event is exactly reproducible. Examine [the proposed overlap bounds](metrics/2026-12-20-report-communication.md#a-general-bound-in-the-opposite-direction). Does $`-\log(1-D_K)/\log K`$ have a limit? Seek a nonproduct family improving the ternary exponent $`\log(6/5)/\log 3`$ or a universal overlap argument improving the power $`1/2`$. A small alphabet calculation earns follow-up if it changes an exponent or invalidates an attempted composition law. Compare products of distinct states with repeated measurements of one latent state.

### Compatible semidefinite representations (RANK)

The [archived rank argument](branches/approximate-psd-ranks-of-the-two-cubic-totals.md) permits unrelated approximations at each cut. Investigate whether individually small fits can be realized by a single sequential generator. On a finite string distribution, compare PSD rank of each **full** prefix–suffix probability matrix with the memory dimension of one sequence of quantum instruments generating that law without free shared randomness. Begin with three cuts and exact real factors. Check compatibility by requiring the same middle transition to transport all conditional states. Then ask whether a separation survives fixed TV error. Fitting only two partial totals loses data. A lower bound relying on rounded entries leaves the real-factor question open.

### Cost of mixing simple models (MIX)

Take identical positive triple laws $`p(t)=(1+\rho(-1)^{|t|})/8`$ with fixed $`0\lt\rho\lt1`$. For $r$ copies minimize the number of visible pairwise Gibbs components at $`\sum_x P(x)^2/Q(x)\le2`$. Do edges across triples improve the asymptotic log count per triple compared with mixtures whose components factor by block? The [one-law optimum](branches/optimal-pairwise-moment-on-triple-products.md) does not decide this. Test a two-block construction against the [envelope bound](branches/pairwise-menus-for-positive-triples.md). Track the error when taking powers. A fixed cost of two per block multiplies. A promising construction needs a global error guarantee or a repeatable pointwise envelope.

### Dependence beyond product targets (DEPEND)

Starting with the [conditional comparison](metrics/2026-12-20-dependent-triples.md), determine whether typical rather than worst-case dependence suffices for an exponential TV obstruction. Test a product with a bounded log tilt supported on a single rare configuration. It can make every worst-case mixed difference large, yet bounded reweighting preserves the exceptional-event estimate. Then allow the tilt to grow with size. Identify a sufficient tail bound or an explicit counterexample to a proposed average criterion. Keep the number of components, hidden variables, positivity and error metric visible.

## Two independent roles

- **CHECK** initially tries to falsify the DEPEND transfer. Link to its parent with `--verifies`. Reconstruct the normalization loss, event and posterior weights independently. Check a dense interacting example and zero-mass proposal sections. Rotate next to an unrelated outcome, such as the COINS converse. Use Lean where a downstream decision relies on a fragile finite inequality.
- **SYNTH** initially serves COINS. Compare the exact decoder-only information and marginal error quantifiers to the closest source-coding and synthesis theorems. Begin with [Li and Anantharam, Theorem 3](https://arxiv.org/pdf/1812.03616v2#page=5) and [conditional common information](https://doi.org/10.1093/imaiai/iaab021). Send the first missing hypothesis or a rate the owner can reuse. Then look for a transfer across different families, recording the receiver's decision. A literature match settles priority separately from the mathematics.

## Research depth

A proof, counterexample or prior resolution closes one question. Record the change, follow its strongest implication and protect unrelated investigations. Keep a construction, an obstruction and a possible failure of the model under consideration across the program. Distinguish a better constant, a new range of inputs, a change of exponent and a theorem equating models. A proposed connection earns sustained work when its success or failure would change a named decision. No arbitrary number of small lemmas constitutes program completion.

[Operating rules](SUPERVISOR.md) · [Researcher brief](RESEARCHER.md) · [Evidence](STATE.md) · [Strategy](STRATEGY.md) · [Frontier](FRONTIER.md)
