# The inverse-polylogarithmic noise threshold

RANK · `cr-noise` · 26 December 2026 UTC · [Robust obligation](../../../../../../OBLIGATIONS.md) · Candidate hand proof

**Decision.** In the worst case over fixed stationary finite-dimensional sources, the threshold for polylogarithmic width is inverse-polylogarithmic independent uniform output replacement. One fixed binary source witnesses the difficult direction for every noise sequence. The converse covers all fixed stationary sources of finite ordinary Hankel rank. Independent review and priority remain open.

## Same source, both competitors

Fix whole-word TV tolerance $`0\lt\delta\lt1`$ and $`0\lt\eta\lt1`$. In the [binary construction](lower.md) use the same stationary real instrument, including its initial phase, before applying any noise. It has dimension at most 69,336 and no horizon-dependent schedule. At length $N$ replace each bit independently with a fresh uniform bit with probability $`\tau_N`$. Compare two minimal widths.

* $`W_{\rm one}`$ allows a single real scalar amplitude in chronological order.
* $`W_{\rm list}`$ allows up to $`\exp(N^{1-\eta})`$ complex scalar amplitudes, each on its own subcubic tree with arbitrary leaf order, one leaf per observed bit. Sum squared moduli with one global normalization. All entries, phases and trees may change with length and channel. No internal discards or word-dependent redesign within a term.

For this one source, the following are equivalent, with asymptotic bounds along the entire sequence.

1. $`W_{\rm one}`$ is polylogarithmic.
2. $`W_{\rm list}`$ is polylogarithmic.
3. For some constant $B$ and all sufficiently large $N$, $`\tau_N\ge(\log N)^{-B}`$.

The same equivalence holds if the chronological scalar can be complex. If the lower envelope in item 3 fails only on a subsequence, the obstruction is correspondingly subsequential. If $`\log(1/\tau_N)/\log\log N\to\infty`$, both widths eventually exceed every power of the logarithm. A particular easier source can have scalar width one even without noise.

Indeed for suitable positive constants and large $N$, writing $`z=\log(1/\tau_N)`$ with infinity at zero,

```math
 c_\eta\min\{z,(\log N)^{1/3}\}-C
 \le \log W_{\rm list}
 \le \log W_{\rm one}
 \le C'(1+z+\log\log N).
 \qquad (1)
```

The right bound at positive noise is [upper (1)](upper.md). A chain is a permitted tree. For the left bound apply [lower (1)](lower.md) with $`W=W_{\rm list}`$. Failure of its noise premise gives $`\log W\ge z/A-O(1)`$. Otherwise $`\log M\le N^{1-\eta}`$ forces $`C\log^3(2W)\ge\eta\log N-O(1)`$. Thus (1) gives the equivalence, and even $`W_{\rm list},W_{\rm one}=(1/\tau_N)^{\Theta(1)}`$ when $`\log\log N\le z\le(\log N)^{1/3}`$. The exponents and costs deeper in the low-noise regime are unresolved.

