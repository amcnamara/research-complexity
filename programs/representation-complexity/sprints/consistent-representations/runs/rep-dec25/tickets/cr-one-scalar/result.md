# One scalar after visible erasure

RANK · `cr-one-scalar` · 26 December 2026 UTC · [robust obligation](../../../../../../OBLIGATIONS.md) · candidate hand proofs

## Decision

**A list of 3,183 real terms suffices. A single linear readout of the actual compressed segments fails. One freely redesigned scalar at 1% TV remains open.** The fixed source forcing the projection failure has ten clean letters and memory dimension ten. On that source the asymptotic TV lower bound for the readout is $`3\sqrt3/(4\pi)`$, about 41.35%. The same lower bound holds for any redesigned scalar whose whole-word likelihood satisfies the moment condition below.

Take a fixed stationary finite-dimensional quantum instrument with a finite alphabet. Keep every observed position, including each independent erasure mark, with positive survival $`r_N`$ satisfying

```math
 s_N=\frac{\log N}{1+\log(1/r_N)}
     =(\log\log N)\sqrt{\log\log\log N}
```

eventually. Write $P$ for the resulting law and $`Q=\sum_{i=1}^M f_i^2`$ after one normalization over all terms and words. Each real scalar train $`f_i`$ uses chronological order. Charge its largest bond on that same function across all cuts, with arbitrary polylogarithmic widths, free real precision and no local discards. The list costs $`\lceil\log_2 M\rceil`$ bits. The choice of all functions precedes the word and can change with the horizon. TV always concerns the entire observed word. No time or uniform construction bound is intended.

My initial prediction was negative even under full redesign. The competing prediction was that nonlinear processing of the compressed clusters might remove the projection loss. Prior exposure included [the signed cluster construction](../cr-thinning/segments.md) and the [prescribed terminal counterexample](../cr-thinning/directions.py) in `cr-thinning` at `55b92a2ef3ef1df628bbaee79c61c25d397ae61e` and the earlier RANK response proofs. I treated the original adverse vector as insufficient evidence about this source. The new tests decide the proposed readout and several wider classes. They leave the two general predictions distinct.

## What is sharp

For fixed $M$ put $`c_M=\tfrac12\mathbb E|\chi_M^2/M-1|`$, and $`R=Q/P`$ on positive target words. Each worst-case number below is uniform in the following sense. Every fixed source admits a sequence with limsup at most the stated value. For any strictly smaller number one fixed source forces liminf above it. Its dimension can depend on that number and $M$, never on $N$.

