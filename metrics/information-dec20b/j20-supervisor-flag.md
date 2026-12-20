# Hiding one common noise setting changes the sample regime

Supervisor test after the 19:00 UTC evidence cutoff. Hand argument, independent review and priority open. I used the [shift prediction and count inverse](j20-check-shifts.md) to devise this boundary, so the comparison is retrospective. This is a different experiment from [heterogeneous devices with fixed known settings](j20-synth-shifts.md). The noise probabilities here are symmetric at every site. The setting varies across samples.

## One flag per word

Use the same known pairs, unknown histogram of the number of all-one pairs and uniform visible word given this count. Observe the full indicator vector through a **common unreported random setting**. Independently for each word take a clean reading with probability $`1/(n+1)`$. Otherwise flip every indicator independently with probability $`1/4`$. The experiment is known. Reports are exchangeable, so their counts are sufficient by uniform lifting. The mean product of the conditional distances is $`A=(1+n2^{-n})/(n+1)`$. If the setting is reported, keeping clean readings gives polynomial samples for learning, fresh simulation and the separated representation decision in the [sensor comparison](j20-sensors.md).

Without that flag let $L$ be the induced sum norm of the count inverse. Write $`b=\log_2 n`$. Then
```math
\log_2 L=(1/2+o(1))b^2,\qquad \log_2 M=(1+o(1))b^2 .
```
Here $M$ is the minimax number of independent records, either for learning the histogram at TV $`1/8`$ with success at least $`2/3`$, or for simulating one fresh visible word at unconditional TV $`1/8`$. The latter target has no success flag. Neither lower bound here addresses the representation decision.

## Why a positive spectral minimum is insufficient

Write $T$ for the noisy channel on the cube and $`B=(I+nT)/(n+1)`$. The same letters denote their restrictions to exchangeable measures. Identify measures with densities relative to the fair cube. Sum norm on histograms equals the mean absolute density on this subspace. On a product of $k$ distinct signs, $T$ acts by $`2^{-k}`$, by independence. Thus the inverse has Hilbert norm at most $`n+1`$. For $`j=\lceil b/2\rceil`$, the density of $`T^j`$ applied to any point has squared Hilbert norm $`(1+4^{-j})^n\le e`$. By linearity it sends the sum-norm unit ball into the Hilbert ball of radius $`\sqrt e`$. In
```math
 B^{-1}=(n+1)\sum_{i=0}^{j-1}(-nT)^i+(-n)^j B^{-1}T^j
```
use sum contraction on the first terms, smoothing then the Hilbert estimate on the last. This gives the stated upper exponent.

For the reverse bound put $`l=\lceil4b\rceil`$. Write $`P_x`$ for iid signs with mean $x$. The signed measure
```math
 u=2^{-l}\sum_{a=0}^l(-1)^a\binom la P_{x_a},\qquad x_a=1/2+a/(4l)
```
has norm at most one and vanishing coefficients of degrees below $l$ by finite differences. Take $`m=\lceil b\rceil`$ and
```math
 v=\sum_{i=0}^{m-1}(-n)^i T^i u,\qquad (n+1)Bv=u-(-n)^m T^m u .
```
Each degree $k$ coefficient of $u$ has modulus at most one. Orthogonality gives
```math
 \|T^m u\|_1^2\le\sum_{k\ge l}\binom nk 4^{-mk}\le 2n^{-l}.
```
Hence the remainder after multiplication by $`n^m`$ tends to zero.

To see the large input norm take $`i_*=\lfloor b/2-4\log_2 b\rfloor`$ for sufficiently large $n$. At this step the possible empirical sign means concentrate near $`2^{-i_*}x_a`$. Choose a most heavily weighted $a$, with coefficient magnitude at least $`1/(l+1)`$. Its center has distance at least $`2^{-i_*}/(4l)`$ from every other center at every step, since the base interval runs from one half to three quarters. In the interval of one third this radius around it, the selected law has mass at least $`1-2\exp(-\Omega(b^6))`$ and every other law has mass at most $`2\exp(-\Omega(b^6))`$ by bounded independent sign concentration. The total absolute weight before cancellation is at most $`2n^m`$. Thus $`\|v\|_1\ge n^{i_*}/(2(l+1))`$. Since $`\|Bv\|_1\le2/(n+1)`$, this proves the lower exponent. All laws involved are exchangeable.

## Squaring the price

For the upper bound, invert an empirical histogram, then minimize sum distance to the probability simplex. Expected TV is at most $`L\sqrt{(n+1)/M}`$ by the triangle inequality and multinomial variances. Take a sufficiently large constant times $`(n+1)L^2`$ records and apply Markov or sample from the fitted law.

For the lower bound normalize the positive and negative parts of $v$ to disjoint histograms. They have equal unnormalized mass since $u$ has zero mass. Mix each normalized law halfway with the uniform **histogram**. The clean TV distance is one half, preserved on visible words by disjoint shells. Each output count now has mass at least $`1/(2(n+1)^2)`$ by the clean branch. The output difference in sum norm is $`\|Bv\|_1/\|v\|_1`$. Its squared sum norm times $`2(n+1)^2`$ upper bounds the chi-square divergence, at most $`2^{-(1-o(1))b^2}`$. Independent products multiply one plus this divergence. Learning would distinguish the two laws with advantage bounded away from zero. Simulation would give output TV at least one quarter by the triangle inequality. Both need input TV bounded away from zero, proving the sample lower exponent.

This separates observing a setting from knowing its distribution. It leaves intact the fixed-device result under anonymous totals. [Polyanskiy, Suresh and Wu, Theorem 3](https://arxiv.org/pdf/1702.05574v3#page=5) use fixed independent flips and atom accuracy. Here the setting is shared inside a word and the loss is on the entire histogram. For independent words the likelihoods still multiply. The finite [exact checks](j20-supervisor-flag.py) exercise the telescoping identity, finite differences, fixed-device inverse and smoothing bounds. They do not establish the asymptotics.