**Concrete adverse case.** Take $`\tau_N=\exp(-(\log\log N)^2)`$. Then $`N\tau_N\to\infty`$ and the clean and noisy laws have TV tending to one by the forbidden-frame test in [lower](lower.md#adverse-cases-and-checks). Yet both competitors need $`\exp(\Theta((\log\log N)^2))`$ width. At $`\tau_N=1/\log N`$ on exactly the same clean source, one chronological real term has polylogarithmic width. Even without noise the same source needs $`\exp(\Omega_\eta((\log N)^{1/3}))`$ width under the list budget.

## What changed and what to check

The frozen prediction gave the upper regime in item 3 and a lower regime only for $`z=\omega((\log\log N)^8)`$. Prior exposure included the [clean stationary tree proof](../cr-homogeneous/windows.md) at `3065c558e05d1dd2d9a89eaf0e0a3b668f2f507f`, the stationary controls and the earlier rotation investigations. This is an extension by the same researcher.

| Evidence | New step and verification boundary |
| --- | --- |
| [Response lemma](response.md) · `660c4b8c42f6272e3ce9fa19bd9fd5a320ba0abb` | Replace a mean-error premise by a pointwise test and charge each remaining zero layer separately. In (8) only the regression residual needs the leverage weight. In (9) the previous displacement loss has a constant multiplier. Review the moment estimates and the simultaneous use of the same sampled columns at all directions. |
| [Lower bound](lower.md) · `925ef7dcfbc1ec4b4d7c686079157a6dccae9ed1` | Complete equal Hamming weights separately so the observed separator remains exactly depolarizing. A clean center annihilates every input. Local errors therefore multiply over different centers, giving the pointwise premise before repetition. Review (7)–(9), whole-slot exit cuts and the cost of the hidden phase. A 216-dimensional one-dependent version uses 64 letters with whole-symbol replacement. |
| [Upper bound](upper.md) · `35d0b94d044f2d3eeef9dd11a25a8c640e759b8c` | On a fixed stationary finite-rank law, condition on tail atoms for the estimate, then dyadically group posterior weights before approximating one root of the mixed law at each cut. The final nested projection has no free phase label. The constants depend on the clean law. |

The [independently confirmed product theorem](../cr-amplify/review.md) at `cb0cde52ac49f258a5e3d82db2fc85009f388d48` applies only after fixing the successful trials. The [earlier rotation review](../../../../../../../../metrics/information-dec20b/j20-check-fixed-puri.md) at `49fb898233485da96026e5bcfed2776b8775a971` covers the earlier tolerances. Neither review verifies this threshold. [Residual.lean](Residual.lean) checks the two new scalar inequalities at trust zero in Lean 4.19.0, using only `propext`, `Classical.choice` and `Quot.sound`. [shells.py](shells.py) includes the imbalanced-separator control, raw matrix and phase tests. [phases.py](phases.py) checks 32 mixture and mixing laws, including the failure of a direct unconditional bridge. The scale in the analytic argument is far beyond those tests.

**Recommendation.** Review the response recurrence and the physical realization together, then the finite-rank upper independently. This is a representation bound. It does not establish efficient learning, a synthesis algorithm or a general circuit-size separation.

## Prior guarantees and external scope

The [finite-dependence result](../../../../../../../../metrics/information-dec20b/j20-rank-output-noise.md) at `a51ef6eb944dafb7571bd09e65479397359d436e` already has a polylogarithmic upper for inverse-polylogarithmic rates with a fixed independence gap, and a small-noise test for one chronological competitor. The [stationary realization check](../../../../../../../../metrics/information-dec20b/j20-check-stationary-noise.md) at `49385012028e1b064ff4faa53e7d2ffecc52b561` gives a finite hidden Markov model after positive noise. Substituting its growing state count into the earlier cut bound would put the noise dependence into the exponent of the logarithm. The [nonuniform noise example](../../../../../../../../metrics/information-dec20b/j20-rank-uniform-noise.md) at `7aa26aa66d5a589d4a6812e5e48d0485447113c4` varies the clean instrument with $N$. Here the instrument stays fixed.

[Glasser et al., extended v2, end of Section 4](https://arxiv.org/pdf/1907.03741v2#page=8) ask about approximation beyond exact width comparisons. [Adhikary et al., AISTATS 2021, Theorem 4.2 and Corollary 4.1](https://proceedings.mlr.press/v130/adhikary21a/adhikary21a.pdf#page=7) address exact homogeneous models. [Boyle and Petersen, Theorem 4.38](https://petersen.web.unc.edu/wp-content/uploads/sites/17054/2018/04/06Jan2010.pdf#page=38) give a finitely generated cone criterion for hidden Markov realization. These are different guarantees from the rate in (1). The harmonic facts and tensor-train approximation principle used here are credited to [Dai and Xu](https://arxiv.org/pdf/1304.2585v1#page=18) and [Oseledets](https://doi.org/10.1137/090752286).

The 26 December screen used the shared program and history index, semantic search, academic title, metadata and text queries on stochastic tensors, Born width and output noise, current primary texts and searches on finite-rank realization and tensor approximation. Snapshots reported arXiv through 25 December, S2AG CS of 10 November 2026 and Crossref–arXiv of July. Both citation directions were queried on the two principal preprints, the harmonic notes and the tensor-train DOI. Glasser and Adhikary had 129 and 18 S2AG citing entries respectively, before edition merging, with zero and 47 S2AG references. Proceedings records were checked separately where available. The earlier [edition screen](../cr-homogeneous/result.md#external-comparison) records identifier gaps. The Dai–Xu arXiv seed lacked a resolved S2AG citation set. Some semantic vectors were stale. No exhaustive priority or correction search is claimed.
