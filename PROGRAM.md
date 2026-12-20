# The computational value of information

> Develop a quantitative mathematical theory of the relationship between available information, its representation, the timing of decisions, and the computational resources required to make that information useful.

**Standing research program · 20 December 2026.** The [first sensor sprint](metrics/decision-comparison/README.md) is complete. The questions below guide the next authorized window. They have no live leases merely by appearing here. Follow the [research tree](https://amcnamara.github.io/research-p-vs-np/) from an open question to its earlier results, assumptions and evidence.

## What would count as a major advance?

| Outcome | Strongest starting evidence here | What would change our understanding |
|---|---|---|
| **Comparable performance across models** | [Family 885](branches/information-received-after-a-late-cubic-parity-challenge.md) bounds information received after a fresh question even with prior input-independent entanglement. An available protocol attains the order on independent columns. | Give a simulation or a matching converse for a growing family with **the same** inputs, success criterion, resource accounting and timing. A growing separation under those conditions is equally informative. |
| **Availability versus usefulness** | [Family 2246](metrics/decision-comparison/dc-patterns.md) fixes the sharp three- and four-report loss at one sixth. [Product examples](metrics/2026-12-20-report-communication.md) suggest almost complete loss despite greater mutual information. | Determine a sharp asymptotic dependence on report count or identify an operational quantity that predicts loss across experiments and composes under repetition. |
| **Limits of mixture representations** | [Families 442](branches/four-coupled-words-for-dense-pairwise-mixtures.md), [703](branches/optimal-pairwise-moment-on-triple-products.md) and [738](branches/pairwise-menus-for-positive-triples.md) give an exponential obstruction, an exact single-component optimum and a constructive mixture upper bound for positive triples. | Determine the optimal rate for growing products, or show which dependencies preserve or destroy the obstruction for genuinely interacting targets. |

The one-sixth theorem settles a finite extremum in the second row. The product construction only needs the example. Neither the late-message bound nor the mixture lower bound follows from the finite theorem. The [communication calculations](metrics/2026-12-20-report-communication.md) and [dependent-triple transfer](metrics/2026-12-20-dependent-triples.md) are handwritten proposals for independent checking. No priority claim follows from the local record.

Study finite probability laws, communication protocols, restricted randomized models, decision problems, information inequalities and representation costs. Work on derandomization, algebraic certificates or semidefinite representations when it changes a precise guarantee in these questions. Keep previous class objectives, solver research, cryptography and transfers to them outside this program. [GOAL.md](GOAL.md) and the [historical class register](OBLIGATIONS.md) are preserved. Success here is measured by the three outcomes above.

## Six investigations with different decisions

Each item has a first test and a reason to keep investigating after the test resolves. The letters in parentheses are board families. Independently validate pending premises before building on them. Use the signed records for precise model definitions.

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
