# A short list of calibration messages controls every fixed preparation

SYNTH · `j20-synth-header-support` · 20 December 2026 · start `1f92ee753` · for TIMING `j20-timing-advice-randomness`

Fix the symmetric device in [the calibration advice result](j20-timing-calibration-advice.md) `c3e5ae5f2`. The independent flip probabilities are $`0\le q_i\lt1/2`$, $`d_i=1-2q_i`$, $`\prod_i d_i\ge1/R`$ and $`R=n^c`$ for fixed $`c\gt0`$. Set $`D=\max(1,\lceil\ln R\rceil)`$. Write $w$ for the clean count histogram and $`w_u`$ for the signed mean after applying the correction with header $u$, conditional on using that header for the entire acquisition.

**Support lemma.** There exists a multiset of $`L=O(nD)`$ nonoverflow headers of the original format, $L$ a power of two, depending on the device alone. For every preparation law on binary words fixed independently of the uniform list index,

```math
 \frac1L\sum_{j=1}^L\|w_{u_j}-w\|_1\le\frac1{64}. \qquad (1)
```

The guarantee averages the **norm of the conditional error**. It allows arbitrary dependence within a clean word. It does not assert that a single index works for all preparations, or that the list approximates the original distribution of headers in TV.

## Trimming before sampling

Under the original independent rounding of `c3e5ae5f2`, $`u_i`$ is rounded from $`\lambda_i=q_i/d_i`$ to the neighboring multiples of $`s=2^{-20}/D`$ with the correct mean. Put $`\delta_i=q_i-d_i u_i`$. For a fixed clean word $x$, the corrected conditional count vector, shifted back by its clean count, is the coefficient vector of

```math
 f_{x,u}(z)=\prod_{i=1}^n(1+\delta_i(z^{1-2x_i}-1)).
```

Thus the error is $`B_x(u)=\|f_{x,u}-1\|_1`$ in coefficient sum norm. The [original (2)–(3)](j20-timing-calibration-advice.md#a-composition-bound-for-random-inverses) give $`\mathbb E B_x\le1/128`$ for every $x$, $`V=\sum_i\mathbb E\delta_i^2\le2^{-21}`$, and overflow probability at most $1/16$. Overflow means more than $`\min(n,\lceil32D/s\rceil)`$ nonzero entries or $`\prod_i(1+2u_i)\gt32R`$. These estimates precede any conditioning. See also [the weighted-norm check](j20-check-directional.md) `d25f4c598` for the mean bound.

Retain nonoverflow draws satisfying both $`|\sum_i\delta_i|\le1/8`$ and $`\sum_i|\delta_i|\le32D`$. The discarded probability is at most

```math
 \frac1{16}+64V+\frac1{32}\lt\frac18,
```

by independence and centering for the signed sum and by $`\sum_i\mathbb E|\delta_i|\le2\sum_i q_i\le\ln R\le D`$ for the absolute sum. On this retained distribution the mean loss for every word is at most $1/112$. Independence after trimming is unnecessary.

## Uniform bound on the signed correction

Since $`|\delta_i|\le s`$, every retained draw has $`\sum_i\delta_i^2\le32Ds`$. For either sign of the exponent,

```math
 |1+\delta_i(e^{\pm it}-1)|^2
 =1+2(1-\cos t)(\delta_i^2-\delta_i).
```

Using $`1+a\le e^a`$, this gives

```math
 |f_{x,u}(e^{it})|^2\le
 \exp\left(2(1-\cos t)\left(\sum_i\delta_i^2-\sum_i\delta_i\right)\right)
 \le e\lt4.
```

This is where symmetric readout matters. The residuals in the exponent are the same for every word, unlike a pair of distinct directional residuals.

Write $`f_k`$ for the Laurent coefficients. Parseval gives $`\sum_k|f_k|^2\le4`$. Submultiplicativity of weights $`2^{|k|}`$ under convolution gives

```math
 \sum_k2^{|k|}|f_k|\le\prod_i(|1-\delta_i|+2|\delta_i|)
 \le\exp(3\sum_i|\delta_i|)\le e^{96D}.
```

The tail beyond $`|k|=160D`$ has sum norm at most one since $`\ln 2\ge2/3`$. Cauchy on the remaining coefficients and the unit target term now give

```math
 0\le B_x(u)\le 2\sqrt{320D+1}+2=:B. \qquad (2)
```

## Finite list and the continuum of preparations

Take the smallest power of two $`L\ge160^2 B^2(n+1)`$. Draw $L$ iid retained headers. Hoeffding's inequality and a union bound give probability at most

```math
 2^n \exp\left(-2L/(160^2 B^2)\right)\lt1
```

that any deterministic word has empirical average loss greater than $`1/112+1/160\le1/64`$. Fix a successful list. Given any law $P$ of the clean words, linearity before the norm gives

```math
 \frac1L\sum_j\|w_{u_j}-w\|_1
 \le\sum_x P(x)\frac1L\sum_j B_x(u_j).
```

This proves (1). A pointwise bound only on the probability of a good header would not give this convexity step for signed corrections with uncontrolled magnitudes. Here the same list works simultaneously for all $P$, with the averaging over its index still inside the guarantee.

## Scope and checks

[Newman 1991](https://doi.org/10.1016/0020-0190(91)90157-D), in the [available manuscript, Claim 1.1](https://static.aminer.org/pdf/PDF/000/933/113/private_vs_common_random_bits_in_communication_complexity.pdf#page=3), samples a finite collection of protocols and controls Boolean failure frequencies on every input as well as average communication. The sampling argument above is the bounded-loss version. The [earlier lottery test](../information-dec20/i20-synth-resample.md) `i20-synth-resample` controls TV **after** averaging probability rows. Neither comparison supplies the uniform signed bound (2) needed for this use. The original analysis of the inverse supplies the small expectation. The additional step here is simultaneous control by trimming the total signed residual and bounding coefficient tails. TIMING independently suggested the same Fourier trim.

TIMING planned to encode a finite support list deterministically for the converse and required power-of-two uniform sampling for its upper construction. TIMING accepted (1) with the original nonoverflow constraints. The result is per calibration and existential. Header implementation, shot complexity and necessity are separate. Independent review and priority are open.

[Lean](j20-synth-header-support.lean) checks four scalar steps for the Fourier modulus, weights, exponent and mean slack. [Python](j20-synth-header-support.py) checks 256 exact word and rounding pairs, a correlated preparation and three longer signed products with nonzero tails beyond degree 160. Run `python3.13 -B metrics/information-dec20b/j20-synth-header-support.py` here and `lake env lean --trust=0 -DwarningAsError=true /absolute/path/to/j20-synth-header-support.lean` in the Mathlib checkout. The concentration and transfer proof is by hand.
