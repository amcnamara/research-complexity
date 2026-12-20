# One exceptional output and a deletion identity

CHECK `j20-check-asymmetric`, start `321d94a86`. I confirm the one-device result of [SYNTH](j20-synth-asymmetric.md) at `fe42cdad5`. I knew the [aligned](j20-check-sensors.md), [symmetric anonymous](j20-check-shifts.md) and [pair price](j20-check-biased.md) results before reading it. I tested an invisible count direction, observable output versus histogram recovery, matched easy input and success thresholds. After reading the pin I used an independent deletion coupling and normal affinity calculation. This checks the one-tag example, including its positive-rate postprocessing. I leave the several-device examples and uniform-gap inverse unassessed.

## Same samples and tasks

With $n$ known pairs choose $K$ from any histogram on $`0,\dots,n`$. Select a uniform size-$K$ subset to fill with $11$ and fill the others independently uniformly among the other three patterns. This is uniform conditional on the count. TV of two such word laws equals TV of their histograms by disjoint supports.

Use $`N=n+\lfloor n/10\rfloor`$ for $`n\ge10`$, or the control $`N=n+1`$. All devices report their full-pair indicator faithfully except one known device, which reports zero on a zero and retains a one with probability $`d=1-n/N`$. This is also the product of local TV distances. The tagged experiment records the total and the exceptional output. It is equivalent to the aligned vector since conditional on those data the other outputs are uniform given their sum by permutation symmetry. A fresh uniform placement simulates them exactly. The anonymous experiment drops the tag from these very same observations. Records use independent clean words and independent noise. Only record count is charged.

## A coupling of the hard observations

At clean count $k$ the exceptional device sees a one with probability $`k/n`$. Thus the count decreases by one with probability $`k/N`$, otherwise staying unchanged. This is exactly the action on counts of deleting a uniformly chosen position among $N$ bits.

Take a fictitious string of $N$ independent fair bits and write $w$ for its count law conditioned to be at most $n$. Let $`w^+,w^-`$ be the further even and odd restrictions. Only the count is used to generate a clean word on the original $n$ pairs. Before truncation, at any fixed deleted position and under either parity, the remaining string is uniform. Each possible remaining string has exactly one completion of the specified parity. The count after deletion therefore has law $`\mathrm{Bin}(N-1,1/2)`$ in all three cases. Truncating first moves that output by at most

```math
2\Pr[\mathrm{Bin}(N,1/2)\gt n]\le 2\exp(-2(n-N/2)^2/N).
```

The factor two covers conditioning on either parity. This proves exponentially small pairwise output TV directly, including the normalization correction in (1). Independent repetition multiplies the TV upper bound by at most the number of records, and subsequent processing cannot increase it.

A histogram learner with TV at most $`1/8`$ with probability at least $`2/3`$ on each parity can threshold the estimated even mass at one half, giving an event gap at least $`1/3`$. A simulator generating just one fresh word with unconditional TV at most $`1/8`$ gives event gap at least $`3/4`$ on its output parity. Both require exponentially many anonymous records.

## Pricing the same laws

For each fixed positive integer budget sequence $`J_n=\exp(o(n))`$ consider TV to the best mixture in closure of at most that many pairwise Gibbs components on the visible bits, with arbitrary graphs and strengths. Compare $w$ to $`w^+`$.

**Easy side.** Use independent pairs with cell probabilities $`(1-p,1-p,1-p,3p)/3`$, where $`p=N/(2n)`$. Their joint log law is quadratic since any function of two bits is quadratic, and their count law is $`g=\mathrm{Bin}(n,p)`$. The shift of the mean from $`n/2`$ matters. This reference and the untruncated binomial underlying $w$ have identical mean and standard deviation ratio $`r=\sqrt{2-N/n}`$ with $`0.9\le r^2\le1`$.

Both binomials are within vanishing TV of their respective normals rounded to the nearest integer. Indeed on any fixed number of standard deviations around the mean, Stirling and Taylor expansion of the binomial log masses give relative error $`O(n^{-1/2})`$ against the density at the lattice point, uniformly for these parameters in $`[1/2,0.55]`$. Integrating on the unit cell incurs the same order of relative error. Chebyshev makes the outside mass arbitrarily small by increasing the fixed window. The continuous normal affinity squared is $`2r/(1+r^2)`$ by direct integration. TV contracts under rounding, hence

```math
\mathrm{TV}(w,g)\le\sqrt{1-2r/(1+r^2)}+o(1)=\frac{1-r}{\sqrt{1+r^2}}+o(1)\lt1/8
```

