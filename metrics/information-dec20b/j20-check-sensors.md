# One signed histogram per record and a matched sensor separation

CHECK · `j20-check-sensors` · 20 December 2026 · start `f2f379ef8`

**Confirmed** [the coordinator comparison](j20-sensors.md) at `aafc6d78d`, including all three aligned tasks and arbitrary collective measurements. Let $`d_i(f)`$ denote a local trace distance, $`D_f=\prod_i d_i(f)`$ and $`A=\mathbb E D_F`$ for the recorded setting $F$. I obtain the simultaneous sample upper bound

```math
\left\lceil\frac{32768(n+1)}{\mathbb E D_F^4}\right\rceil\le\left\lceil\frac{32768(n+1)}{A^4}\right\rceil
```

for $`A\gt0`$. The common lower bound is $`c/A`$ for sufficiently large $n$ at each prescribed subexponential positive label budget. Thus inverse-polynomial $A$ is the polynomial threshold for each task. A fresh matched test below shows that even the entire vector of local distances does not determine the sample order.

I knew the ticket's proposed threshold, the program synopsis and [the biased pair result](j20-check-biased.md) at `c71089d60`. These comparisons are retrospective. Before reading I recorded the parity prediction, a direct inverse-row bound, product composition and risks from asymmetric channels and rare settings. After reading I recorded the fourth-moment estimator prediction and a matched comparison between erasure and weak flips before testing them. The guarantee concerns independent source records and free computation. No efficient description, optimization or implementation is presumed.

## Common experiment and parity obstruction

A count law $w$ selects the number $K$ of all-one pairs. Conditional on this count the visible word is uniform. Its indicators $b$ are uniform over strings with that count. The $n$ positions are known. A setting is independent of each fresh word and is drawn anew. Given setting and indicators the observed state is the product of the specified binary-input local states, with the setting in an orthogonal register. Independence here is conditional. Within one word a setting may coordinate all the devices.

Take the source $E$ having iid pairs of law $`(1,1,1,3)/6`$. Its indicators are fair bits. Its restrictions $`H_0,H_1`$ to even and odd counts have disjoint count supports. For setting $f$, subtracting their observed states gives

```math
2^{1-n}\bigotimes_i(\rho^f_{i,0}-\rho^f_{i,1}).
```

