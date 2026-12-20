# External benchmarks and the continuation decision

20 December 2026 · [Program](../PROGRAM.md) · [Live sprint](../.tasks/information-dec20b/README.md) · [Earlier literature notes](2026-12-20-information-literature.md)

**Decision today.** Finish the current window. Preserve all scoped results. Give the tensor-network question first priority in one bounded external review. The overarching theory remains a hypothesis. No automatic expansion, renewal or new clock. A proof check, an open-status search and an assessment of importance answer different questions.

## 1. An externally posed problem

**Published target.** [Glasser, Sweke, Pancotti, Eisert and Cirac, NeurIPS 2019, Table 3 and the paragraph below it](https://proceedings.neurips.cc/paper_files/paper/2019/file/b86e8d03fe992d1b0e19656875ee557c-Paper.pdf#page=6) conjectured three entries. Can complex Born rank grow without bound on binary probability tensors with bounded nonnegative tensor-train rank, bounded real purification rank or bounded complex purification rank? Their [extended version, pages 7–8](https://arxiv.org/pdf/1907.03741#page=7) also asks about approximate representations. These are distinct claims.

**Candidate answer.** [Three product terms versus one complex amplitude](information-dec20b/j20-bertini.md) at `3f8957f58` uses a positive rational mixture of three independent-bit distributions. The middle-cut matrix has nonnegative rank three. Its complex square-root rank grows without bound by a hyperplane-section argument using [Poonen and Slavov, Theorem 1.5](https://arxiv.org/pdf/2001.08672#page=2). The published inequalities give all three consequences. Count this as one mathematical separation. At nonnegative rank two the elementary two-phase construction in the note gives the opposite boundary.

**What would invalidate the claim.** A missing hypothesis in the geometric argument, a mismatch in the tensor model or a bound permitting a fixed complex amplitude width. A prior solution would change novelty even if the argument stands. Check the arbitrary phases, passage to infinite simultaneous lifts, dominance, conjugation, fiber dimension and order of the cut. [Goucha and Gouveia](https://arxiv.org/abs/1909.02417) study phaseless rank. The relevant object here is the entrywise square root. A real signing lower bound alone cannot answer the complex question. Search subsequent tensor networks, phaseless rank, entrywise powers and complex squared probabilistic circuits, including equivalent formulations. No literature search certifies priority by absence.

**Approximation control.** The normalized example is close to uniform. The proof supplies neither an exponential rate nor a fixed-TV gap. In a complex Born train, discarding a suffix can leave a mixture of amplitudes. A proof based on pure conditional blocks would need to address that change. [De las Cuevas, Klingler and Netzer, Section 7](https://arxiv.org/pdf/2004.10219#page=32) discuss the role of the norm and normalization. Compare whole-word TV to the probability one-norm, and do not import a bound in a different norm.

**An easier separation to discount.** For an ordered chain, [Glasser et al., Proposition 6](https://arxiv.org/pdf/1907.03741#page=7) already give exact Born width two with unbounded nonnegative train width. For each fixed classical width choose a finite offending block. Stochastic generators of that width on a fixed block are compact, and any nonnegative train for a normalized law becomes stochastic by weighting transitions by remaining suffix mass and discarding unreachable states. Thus the maximal affinity with the block is strictly below one. In a stream of independent blocks the classical conditional law of the next block, given prior outputs, still has that width. Summing the square-root product over successive blocks bounds global affinity by the product of these bounds. Take the first n offending blocks each repeated n times, joining the Born amplitudes by dimension-one bonds. Against every fixed classical width, TV tends to one. This deduction explains why a generic unbounded-width separation alone is weak evidence. It runs in the opposite direction from the starred claims. Compare the [stationary construction](information-dec20b/j20-mix-stationary.md) and [simpler moving polygon argument](information-dec20b/j20-supervisor-polygons.md) with [Monràs and Winter, Example 2](https://arxiv.org/pdf/1412.3634#page=6) and [Fanizza, Lumbreras and Winter, Theorem 6](https://arxiv.org/pdf/2209.11225#page=6). Test one fixed stationary source, bounded common Hankel factorization, full support and quantitative growth against changing kernels. Exponentially small overlap for fixed width does not mean exponentially many states are necessary.

## 2. A genuine conversion barrier

**External baselines.** [Cubitt et al., Theorems 14–15](https://arxiv.org/pdf/1003.3195#page=9) establish the unrestricted one-way channel results. [Matthews and Winter, equation (42) and Theorem 5](https://arxiv.org/pdf/0710.4113#page=6) already exhibit a striking observational restriction. Orthogonal extremal Werner states are globally distinguishable in one copy, while local operations and classical communication at equal priors require order d copies at fixed error below one half for local dimension d. This is exponential in the number of qubits per party. A new example of restricted access alone is insufficient.

**What survives locally.** The [checked interior type theorem](information-dec20b/j20-check-interior.md) prices one common menu of quadratic output distributions with private coins, uniform interior concentration, known blocks, fixed block size and vanishing TV slack. The [binary-input comparison](information-dec20b/j20-external-controls.md#channel-simulation-with-a-restricted-physical-decoder) tests what happens if seed support is also charged. It gives an exponential increase in choices, a linear bit cost, and a simple unrestricted sampler. This is a model-specific result. Ask whether a published resource theory actually imposes this decoder restriction and what its free operations allow. Reject a claimed general barrier that disappears merely by permitting ordinary local randomization in the stated model.

## 3. A consequence for another discipline

**Measurement mitigation.** [Bravyi et al., equations (6)–(7)](https://arxiv.org/pdf/2006.14044#page=3) already supply the inverse product factor for symmetric independent readout flips with site data. Our [checked count-only result](information-dec20b/j20-check-shifts.md) concerns known heterogeneous rates, an exchangeable indicator source and retention of only a total. The [two-preparation control](information-dec20b/j20-external-controls.md#readout-mitigation-when-only-totals-survive) shows why exchangeability matters even at inverse-polynomial product. A receiving application needs a documented observation protocol that really discards positions, a justified source model, calibration-error analysis and comparison on the same observable and sample budget. Do not infer experimental advantage from noiseless calibration.

**Maximum entropy.** [Tkačik et al., equation (20)](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003408) use a global population count. The [earlier deduction](2026-12-20-information-literature.md#depend--population-counts-and-k-pairwise-models-in-retinal-neuroscience) realizes the levels by squared affine penalties. [Montúfar, Problem 1](https://arxiv.org/pdf/1008.0204#page=1) formulates an exact mixture-covering problem for two exponential families. Our [pair histogram theorem](information-dec20b/j20-check-biased.md) treats asymptotic approximation for a particular family. Neither a general solution of Problem 1 nor improved prediction of retinal data follows. Pursue an application only with a specified modeling question whose answer changes.

## Bounded next investigation

Use one comparison cycle with one lead question and two controls. This is a scope limit, not authorization for an additional timed run. Results already obtained count toward it.

| Review | Required evidence | Stop or redirect when |
|---|---|---|
| Lead, Glasser Table 3 | Independent proof reconstruction, original question and precise definitions, later resolution search, separate judgment on impact | A prior result implies the claim, or the proof fails with no identified repair. Retain any stronger residual statement separately. |
| Resource control | One named baseline, a matched task, explicit unit, allowed operations and both bounds | The claimed gain is a change of units, a restriction unsupported by the application, or a direct corollary. |
| Application control | One published problem in the receiving field, observation protocol, closest method, prediction or capability that changes | Model assumptions exclude the application or no material improvement is established. |

End with the strongest verified result, strongest counterevidence, unverified assumptions, and one recommendation. No follow-on cycle merely to refine a constant. Preserve unresolved work at the existing cutoff.

| Outcome | Recommendation |
|---|---|
| A significant previously open problem is resolved after a serious check for prior solutions | Expand around that result |
| A general theorem materially strengthens an existing resource theory under its actual rules | Continue aggressively |
| Several findings have independent significance but do not support a common theory | Preserve them and narrow the program |
| Most claims are known consequences or modest extensions | Move elsewhere and retain the records |

A material result for another field can justify a focused program in that field. It does not by itself establish the general theory. Record uncertainty explicitly if the evidence does not yet distinguish these outcomes.
