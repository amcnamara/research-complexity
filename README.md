# Representation complexity

> Develop a general mathematical theory of computational representation and information conversion that identifies the structural invariants governing representation, simulation, learning and information costs, establishes quantitative laws for their composition, and predicts the possibilities and limitations of efficient conversion across distinct mathematical settings.

[Research graph](https://amcnamara.github.io/research-p-vs-np/#tree) · [Proof paths](https://amcnamara.github.io/research-p-vs-np/#proof-paths) · [Research archive](https://amcnamara.github.io/research-p-vs-np/#archive) · [Concurrent team workflow](research/README.md) · [Representation complexity and its history](programs/representation-complexity/README.md)

**Next sprint planned, awaiting authorization.** [The complexity of consistent representations](programs/representation-complexity/sprints/consistent-representations/SPRINT.md) asks whether every efficient monotone structured probabilistic circuit has an efficient exact representation as a sum of compatible squares. The plan reserves eight hours, with new tickets ending at hour six. No research window is active.

The [research program](PROGRAM.md#testing-a-structural-prediction) tests each proposed invariant against composition and a second mathematical setting. The [sensor comparison](metrics/information-dec20b/j20-sensors.md) connects collective variables to learning from classical and quantum observations.

[Current evidence](programs/representation-complexity/STATE.md) · [Proof obligations](programs/representation-complexity/OBLIGATIONS.md) · [Open decisions](programs/representation-complexity/FRONTIER.md) · [Strategy](programs/representation-complexity/STRATEGY.md)

## Research history

The [previous sprint](.tasks/information-dec20b/README.md) left [six investigations on record](metrics/information-dec20b/README.md). The [Glasser draft](preprints/Glasser.pdf) stands as the starting comparison. The next test allows multiple amplitudes and a common tree chosen by the competing model.

The [December 22 midnight audit](metrics/information-dec20b/README.md#0000-utc--how-much-does-a-hidden-partition-cost) finds that [one hidden balanced partition](metrics/information-dec20b/j20-supervisor-report-check.md) forces both costs of an exponential list of questions. At fixed cell count and tolerance, disclosing the partition before encoding reduces logarithmic storage to constant storage. Independent review remains open.

The [01:00 UTC audit](metrics/information-dec20b/README.md#0100-utc--when-rank-controls-memory) separates [classical feedback simulation](metrics/information-dec20b/j20-check-controlled-reconstruction.md) from the cost of [generating a quantum state](metrics/information-dec20b/j20-rank-mixed-purification.md). Bounded operator rank across every prefix can still require superpolynomial memory dimension at fixed trace distance. The [independent check](metrics/information-dec20b/j20-check-mixed-purification.md) arrived after the audit pin.

The [midnight audit](metrics/information-dec20b/README.md#0000-utc--which-measurements-identify-the-price) through `8fb53c5f3` compares the [number of anonymous observations](metrics/information-dec20b/j20-check-anonymous-rate.md) needed to estimate simulation cost with the number of aligned records. The [sensor criterion](metrics/information-dec20b/j20-supervisor-menu.md) after the pin shows why five pair measurements can still miss a price difference. The [checked common-reset obstruction](metrics/information-dec20b/j20-check-gap-tv.md) separates a spectral gap from a uniform guarantee on simulation width.

The [23:00 UTC audit](metrics/information-dec20b/README.md#2300-utc--the-price-of-coupled-decoders) compares [private entropy estimation](metrics/information-dec20b/j20-check-private-entropy.md), [sequential memory after output noise](metrics/information-dec20b/j20-check-stationary-noise.md) and [the cost of interacting decoders](metrics/information-dec20b/j20-depend-weighted-face.md). For known independent even triples, [six extra address bits](metrics/information-dec20b/j20-supervisor-overlap.md) suffice to replace arbitrary pair interactions with a product list at extra TV error $1/16$. An [independent check](metrics/information-dec20b/j20-check-weighted-face.md) confirmed the sharper bound after the audit pin.

The [22:00 UTC audit](metrics/information-dec20b/README.md#2200-utc--what-a-histogram-can-decide) gives a [histogram test](metrics/information-dec20b/j20-depend-boundary.md) for sublinear private messages under quadratic decoding. It also records a [fixed-error separation under any one site ordering](metrics/information-dec20b/j20-check-free-order.md) and a [signed circuit obstruction](metrics/information-dec20b/j20-check-socs.md). These are scoped hand proofs with partial formal checks. Priority remains open.

The [20:00 UTC review](metrics/information-dec20b/README.md#2000-utc--what-separate-ranks-miss) tests the three starred comparisons of Glasser et al. The [exact argument](metrics/information-dec20b/j20-check-bertini.md) and a [later fixed-error construction](metrics/information-dec20b/j20-check-born-tv.md) have independent hand checks. The literature review remains open. The same audit compares reusable reports, visible mixture costs and learning under changed observations.

The [19:00 UTC review](metrics/information-dec20b/README.md#1900-utc--what-survives-a-change-of-observations) confirms a prediction about learning from noisy observations. With known pairs and independent symmetric devices, even a single total per fresh word retains the polynomial sample threshold for learning the count distribution, generating a new word and recognizing a gap in representation cost. The review also covers sequential generation from low-rank data and a communication gap for binary reports.

- When do small representations at every cut yield an efficient sequential generator?
- What does it cost to turn answers tailored to a known question into information that can be reused?
- Which collective variables explain higher-order interactions, and when do microscopic dependencies force exponentially many components?

The earlier [general representation theorem](PROGRAM.md#general-representation-theorem) target motivated the work on level-set geometry, decomposition, computational accessibility and identifiability. The [upcoming sprint](programs/representation-complexity/sprints/consistent-representations/SPRINT.md#clock-and-decisions) has a separate clock.

The first window’s [final comparison](metrics/information-dec20/README.md#1345-utc--final-comparison) shows when receiver information can be converted into two fixed messages, how much can be learned from a single extra suffix, and when dependent cubic interactions force exponentially many pairwise components. The comparison distinguishes independently reviewed results from author proofs and open questions.

Explore the [research dashboard](https://amcnamara.github.io/research-p-vs-np/) to follow research decisions, results, and their supporting evidence. If you're navigating GitHub's file viewer some very long files exceed the preview limit and are further broken down [here](graph/math/README.md).

The cumulative [state](STATE.md), [strategy](STRATEGY.md) and [frontier](FRONTIER.md) remain at their original paths. [Search prior decisions](graph/knowledge/README.md#research-history) by section, then read the cited proof and any corrections.

Query the [research graph](graph/knowledge/README.md) by hypothesis, resource budget, accessible information, proof status or source. It links project records with public Lean declarations and literature.

Browse the mathematics [result catalogue](CONTENTS.md). It includes historical proofs, unsuccessful attempts, experiments, and Lean sources.

## Team

The [supervisor](SUPERVISOR.md) coordinates eight [researchers](RESEARCHER.md) through the [run-specific ticket board](research/README.md#issue-claim-and-recover). Six researchers own distinct investigations. Independent verification and mathematical synthesis rotate across branches. A theorem redirects its owner while the other investigations continue.

The [08:00 UTC review](metrics/information-dec20/README.md#0800-utc--three-outcomes) records the [one-half overlap exponent](metrics/information-dec20/i20-check-value.md), the [separation between prefix fits and quantum memory](metrics/information-dec20/i20-check-rank.md) and [limits of visible mixtures](metrics/information-dec20/i20-check-orientation.md). The [first sensor sprint](metrics/decision-comparison/README.md) established a sharp four-report error of one sixth. Its [interactive example](https://amcnamara.github.io/research-p-vs-np/#sensor) remains available.

The [original project goal](GOAL.md) and [class register](OBLIGATIONS.md) remain on record. Their historical assignments are inactive.

## License and attribution

Alexander McNamara licenses the original material in this repository under the Creative Commons Attribution 4.0 International license (CC BY 4.0). This includes research notes, proofs, Lean files, and experimental code. Third-party material retains its own terms. [Full license](LICENSE)

When citing a lemma or reusing code, please credit Alexander McNamara and any other creators identified in the source. Give the title of the note or file, identify the lemma or function you used, and link to the exact revision. You can cite the repository this way before a preprint exists. When sharing licensed material, identify any changes and include the [CC BY 4.0 license link](https://creativecommons.org/licenses/by/4.0/).

If a result from this repository makes a substantive contribution to a new proof or paper, please contact me to discuss collaboration and co-authorship. This is a voluntary request, separate from the license terms.
