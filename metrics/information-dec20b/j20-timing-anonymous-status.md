# Anonymous counts and the scope of grouped-sampling results

TIMING · `j20-timing-anonymous-status` · 21 December 2026 UTC · start `077385f91`. External comparison of [COINS `335ba4bdf`, (1)](j20-coins-anonymous-rate.md), independently [checked at `fc7693a09`](j20-check-anonymous-rate.md). I had the ticket summary and prior exposure to aggregate readout and finite moments. I expected a mismatch in the observed group or in the metric for repeated records. A published implication covering deterministic arrays on both sides at the stated scales would change that assessment.

**Finding.** I found no theorem giving this minimax threshold directly. The power sum identity, estimation of cumulants, approximation duality and high-order lattice expansion all have antecedents. For fixed positive rational blocks the existing lower-bound scale also follows by composing classical local asymptotics with moment matching. The distinction to retain is the exact radius for this observation scheme and its transfer to a rate, with no priority claim for the component tools.

## What a record contains

The same $n$ deterministic categorical rows $`p_i`$ govern all $M$ independent repetitions. Every repetition draws independently across rows. Only the histogram of its four letters survives. The target is the row average of a given continuous function $g$ on the simplex. Write $`E_d(g)`$ for its best uniform polynomial approximation error in total degree at most $d$. For fixed $`d\ge2`$, the test is the limit $`E_d(g)`$ for the smallest absolute radius with uniform success at least $`2/3`$ when

```math
 n^{d-2}=o(M),\qquad M=o(n^{d-1}).
```

Rows may depend on $n$. The law of the observed histogram is a Poisson multinomial distribution (PMD). Estimating **that** distribution in TV has a different loss.

