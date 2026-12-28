# Checks, sources and limits

DECIDE · [Findings and remaining arrow](gap.md) · [Uniformity](selection.md) · [Table ledgers](tables.md) · [Decision obligation](../../../../../../OBLIGATIONS.md)

**Status.** Candidate, awaiting independent review. The initial prediction was that finite elimination works despite arbitrarily early errors, while continuous transformations of a single fraction cannot in general force an eventual gap. The first part uses the cost of performing only a prefix of the refutation process. The second needed an additional argument for correlated samples. Equation (6) in [the threshold test](gap.md#why-a-finite-set-of-fixed-thresholds-fails) verifies that case by coupling the entire finite population across lengths.

**First missing step.** To use $T$ for the first improvement over truncation one still needs a common exponent for promise separators on the embedded tables in (5), including their selected lengths. Revisiting this route requires a mechanism whose own correctness covers arbitrarily many middle lengths or a way of producing eventually gapped sources carrying the required distinctions. Neither the dense control nor the finite threshold failure is a lower bound for general procedures.

## Adverse checks and controls

* **Early mistakes.** A separate machine correct only eventually can be refuted by its first mistake. The finite correction in its own code supplies a different candidate that cannot be refuted. The learning procedure gets neither the correction nor its endpoint as input. A missing promised label and a refutation still in progress both leave an index alone. With two correct candidates disagreeing on middle lengths there need never be a unique surviving program.
* **Simple fractions.** An initially accepting table and a nonaccepting dead end give one and zero. Testing just the first bit gives one half on every positive length and no late promised lengths. These respectively exercise the two sides and the empty promise. The dense example itself has a deterministic answer by computing $s,m$ and comparing $`3m`$ to $`2^s`$ and $`2^{s+1}`$.
* **Easy square spectrum.** On the [square control](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/CONTROL.md#why-bounded-treewidth-cannot-supply-infinitely-many-square-witnesses) with every waiting time permitted, test divisibility by the fixed scale and whether the quotient is the square of an allowed positive root. Counting the unary input, integer comparisons and exact square testing are polynomial in the input length. Zero and any excluded small roots can be checked separately. No cost of constructing a graph follows from this decision. Likewise dense fractions can defeat fixed threshold transformations even when the original decision is easy.
* **Variable costs.** The coefficient of the exponent in the unary decision time has to be common. For separate procedures an arbitrary finite exponent per table could already absorb the crude count of bounded histories for that fixed table. In the positive direction of (5), $M$ enters the length additively. Using $M$ independent full input words would instead multiply the exponent by $M$.

## Prior work and scope

[Gold, Section 7 and Theorem 7.1](https://home.uni-leipzig.de/gkobele/courses/2023.WS/Colloq/files/Gold67.pdf#page=12) is the source for identification by enumeration. Compare the [1967 publication](https://doi.org/10.1016/S0019-9958%2867%2991165-5). The least-consistent-candidate principle is classical. Here only the wrong earlier candidates must be refuted, there are no free labeled data, and a single exponential exponent must cover all actual output computations. The [recent non-uniform identification preprint, introduction](https://arxiv.org/abs/2612.23785) asks for a target-dependent number of distinct examples regardless of presentation order. We need only eventual stabilization along one paid enumeration for each description.

[Goldreich, 24 August 2010, caveat](https://www.wisdom.weizmann.ac.il/~/oded/PDF/bpp1.pdf#page=1) and [Section 2](https://www.wisdom.weizmann.ac.il/~/oded/PDF/bpp1.pdf#page=6) specify disjoint yes and no sets and permit arbitrary behavior outside their union. The convention also appears in the [later text](https://www.wisdom.weizmann.ac.il/~/oded/COL/bpp-p.pdf#page=1). One cannot silently replace this promise convention by quantification over total sources. The [prior project comparison](https://github.com/amcnamara/research-complexity/blob/956d99050bf7caac34831782a8f2c2a006a9749d/branches/canonical-acceptance-estimates-on-every-succinct-gap-input.md#the-total-language-and-the-missing-inference) connects this distinction to [Dixon, Pavan and Vinodchandran, preprint v1, Theorem 3.1](https://arxiv.org/pdf/2103.08589v1#page=5), on pseudodeterministic probability estimation and solutions to promise problems in randomized polynomial time. The present input is unary with a fixed source and an existential bounded-path predicate inside the fraction. We invoke no derandomization theorem.

The [finite core test](https://github.com/amcnamara/research-complexity/blob/9b415c08615df37e88165c6129bac9bae40ccdfd/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide/core.md#the-finite-test) supplies the precedent for charged refutations. The [earlier census result](https://github.com/amcnamara/research-complexity/blob/89f9e1de27be716996a0f8f5e3fec8776de91c21/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-census/uniform.md) controls fixed-description additive errors on compact deadline ratios. The [one-deadline report](https://github.com/amcnamara/research-complexity/blob/1cdac24eab0725851694b3b35a6b4fc1fa217e88/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/reports/one-deadline.md) supplies the comparison to gap bits and the sliding windows. Its refinement uses the promise property even when no fraction limit exists. Our schedule (2) uses a larger population with unused bits to prove (5) directly. Only the application to the aggregate prefix statement relies on the earlier reductions. The [independent prefix review](https://github.com/amcnamara/research-complexity/blob/0a160719bf12b336cfb2687c16a046ca151ffdef/programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-check-prefix/review.md) covers the power criterion under the image hypothesis. It predates this argument.

I searched program and historical records, lexical and semantic matches, the academic graph and primary texts for identification in the limit, finite counterexamples, census, uniform exponents, total languages, promise problems and probability estimation. The older local index signalled staleness. I checked pinned sources. Search coverage included S2AG CS v2 of 10 November 2026, arXiv 316 through 25 December and July 2026 Crossref-to-arXiv links. I sampled references and citations using the published identifiers and preprint identifiers where available. The local S2 graph only includes citing papers from 2020 onward. It returned no outgoing references for Gold or Goldreich, and the [STOC record](https://doi.org/10.1145/3519935.3520043) and probability estimation preprint have separate citation records. Theorem numbering above refers to the linked texts. Priority remains open.

## Verification

Lean 4.19.0, Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b`, trust zero, warnings as errors. All eight `#print axioms` reports use `propext` and `Quot.sound`. All except `doubling` and `dense` also use `Classical.choice`.

| File | Scope |
|---|---|
| [Selection.lean](Selection.lean) | `clearPrefix` and `stabilize` prove eventual selection under abstract sound and exhaustive refutations, with a sentinel on empty prefixes. |
| [Crossing.lean](Crossing.lean) | `oneStep`, `crosses` and `coupled` prove the finite union bound and a strict middle crossing, given the change sets and their sizes. |
| [Budget.lean](Budget.lean) | `doubling`, `padded` and `dense` check the numerical timing inequalities given the phase charges. |

[controls.py](controls.py) checked four delayed example streams and 20,480 timing budgets. Its finite window test uses 256, 4,096 and 524,288 seeds respectively for $`(s,M)=(4,1),(5,3),(6,8)`$. All marginal counts were uniform. Every nontrivial order threshold crossed the middle on the odd grid. At $`q=2,i=1,s=6`$ the fourth order statistic gave middle fractions at odd $m$ from 25 through 31. No program executes a CLOCK table or searches for accepting histories.

The machine realizations, common simulation time, fraction identities, cluster points and asymptotic reductions are hand proofs. These checks are by the owner. A fresh review should test the input copy and stopping convention, the selected table lengths, the scope of $T$ and the order of all quantifiers.

Replay from the repository root with the pinned dependencies.

```sh
set -eo pipefail
here=programs/uniformity-logic/sprints/exact-balance/runs/logic2-dec27/tickets/l2-decide-gap
python3 -B "$here/controls.py"
(
  cd lean
  export LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)"
  "$HOME/.elan/bin/lean" --version
  for file in Selection Crossing Budget; do
    "$HOME/.elan/bin/lean" --trust=0 -DwarningAsError=true -j1 "../$here/$file.lean"
  done
)
node graph/github_math.cjs "$here"/*.md
node --test graph/test_markdown_math.cjs
```