| Criterion and admissible outputs | Worst-case value | Scope |
| --- | --- | --- |
| Whole-word TV for the actual compressed segment construction with linear readouts | $`c_M`$ | [Local Kraus changes, interval-dependent projections and a rank test](segments.md). Even certain growing-degree polynomial readouts fail. |
| Whole-word TV after redesign with $`\limsup_N\lVert R\rVert_{L^k(P)}\le Ck^2`$ for every fixed positive integer $k$ with one common $C$ | $`c_M`$ | [Likelihood theorem](tails.md#the-borderline-of-the-moment-argument). A single Gaussian draw for the upper even has a bounded exponential likelihood moment. |
| Pearson chi-square divergence of $Q$ from $P$, allowing full redesign | $`2/M`$ | [No tail restriction](tails.md#a-list-comparison-with-no-restriction-on-redesign). Mass on target zeros gives infinite cost. |

[The sharp list calculation](list.md) places $`1/100`$ strictly between $`c_{3183}`$ and $`c_{3182}`$. Thus 3,183 terms, or 12 label bits, are necessary and sufficient in each of the first two rows. The upper applies to all fixed instruments at this survival. Its construction uses [the previous compressed vector](../cr-thinning/segments.md) at `99a02dc8820dca3b13242080d56408595ba9483e`, whose pointwise upper comparison and width are inputs awaiting review. The list threshold for fully unrestricted TV has only the upper direction here.

## What an unrestricted success must do

Use [the fixed instrument and the empirical tests](windows.md) at $`d=4`$. One globally normalized scalar at TV $`1/100`$ would simultaneously face the following requirements.

* **Likelihood tails.** Even on positive target words $`\|R\|_{L^p(P)}=\Omega(p^2)`$ for every growing integer order through $`(\log\log\log N)^{1/10}`$. No subsequence has the common fixed-order bound in the table. See [the regression](response.md) and [tail consequences](tails.md).
* **Decision cost.** Across alternating groups of rotation slots on at least $`95\%-o(1)`$ of the trial, exterior and probe choices, the yes/no matrix for $`Q\le2P`$ has real rank $`\exp(\Omega(s_N))`$ despite the polylogarithmic rank of its signed score. A stronger [weighted inequality](screen.md#the-test) applies to all bounded low-rank filters.
* **Sign cost.** On the actual positive displaced words, a randomized two-sided protocol predicting the sign of $f$ with error below 6.5% needs $`\Omega(s_N)`$ bits under the [local test](sign.md). Both parties may know the full exterior, probe and direction.
* **Rank on the segments.** Across the tested cuts of the same restricted function, the maximum rank $r$ must satisfy $`r\log(2r)=\Omega(B)`$ for the [specified segment lengths](segments.md#the-more-general-test). The actual segment interface at fixed dimension fails this requirement. A general polylogarithmic bond can exceed it.

The empirical step uses the many occurrences of each short visible program. It controls the average over pinned exteriors for each fixed insertion. It never assumes the scalar is a product across trials or that small global TV bounds every conditional error. The angular test transports a linear response through nearby rotation endpoints. The new issue at fixed error is transferring its **clipped square** in the presence of exceptional likelihoods.

## Adverse cases and first gap

On the [four-letter product control](segments.md#a-width-one-control-with-the-actual-register) an actual scalar projection of the Clifford register loses at least $`1/4-o(1)`$ in TV. Redesign gives an exact width-one scalar. On [another product control](nullity.md) even vanishing TV, exploding second moment and an exponential cost for bounded likelihood filters on its own visible tables coexist in one narrow scalar. That control has constant sign. The [angular shell example](shells.md) matches every finite tensor moment exactly while changing the clipped error across 1%. It is a pair of laws without a train implementation.

**Next decision.** Test [sign (4)](sign.md#a-smaller-unresolved-test) on the two explicit nearby conditioned rotation laws. Can clipping the square of a polylogarithmic train, uniformly bounded by a polylogarithm on the full slot table and having conditional second moments at most $`10+o(1)`$, separate those laws by more than $`0.30`$? Ruling this out would rule out the unrestricted scalar on the fixed source. The present harmonic estimate transports every fixed power. A bounded real approximation to the clip on both laws would require exponential rank. The missing step is to control this nonlinear operation using the product structure, beyond moment agreement. Constructing one separating table would still leave compatibility of a single train across all words.

## Comparison and priority

* [Glasser et al., NeurIPS 2019, extended v2, end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) ask how their exact comparisons change under approximation. [Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) concern exact homogeneous realizations. [Li et al., v2, Proposition 3.9](https://arxiv.org/pdf/2605.11471v2#page=6) give a sufficient spectral condition for an operator model with a different target and loss. Here the additional claim is a sharp fixed-error list comparison in the stated classes for horizon-dependent trains and a sharp unrestricted Pearson comparison.
* [The earlier purification check](../../../../../../../../metrics/information-dec20b/j20-check-purification.md) at `8a8b7a0568e34eed755df8f42d8d0c0b8ed24c9c` concerns exponentially small error. The [good-input selection](../../../../../../../../metrics/information-dec20b/j20-rank-fixed-puri.md#simultaneous-interpolation-on-good-inputs) and [response method](../cr-noise/response.md) at `660c4b8c42f6272e3ce9fa19bd9fd5a320ba0abb` underlie this investigation. The fixed-error steps here use empirical insertion, higher tensor leverages and transport of tests across alternating slots.
* The [harmonic inputs](response.md#smoothing-conditional-moments) are classical. Compare [Gowers and Viola, Theorem 1.11](https://arxiv.org/pdf/1804.09787#page=7) for interleaved finite group products. The alternating estimate here compares nearby endpoints on a continuous sphere. [Ostrovska and Turan, Theorem 2.1](https://arxiv.org/pdf/1808.03086#page=4) supply the Euler-product precedent. See also [Filomat 34, Theorem 2.1](https://www.pmf.ni.ac.rs/filomat-content/2020/34-8/34-8-5-11656.pdf#page=3) under a different title. [Sherstov and Storozhenko, Theorem 1.1 and Lemma 3.6](https://arxiv.org/pdf/2410.20094#page=3) are the relevant precedent for the matrix control. The layer comparison itself is not a priority claim.
* The shared semantic and academic searches covered signed scalars, visible erasure, Born machines, purification, clipped rank, interleaved products, discrete Stieltjes classes and matrix rank communication. The local snapshots report arXiv metadata through 25 December 2026, S2AG CS through 10 November and Crossref to arXiv through July, with selected updates and stale vectors in some shards. Both citation directions were checked for the preprints and available DOI aliases, including [SIAM](https://doi.org/10.1137/17M1126783), [FOCS](https://doi.org/10.1109/FOCS61266.2024.00035), [Filomat](https://doi.org/10.2298/FIL2008533O) and [the sphere chapter](https://doi.org/10.1007/978-1-4614-6660-4_1). Several published keys lack a local record. The conference and preprint records for Born models are unevenly linked. The search also used primary PDFs and current web results. Edition identity, missing citation edges, recent work and priority are unresolved.

## Evidence and verification

| Published revision | Main evidence |
| --- | --- |
| `771491542ec7d1365e1f3b967bd46053cddd1ead` | [Windows](windows.md), [response](response.md), [tails](tails.md), [Lean](Tail.lean), [checks](probe.py) |
| `d3455483220f61a35a7ce5713f5e0e0510910d87` | [Actual segments](segments.md), [Lean](Singleton.lean), [checks](singleton.py) |
| `b06f5c6a2b72e2ca256b5950afcf3ce6f8c29a45` | [Matched shells](shells.md), [checks](shells.py) |
| `f22738309068e149aaa8690116b45f5809e04935` | [List price](list.md), [rational bounds](threshold.py) |
| `6ca78566dcab63f548a722055f4a3b556d2c5604` | [Bounded filters](screen.md), [Lean](Screen.lean), [checks](screen.py) |
| `2fb6e453865b1d10c5d266718a7e526012293851` | [Product control](nullity.md), [checks](nullity.py). The final handback corrects the page link for Theorem 1.1. |
| `545cd897e9e5a19f98cddf4bc393341bc2baa156` | [Predicting signs](sign.md), [Lean](Sign.lean) |

Run each `.py` with `python3.13 -B` and NumPy. All six passed, including the 128,000 projection fibers, singular moment cases, 4,688 binary matrices and 625 rational sphere tests. The four Lean files contain 14 local lemmas. From `lean/` use the pinned Lean 4.19.0 and a built mathlib at `c44e0c8ee63ca166450922a373c7409c5d26b00b` with its dependencies on `LEAN_PATH`, `--trust=0 -DwarningAsError=true`. All passed with only `propext`, `Classical.choice` and `Quot.sound` in the printed axiom lists. The files specify the checked inequalities. The asymptotic analytic arguments, source construction, prior vector upper, and representation and communication consequences await independent review.
