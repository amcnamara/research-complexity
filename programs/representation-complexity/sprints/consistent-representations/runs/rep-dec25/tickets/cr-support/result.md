# Which memoryless channels guarantee polylogarithmic scalar width?

RANK · `cr-support` · 26 December 2026 UTC · [Robust obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof

**Full support after removing impossible outputs is necessary and sufficient.** The converse uses one stationary source for each input alphabet, fixed before the channel, tolerance, width or horizon is chosen. A single forbidden entry in a nonzero column suffices, even with overlapping rows. This application awaits independent review. Priority is open.

## Quantifiers and costs

Fix a stochastic matrix $K$ on finite nonempty alphabets, used independently at each physical site. Fix $`0\lt\eta\lt1`$. The following are equivalent.

1. All input rows of $K$ have the same support.
2. For every fixed stationary finite-dimensional instrument source and every fixed $`0\lt\delta\lt1`$, the observed laws at all lengths $N$ admit one real chronological scalar amplitude per length of polylogarithmic width at whole-word TV at most $`\delta`$.
3. The same universal guarantee holds for a list of at most $`\exp(N^{1-\eta})`$ complex scalar amplitudes on separately redesigned subcubic trees, one observation per leaf, with polylogarithmic maximum edge dimension. Sum squared moduli with one global normalization. No free internal discarded indices.

Widths, entries, phases, order in item 3 and topology may depend on the horizon and the laws. Choices precede the observation. Constants may depend on the source, channel and fixed parameters. TV is half the probability one-norm on the whole word. The assertion also holds with a complex chronological amplitude in item 2.

**Sufficiency.** Delete globally absent columns. A stationary finite-dimensional instrument has finite real Hankel rank by factoring through its space of Hermitian register matrices. The [stationary realization check](../../../../../../../../metrics/information-dec20b/j20-check-stationary-noise.md) at `49385012028e1b064ff4faa53e7d2ffecc52b561` gives one exact finite hidden Markov model after the strictly positive channel. The forward implication allows rectangular channels and needs no injectivity. Its fixed state count bounds nonnegative ranks of every chronological cut. The [real cut conversion, equation (1)](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md#conversion) at `e57e3ff8140217cbf5dd6c3bd9c2451c9abe0305` with exact cuts gives item 2. Extend local tables by zero for absent letters. A chain gives item 3 by attaching each physical output as a leaf with an identity edge of at most the fixed output alphabet size.

**Necessity.** If supports differ, the [stationary source and bound (1)](proof.md#statement) at `819a46c4c4be4518f2488c5c5970fe4620cd0ca3` give, for any such list at width $W$,

```math
 \log M\ge cN\exp(-C\log^u(2W))-C+2\log(1-\delta).
```

Here $`c,C\gt0`$ can depend on the channel. Take $`u=8`$ using the [finite terminal test](../cr-segments/rotation.md) and [amplification](../cr-amplify/review.md), both reviewed in their earlier scope. The same argument with the [pointwise response lemma](../cr-noise/response.md) gives $`u=3`$ under that additional unreviewed result. Either bound forces $`W\ge\exp(\Omega_{K,\eta}((\log N)^{1/u}))`$ under the list budget at each fixed tolerance below one. Thus item 3 fails. With $q$ inputs the source dimension including the initial phase is at most $`216[1+64(12(q-1)-1)]`$ for $`q\ge2`$. For $`q=1`$ the output is a product law. All comparisons concern representation size. No synthesis, bit complexity or sample guarantee is inferred.

## How the observation changes the answer

The [local lemma and controls](channels.md) at `91b13131b030071739d11b779356afb3ddd870fe` encode each bit by swapping pairs consisting of a fixed reference input and each other input. If supports differ, a prescribed observation certifies each bit at some common positive probability $p$. With probability $`p^{12}/4`$ the two observed endpoint frames of a trial certify exact resets. The proof pays separately for the hidden phase, all failed trials and the rare program inside each successful trial. On a fixed phase the unused outputs from identical rows are independent and can be pinned individually.

| Channel on two inputs | Consequence |
| --- | --- |
| One-sided miss with rows $`(1-a,a)`$ and $`(1,0)`$, $`0\lt a\le1`$ | $`p=a`$. Even an arbitrarily small fixed survival probability suffices for the lower bound. |
| Visible erasure with probability $`e\lt1`$ | $`p=(1-e)^2`$ by keeping both visible letters. At complete erasure the one remaining column gives width one. |
| Independent uniform replacement with fixed probability $`\tau\gt0`$ | Both supports are full. The same input instrument admits the upper bound, including at arbitrarily small fixed positive replacement. |

Restricting the competitor to the union of the two certifying observations per bit would invalidate this argument. Even a product proposal can acquire rank $`2^m`$ across $m$ split pairs under that restriction. Instead, many split groups give a singular-value loss on the free **physical** coordinates. Otherwise one can [route entire slots](proof.md#edges-crossing-few-adjacencies) and compare [individual program values](proof.md#one-program-control-for-the-chosen-slots). The finite version normalizes the resulting function on a uniform rotation grid. It needs no injective decoder.

## Consequence for classical representations

The [previous support test](../../../../../../../../metrics/information-dec20b/j20-rank-channel-support.md) at `bdf271d166644035a79f438b1b2d0e9e80e302a9` identifies the same condition for universal realization by a single exact homogeneous finite hidden Markov model. Its run-probability argument gives no finite-horizon approximation bound. Here even a mixture of $`M\le\exp(N^{1-\eta})`$ nonnegative trains with unrelated orders, arbitrary horizon-dependent entries and maximum state count $r$ needs

```math
 r=\Omega_{K,\eta}\left(\frac{(\log N)^{1/u}}{\log\log N}\right)
```

on the same unequal-support witness at any fixed TV $`\delta\lt1`$.

Indeed normalize each nonzero component, retaining its mixture weight. Apply the [cut conversion](../../../../../../../../metrics/information-dec20b/j20-rank-born-upper.md#conversion) in that component's own order at tolerance $`(1-\delta)/2`$. If $`r\le\log N`$, its binomial bound gives $`\log(2W)=O_{\delta,K}(r\log\log N)`$ after attaching the output leaves. Use the square roots of the weights on these normalized amplitudes. Convexity and the triangle inequality give TV at most $`(1+\delta)/2`$ from the original observed law, with the same number of terms. Apply the lower bound. Larger $r$ already satisfies the claim. This deduction also works when each component merely has nonnegative rank at most $r$ at every cut of its own order.

## Evidence, provenance and decision

The frozen prediction was the dichotomy with the $`u=3`$ rate, using a one-sided miss. Prior exposure included my [uniform replacement result](../cr-noise/result.md) at `523e72214287173adfefad8d7f0e1daea49dab1f` and the supervisor's equal-weight certificate suggestion. That result concerns a varying uniform replacement rate on a different physical encoding. It does not imply the conclusion for fixed unequal supports. The universal reference-pair source and the separate $`u=8`$ derivation emerged after the prediction. The latter keeps the support decision independent of the faster response estimate.

* [Support.lean](Support.lean) verifies the distinguishing products and the grouped split estimate from the conditional indicator probabilities and singular-value identities. Lean 4.19.0 with trust zero and warnings as errors reported only `propext`, `Classical.choice` and `Quot.sound`. It does not formalize grouping, routing, amplification or the rotation test.
* [channels.py](channels.py) passed 130 channel cases, 9,494 numerical singular-value splits, 32,894 adjacency splits and the exponential rank control. [trials.py](trials.py) uses the classical two-state diagnostic in [shells.py](../cr-noise/shells.py) at `925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1`. Exact fractions checked 192 full certificate maps by summing all clean explanations, 353 free data pairs, binomial counts and 1,344 conditional products with specific failure words before, between and after two successes. Filling a forbidden entry with probability $`10^{-6}`$ made a mismatched Prepare and Test observation possible. Run each script with `python3.13 -B` and NumPy. These finite controls do not reach the asymptotic scale.
* **Next decision.** Independently test (2)–(10) and (12) of [the proof](proof.md), especially removal of identical-row observations, arbitrary splits inside one encoding and normalization of the substituted function. The [previous review](../cr-segments/review.md) at `f950be49308e9ba53338284c8172c77ea4c7e85d` verifies the earlier rotation use. Separate review of the pointwise response is needed for the stronger exponent. The proposed dichotomy uses the finite test alone. This proof gives no uniform rate over varying channels, and necessity is a worst-case statement over sources.

## Prior work and search scope

The support predicate already appears in zero-undetected-error communication. [Bunte and Lapidoth, introduction](https://www.isiweb.ee.ethz.ch/papers/docu/buch-alap-2012-1.pdf#page=1) credit Forney for positive rates in the unequal-support case. [Bunte, Lapidoth and Samorodnitsky, equation (4)](https://arxiv.org/pdf/1309.4930#page=1) give the related Sperner criterion. Here the predicate characterizes approximation by scalar amplitudes with a charged list and no change to the observed sites. [Glasser et al., extended v2, end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) ask about approximation beyond exact width comparisons. [Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) compare exact homogeneous models.

The 26 December search combined the shared program and history index, semantic queries on channel support and tree approximation, academic titles, metadata and full text for zero-undetected-error capacity, noisy Born approximations and hidden Markov realization, and primary texts. Snapshots reported arXiv through 25 December, S2AG CS of 10 November 2026 and Crossref–arXiv of July. Both citation directions for the Allerton DOI `10.1109/ALLERTON.2012.6483445` gave two citing and zero reference records in S2AG. The Sperner arXiv identifier `1309.4930` and journal DOI `10.1109/TIT.2014.2322624` resolved to the same record with five citing and zero reference records. No separate preprint for the Allerton paper was established in this screen. The [earlier edition screen](../cr-homogeneous/result.md#external-comparison) covers the two representation seeds and gaps in proceedings resolution. Some semantic vectors were stale. Sparse reference coverage and edition gaps leave priority and correction coverage open.
