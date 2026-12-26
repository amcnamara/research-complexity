# Why one stationary source behaves differently

MIX · cr-fixed-sensor · external application · candidate

Take one stationary jot in [Elgendy and Chan, Section II, (3)–(4)](https://arxiv.org/pdf/1704.03886v2#page=3), [journal version](https://doi.org/10.1109/TCI.2017.2781185). At each fixed exposure a fresh Poisson sample of the same unknown mean $u$ is compared to the same integer threshold $`b\ge1`$. We estimate the mean per exposure. There is no spatial pooling, change in exposure, second source of light, extra read noise or separate pilot channel. Allow arbitrary computation, independent random coins and even adaptive stopping. The threshold itself is chosen deterministically from the known problem parameters.

Let $`0\le u\le A`$ with $`A\to\infty`$. Require absolute error at most $`1/A`$ with probability at least $`2/3`$ for every $u$. Minimize worst expected exposures over both $b$ and all estimators. Write the result as $`M(A)`$. Then

```math
                     \lim_{A\to\infty}\frac{\log M(A)}{A}=1 .       \qquad (10)
```

The same holds with a fixed number of exposures. This target makes the comparison to [the steered scalar test (10)](../cr-steered-threshold/sensor.md) at `a472c4abec2dcd8d97bfd817559db5a9212f7ee7` direct. There $`R=A^3`$, so adjustable comparisons use order $`A^3`$ adaptive exposures or $`A^{7/2}`$ exposures with a varying list chosen in advance. A single threshold is more restrictive even than an advance list. Those scalar results and (10) concern estimation from new observations. They impose no exact simulation requirement.

## Two pairs suffice for the converse

For two means separated by one, successful estimation gives a test with total variation distance between record laws at least $`1/3`$ for $`A\gt2`$. If the single-bit success probabilities differ by $`\delta`$, couple on the same uniform variate each round and share the independent tape. Until the first different outcome the policies, including any stopping decisions, agree. The probability of any difference is at most $`\delta`$ times the expected number of observations under the first mean, by summing over rounds reached there. This handles unbounded stopping times of finite expectation.

* If $`b\le A/\sqrt{\log A}`$, use $`u=A-1,A`$. Either zero probability is at most $`\Pr\{\mathrm{Pois}(A-1)\le b\}`$. With $`v=A-1`$, Chernoff bounds this by $`\exp(-v+b+b\log(v/b))=\exp(-A+o(A))`$ **uniformly** in this range, since $`b/v=o(1)`$ and $`s\log(1/s)\to0`$ at zero.
* If $`b\gt A/\sqrt{\log A}`$ use $`u=0,1`$. Now $`\delta=\Pr\{\mathrm{Pois}(1)\ge b\}\le\exp(-b\log b+b-1)`$, with exponent at most $`-(1-o(1))A\sqrt{\log A}`$.

Hence every choice needs at least $`\exp(A-o(A))`$ worst expected exposures. For an upper bound take $`b=1`$ and $`m=\lceil C A^2 e^A\rceil`$ exposures. The empirical zero frequency estimates $`p=e^{-u}`$ with variance at most $`p/m`$. Its relative error is at most $`1/(2A)`$ with probability at least $`2/3`$ by Chebyshev for large enough $C$, since $`p\ge e^{-A}`$. Project to $`[e^{-A},1]`$ and take the negative logarithm. On that event the error is at most $`1/A`$, proving (10).

## Scope of the comparison

[Elgendy and Chan, Propositions 3–5 and Section IV](https://arxiv.org/pdf/1704.03886v2#page=5) give scalar information, a brightness-dependent oracle for a signal-to-noise bound and a threshold search. [Chan, Theorem 3](https://arxiv.org/pdf/2208.10350#page=9) treats a dynamic range defined through signal-to-noise ratio with read noise. [Dvir, Torem, Gupta and Schechner, (24)–(25)](https://arxiv.org/pdf/2601.07599#page=4) show exponential growth of a variance bound for binary fixed-bin sensing at high flux. The saturation phenomenon is known. Equation (10) uses finite-error testing allowing bias, stopping and the best **single** integer threshold at each range. [Lau and Scarlett, Theorem 11](https://arxiv.org/pdf/2604.07796#page=10) addresses nonadaptive interval queries over larger distribution classes. Its bounded-support alternatives and its freedom to vary the queries give a different comparison.

The oscillator supplies a new operation every time a measurement is requested. It can pool unknown intensities, calibrated coarsely by charged earlier shots, **before** the fixed comparison. Changing which sites are read changes the Poisson mean. In [the reference identity (2)](reference.md#a-decomposition-using-the-other-sites) backgrounds cancel in the linear combination of means. Each individual shot still has the noise of its entire chosen pool. This is unavailable for the isolated stationary source. Neither spatial oversampling that divides a fixed flux nor grouping stored bits after detection implements this operation.