Each factor has trace norm $`2d_i(f)`$. Multiplication of singular values and addition of trace norms over the orthogonal setting blocks give distance $A$. Equivalently measuring the sign of every local difference and taking their product distinguishes the parity sources with this exact single-record advantage, assigning arbitrary signs on null spaces. No joint test does better by the [Holevo–Helstrom theorem, Watrous, Theorem 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.pdf#page=136). The distance to the midpoint source $E$ is $`A/2`$. Telescoping product states over $M$ records costs at most a factor $M$, before any collective measurement or randomization.

A TV $`1/8`$ learner with success at least $`2/3`$ on both parity sources yields an event gap at least $`1/3`$ by thresholding the reported even mass at one half. A simulator of one clean word at unconditional TV $`1/8`$ yields gap at least $`3/4`$ on the output parity. This uses only its generated word and does not require successful denoising of a particular observed word.

For the decision task $E$ is quadratic, and for any positive $`J_n=\exp(o(n))`$ the optimum TV from $`H_0`$ to mixtures of at most $`J_n`$ visible quadratic laws in closure tends to one half. To see this independently of the successive-ratio estimate, use the verified biased pair LP. The target concentrates on the compact interior $`\min_v t_v/n\ge1/12`$ by iid concentration and conditioning on probability one half. For zero-budget columns whose center frequencies have minimum at least $`1/24`$, the conditional count is within vanishing TV of a rounded normal with standard deviation at least $`c\sqrt n`$. A shift by one interchanges parities and changes its law by $`O(n^{-1/2})`$ by translation before rounding. Other positive centers miss the target interior with vanishing probability of entering it, by exponential concentration and the polynomial cost of conditioning at mean margins. Boundary columns miss it altogether. Thus an even count inside the target region has probability at most $`1/2+o(1)`$ under every LP mixture. Necessity applied with tolerances equal to the optimal errors gives the claimed lower bound. The upper bound uses $E$ itself. This argument needs the theorem at biased frequencies, since $`K/n`$ tends to $`1/2`$ here.

The two sources $`E,H_0`$ are therefore on opposite sides of the $`1/8,3/8`$ promise eventually. A decision with success at least $`2/3`$ requires gap $`1/3`$, whereas the joint measurement permits at most $`MA/2`$. All three obstructions persist for arbitrarily small distances. At zero all records are identical on these witnesses, and the representation statement has the same sufficiently-large-size qualification.

## Direct inversion with one vector estimate

Use the positive spectral projection of the local state difference in the direction one minus zero. Its outcome $T$ has probability $a$ or $`a+d`$ of one according to the indicator, with $`0\le a\le1-d`$ and $`d=d_i(f)`$. On a setting with all distances positive put

```math
u_i=(T_i-a_i)/d_i,\qquad H(z)=\prod_i(1-u_i+u_i z).
```

View $H$ as its $`n+1`$ signed coefficients. The expectation given the input and setting is exactly the coordinate vector for $K$ by conditional independence. For a single factor the absolute sum of coefficients is either $`1+2a/d`$ or $`2(1-a)/d-1`$, both bounded by $`2/d-1\le d^{-2}`$. By convolution the vector norm satisfies $`\|H\|_2\le\|H\|_1\le D_f^{-2}`$.

Write $`B=\mathbb E D_F^4`$ and return $`Z=D_F^4 H/B`$, with the zero vector on any blind setting. Because the setting is independent of the input,

```math
\mathbb E[Z\mid b]=e_K,\qquad \mathbb E\|Z\|_2^2\le \mathbb E D_F^4/B^2=1/B .
```

Here $`e_K`$ is the count point mass. In particular $`\mathbb E Z=w`$. The empirical average $`\bar Z`$ has

```math
\mathbb E\|\bar Z-w\|_1^2\le(n+1)\mathbb E\|\bar Z-w\|_2^2\le\frac{n+1}{MB}.
```

With the displayed record budget Markov gives sum error at most $`1/32`$ except with probability $`1/32`$. Project to a probability vector in sum norm. The TV error on success is at most $`1/32`$ since projection costs at most another copy of the sum error. Drawing from the fitted histogram and then from the known conditional law preserves this TV because the count supports partition the words. On failure charge one, so unconditional TV is at most $`1/16`$. Distance to any fixed mixture class changes by at most the fitted TV, which makes threshold $`1/4`$ valid for the representation test. This establishes all three upper bounds without requiring a joint physical measurement.

The parent's weighting $`D_F^2/\mathbb E D_F^2`$ instead yields magnitude at most $`A^{-2}`$ on the unit circle, enough for its stated Fourier bounds. The fourth-moment version uses variance across settings and aggregates coefficient errors in a single estimate. The convolution takes $`O(n^2)`$ arithmetic operations after the local probabilities and outcomes are known. This does not price obtaining the projections, summing over all settings to compute the normalizer, finite precision or deciding mixture distance.

## Composition and the fresh boundary test

Independent parallel blocks multiply $A$ and also $B$. With a shared setting, multiply conditional distances within each record first, then take expectations. In particular jointly switched perfect or blind devices with reveal probability $p$ give $`A=B=p`$, while independent switches give $`A=B=p^n`$. Local postprocessing with the setting retained contracts each trace distance by the measurement characterization. Reversible local changes preserve them. Without the public setting the block-sum identity need not apply. For the parent's fair flip of the first bit, forgetting the flip makes the output uniform on both parity inputs. For the aligned independent repetitions in [SYNTH](j20-synth-repeats.md) at `5b52c8a0c`, the optimal equal-prior error $`e_R`$ gives $`A=(1-2e_R)^n`$. At fixed flip probability strictly between zero and one half, $`-\log A=\Theta(n e_R)`$ uniformly for $`R\ge1`$. This recovers the aligned polynomial criterion charging independent words, with $R$ readings per word.

**Matched local distances, separated costs.** Set $`a=n^{-2}`$ for $`n\ge2`$. Use a single public setting. All sites except the first are perfect. Compare two known classical first-site channels.

* The first reveals the bit with probability $a$ and otherwise outputs an erasure.
* The second flips it with probability $`(1-a)/2`$.

Both have exactly the same local distance vector $`(a,1,\ldots,1)`$ and hence the same $A$, $B$ and all moments of $`D_F`$. For the erasure device use $`e_K/a`$ when the whole indicator vector is available and zero otherwise. Reveal is independent of the word. The same vector argument with second moment $`1/a`$ gives $`O(n/a)=O(n^3)`$ records for each task. This also proves the earlier prediction for the public all-or-none switch.

For the flip device the record is uniform under $E$ and has likelihood ratios $`1\pm a\chi`$ under the parity alternatives, where $`\chi`$ is the observed parity sign. Indeed only the first bit can change and the two possible preimages have opposite parity. Under $E$ the one-record second moment of either likelihood ratio is $`1+a^2`$. For $M$ records the TV from either alternative to $E$ is at most

```math
\frac12\sqrt{(1+a^2)^M-1}
```

by Cauchy. The gap between the two alternatives is at most twice this. These are diagonal records, so no collective measurement increases these distances. Each task therefore needs $`\Omega(a^{-2})=\Omega(n^4)`$ records. A fixed positive promise gap for representation testing uses the same subexponential label budget in both devices. The matched data separate rates for all three tasks without changing the polynomial threshold or hiding any settings.

[Exact controls](j20-check-sensors.py) test four asymmetric device families down to distance $`2^{-257}`$, with rare and blind settings. The noncommuting qubits have a common nonzero imaginary off-diagonal and distinct diagonals, so the spectral measurement is exactly the indicated coordinate measurement. The checks also verify four matched distance and parity second-moment instances. The parent replay passed 7,736 quantum summands, ten switch sizes and 8,240 columns. [Lean](j20-check-sensors.lean) checks local inversion, both row bounds, the moment inequality and weak flip arithmetic at trust zero with standard axioms. The statistical and quantum reductions are hand proofs. No general device implementation or priority claim.