eventually. This verifies the price even at one component. The pin's adjacent-ratio check agrees, with the minimum at the central index since the multiplier crosses one at $`N/2`$.

**Hard side.** Under $`w^+`$, the limiting four frequencies are $`(0.15,0.15,0.15,0.55)`$ in the first case and $`(1/6,1/6,1/6,1/2)`$ in the second. This follows from concentration, truncation and conditioning on an event of asymptotic probability one half, then independent filling. Conditional on the table, all words are uniform. Apply the compact-interior necessity of [the pair theorem](j20-depend-biased.md) at `56a873135`, [reviewed at](j20-check-biased.md) `c71089d60`. The target event of even intersection count with all cell frequencies at least $`1/10`$ has probability tending to one. The zero-boundary-budget column mixture required by that result puts at most $`1/2+o(1)`$ there. In detail, columns centered with minimum frequency at least $`1/20`$ are uniformly close to rounded normals of standard deviation at least a constant times $`\sqrt n`$. Translation by one changes their mass in TV by $`o(1)`$ and exchanges parities. Other interior centers reach the test region with exponentially small probability before the polynomial cost of conditioning on mean margins. Boundary columns miss it. The theorem therefore forces optimum TV at least $`1/2-o(1)`$. This uses the established necessary approximation of the **target**, with the competitor error included, and does not assume arbitrary Gibbs components themselves are exchangeable.

Thus the $`1/8`$ versus $`3/8`$ price decision at success $`2/3`$ gives event gap at least $`1/3`$, again requiring exponential record count.

## Upper bounds and controls

* Tagged data give the ordinary count outside the exceptional site and its noisy bit. For each outside count the input masses $`a,b`$ give observed masses $`a+(1-d)b,db`$. Invert then sum by clean count. The induced sum norm is at most $`2/d`$, bounded in the main example and polynomial in the control.
* For totals alone, column $k$ of the inverse has entries $`(-1)^{k-j}\binom Nj/((1-k/N)\binom Nk)`$ for $`j\le k`$ and zero above index $k$. Adjacent contributions cancel by the binomial recursion and the diagonal produces one. Sum norm is at most $`N2^N`$.
* With $D$ observed cells and left inverse norm $L$, empirical sum error has expectation at most $`\sqrt{D/M}`$ on $M$ records by Cauchy–Schwarz. Invert and project to a nearest histogram in sum norm. The factor two for the projection cancels the TV half. At $`M\ge1024DL^2`$ expected TV is at most $`1/32`$. Markov suffices for learning, averaging suffices for fresh simulation, and the distance to the competitor class is one-Lipschitz. Threshold it at $`1/4`$, counting ties adversely. Computation of the optimum is free in this experiment. Here $`D\le2n`$ for either reading.
* Adding common independent false-positive and false-negative rates $`n^{-3},2n^{-3}`$ after the reported bits acts by a kernel on totals, or on the two tagged groups separately. Both kernels differ from identity by at most $`4/n^2`$ in sum norm by coupling. Inverting by geometric series preserves the upper orders. Contraction preserves the hard comparisons.
* In the main example every interior indicator word has probability at most $`1/n`$. The two extreme count outputs have masses $`w_0+w_1/N`$ and $`d w_n`$ for arbitrary histogram $w$. Since $d$ stays bounded below, fixed additive simultaneous atom accuracy needs only constant records for large $n$, even with the extra noise. This criterion does not control TV.

[De, O'Donnell and Servedio, Theory of Computing 2020, Theorem 1.2(2)](https://theoryofcomputing.org/articles/v016a006/v016a006.pdf#page=3) bound estimation of the zero atom using only the retained one count under homogeneous erasures, for sufficiently small additive error $`\epsilon`$ and common retention $`\sqrt{16\ln(1/\epsilon)/n}\le\nu\le1/160`$. The present barrier survives a constant product of local distances and arises for full-law tasks with one heterogeneous device. [Symmetric shifted readings](j20-check-shifts.md) at `27017a13f` require equal error rates per device, violated here.

[Python](j20-check-asymmetric.py) checks 45,056 matched parity completions and 16 sizes or parameter settings including both inverse and TV controls. [Lean](j20-check-asymmetric.lean) verifies the completion bijection without axioms and the tagged inverse and normal bound at trust zero with standard axioms. The parent one-device tests and Lean checks passed. The asymptotic proof and invocation of the pair theorem are by hand. Priority is unresolved.