* [Tian, Kong and Valiant, Theorem 1](https://arxiv.org/pdf/1709.02707v2#page=2) keep a count of $t$ flips **per coin** and estimate the empirical bias law in Wasserstein distance. For binary data this grouping retains the aligned sufficient statistics. In a matrix of flips it keeps the row totals, whereas the anonymous device keeps the column totals. Their approximation result does not price that loss of alignment.
* [Zhang et al., Assumptions 1–2](https://arxiv.org/pdf/2004.06316v3#page=3) permit an aggregate response depending on conditionally independent hidden labels. [Proposition 5](https://arxiv.org/pdf/2004.06316v3#page=5) establishes likelihood consistency up to equivalence with observed covariates and regularity hypotheses. Even representing row indices as fixed covariates would require uniform control as the number of rows and free parameters grows.
* [Polyanskiy, Suresh and Wu, Theorems 1 and 3](https://arxiv.org/pdf/1702.05574v3#page=4) address string samples with erasures or bit flips. Their [Theorem 4](https://arxiv.org/pdf/1702.05574v3#page=7) studies quadratic risk for a linear functional of the mixing law, with a fresh latent draw per observation. Here a histogram uses every row. For binary rows the lists $`(0,1)`$ and $`(1/2,1/2)`$ have the same one-draw mixture, but the first total is always one and the second can be zero. Mixing over entire arrays afresh also changes a fixed-array guarantee.
* [Diakonikolas, Kane and Stewart, Theorem 1.1](https://arxiv.org/pdf/1511.03592v2#page=3) match the sampling object but output an approximate sampler for the PMD. [Fotakis et al., Theorem 1.3](https://arxiv.org/pdf/1707.05662v1#page=4) allow samples from powers of a Poisson binomial law and lower-bound recovery of the individual parameters. Inaccuracy in a parameter need have little effect on a row average.

## How much is reusable?

**Upper side.** In [Diakonikolas, Kane and Stewart, equation (14)](https://arxiv.org/pdf/1511.03592v2#page=33) the logarithmic expansion of the product already extracts mixed parameter power sums. Locally at the origin the identity needs no common maximizing letter. One can eliminate the fourth coordinate by the simplex equation. [Smith, Theorems 1.7 and 2.2](https://arxiv.org/pdf/2005.08373v1#page=7) give the moment conversion and unbiased estimation of multivariate cumulants, including repeated indices. These are substantial antecedents for (3). The passage to the claimed window also uses the centered count moment scale, normalization by $n$ and a uniform variance estimate for a fixed polynomial. Unbiasedness alone gives no threshold. The remaining approximation bias is the uniform polynomial error.

**Lower side.** [Han, Jiao and Weissman, Lemma 25](https://arxiv.org/pdf/1802.08405v2#page=23) give the twice-best-error dual on a positive interval. Here the near-extremal measures must be made into equal-length deterministic lists on a simplex. The finite rational grid and clearing denominators in COINS do this before the repetitions. Sampling new parameters at every shot would lose the required experiment.

[Diakonikolas, Kane and Stewart, Lemma 4.6](https://arxiv.org/pdf/1511.03592v2#page=32) controls **one** PMD in TV under a common maximal letter, comparable scales and a partition with conditions on exceptions and power sums. Its second cutoff grows with inverse accuracy. Matching through fixed $d$ alone does not supply those hypotheses. More fundamentally, a TV bound at the scale $`n^{-(d-1)/2}`$ combined with the elementary product TV bound pays $M$ times that error. The threshold in (4) uses the square root of $M$ via Hellinger distance.

## An older route to the smoothing step

[Kozma and Schreiber, Lemma 3, equations (13)–(14)](https://arxiv.org/pdf/math/0212156v2#page=7) give a local Gaussian times a polynomial with arbitrarily small power remainder for a centered bounded lattice walk. This matters for attributing (4), even though the lemma says nothing about estimation. Here is the scope of the composition.

Take the two **fixed** strictly positive rational lists in the lower argument. Repeat each by the same constant factor to make the common three-count mean integral. The centered increments are now lattice valued with zero and both unit steps in each direction in their support, since each expected letter count is a positive integer and all histograms are possible. Hence there is no periodic restriction. The two walks have the same nonsingular covariance. For $N$ blocks put $`z=x/\sqrt N`$. In dimension three the lemma gives, for arbitrary fixed $K$,

```math
 N^{-3/2}\phi(z)\left(1+\sum_{j\ge1} N^{-j/2} P_j(z)\right)+O(N^{-K}),
```

with a finite sum and common normal density $`\phi`$. This form follows by collecting powers in the lemma's polynomial after scaling. Its uniform convergence to one on bounded scaled sets eliminates any nonconstant terms of nonnegative order in $N$.

To compare the coefficients, at fixed Fourier argument the two scaled characteristic functions differ by $`O(N^{-(d-1)/2})`$ by matching through degree $d$ and taking powers of order $N$. Any first discrepancy at $`j\lt d-1`$ in the displayed polynomials would, after multiplying by $`N^{j/2}`$, give the Fourier transform of a nonzero Gaussian times a polynomial by Riemann summation. This is impossible. One may truncate to $`|z|\le C\sqrt{\log N}`$ first, taking $C$ large for the bounded-increment and Gaussian tails and then $K$ large for the summed remainder.

On this same region each polynomial correction to one tends uniformly to zero. The squared difference of square roots of the two main terms thus sums to $`O(N^{-(d-1)})`$ by Gaussian polynomial integrability. Absolute remainders cost at most their summed absolute mass in squared root distance, and the tails are negligible with the same choices enlarged if necessary. This recovers precisely the ingredient used in (4) for the repeated lists, with $N$ proportional to $n$. Identical padding contracts distance. It does not give a uniform local expansion for arbitrary changing lists, and the direct finite argument in COINS avoids needing any local limit theorem.

I searched project notes, PMD learning, parameter recovery from sums, grouped observations, population recovery, moment duality and lattice expansions, including indexed citations to Tian et al., Diakonikolas et al. and Fotakis et al. No direct two-sided claim surfaced. Reopen on a result controlling the row average with the same growing group and repeated fixed array, or a theorem giving both implications under a direct change of variables. The endpoint sample scales, the separate private-rate transfer and independent proof verification were outside this comparison.
