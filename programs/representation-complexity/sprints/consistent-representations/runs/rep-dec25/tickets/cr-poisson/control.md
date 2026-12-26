# Keeping all oscillator means while changing the timing criterion

MIX · cr-poisson · candidate adverse test

The upper bounds use [mean and variance control (5)](screen.md). The lower bounds also need the law to hide what a matched mean hides, quantitatively as in [the comparison (2)](converse.md). Here is a counterexample dropping that hypothesis. Retain the unknown physical parameters, every admissible input, the two integer counts, fresh randomness, timing, cost, feedback and loss. Only the mechanism generating counts changes.

## One count with two possible jump sizes

For every time $`q_{i,t}\ge c p_i`$ for some known absolute $`c\gt0`$ and all large $n$. Indeed $`q_{i,1}\ge c p_i`$, and the response is nondecreasing in time by the real-root formula, including zero sites by continuity. Fix $`0\lt\alpha\le c/2`$. At a pool with mass $P$ and usual mean $`\mu`$ release the **single integer**

```math
 Y=U+2V,\qquad
 U\sim\mathrm{Pois}(\alpha P),\qquad
 V\sim\mathrm{Pois}((\mu-\alpha P)/2),
```

with independent components, independent pools and fresh draws each shot. Equivalently sum independent counts of this form from the sites, by addition of independent Poissons. This is a compound Poisson control, outside the assigned Poisson experiment. For every pool

```math
 \mathbb E Y=\mu,\qquad
 \mathrm{Var}(Y)=2\mu-\alpha P\in[\mu,2\mu],\qquad
 \Pr(Y\ \mathrm{odd})=(1-e^{-2\alpha P})/2 .
```

The parity identity uses the Poisson generating function at minus one. In particular a whole seven-site block in [the test](converse.md#fourteen-positions-per-hidden-orientation) has an identical mean under type reversal and **different** parity probabilities. Condition (2) fails even at equal means. The parity is available without disclosing the two components.

## Prices in this control

I get

```math
 E_{\rm jump}=\Theta_\varepsilon(d^2),\qquad
 B_{\rm jump}=\Theta_\varepsilon(nd),\qquad
 E_{\rm jump}/B_{\rm jump}=\Theta_\varepsilon(d/n).
```

For early disclosure average the odd indicators from $`\lceil Kd\rceil`$ unit shots per cell, clip the mean to the physical interval and invert. The inverse is Lipschitz on this interval since the derivative of the forward probability on $`[0,1]`$ is at least $`\alpha e^{-2\alpha}`$. Hence the summed mean squared errors are at most $`C/(Kd)`$ by $`\Pr(Y\ \mathrm{odd})\le\alpha P`$. For blind acquisition use $`\lceil Kd\rceil`$ singleton shots at each site, dividing average odd indicators by $`\alpha`$. The total absolute bias is at most $`C\sum_i p_i^2\le C/\sqrt n`$, and summed cell variance after aggregation is at most $`C/(Kd)`$. Both give joint success as on the [screen page](screen.md#joint-success-and-storage) with $K$ large. The blind estimator requires zero additional shots.

For lower bounds use exactly the same hidden block pairs, revealing both component counts for the distance comparison. For a pool of $k$ active sites and $`v=t/n`$ the means of the two components have orders $`k/n`$ and $`kv`$ respectively. Replacing one physical orientation changes them by $`O(1/n)`$ and $`O(v^2+1/n)`$. By the ordinary Poisson bound their total KL cost is at most

```math
 C\left(\frac1{kn}+\frac{(v^2+1/n)^2}{kv}\right)\le C'\frac{t}{kn}.
```

Summing over at most $k$ affected orientations in each pool and applying [the blind information calculation](converse.md#information-through-the-blind-prefix) yields mean squared neighbor distance at most $`C x/(nd)`$ for blind duration $x$. For early acquisition, flipping sign $j$ instead multiplies each change bound by at most $`C k_j`$. Hence the local information price is at most $`C t k_j^2/(kn)`$. As $`\sum_j k_j^2/k\le14 b\le Cn/d`$, averaging over the sign and applying the sequential chain rule bounds mean squared distance by $`C y/d^2`$ for duration $y$. The original union test applies without alteration, proving both claims for arbitrary adaptive protocols.

In particular at $`T=n`$ and fixed $d$, early disclosure saves an order here while it cannot do so in the assigned experiment. Matching first moments, even with additive site counts and uniformly comparable variances, is insufficient for the claimed criterion.

## Calibrated reference

Replace each physical response by a unit-duration Bernoulli bit of mean $`p_i`$ and release the same two sums. Direct sample averages with the same cell or singleton repetitions give the same two upper orders without any parity conversion. The [calibrated converse](../cr-tolerance/calibrated.md#lower-bounds-with-calibration-available) at `99afeba443294d34dc34bfcc07d6c536cbbfe5c1` supplies the matching adaptive lower bounds. Alternatively for direct Poisson means $P$, repeat the jump proof with just the first component of rate $P$ and raw sample averages. The jump control reproduces that timing dependence even though the nuisance parameters and original mean curves remain in place.
