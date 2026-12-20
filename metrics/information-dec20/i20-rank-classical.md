# Small nonnegative cuts, exact small quantum memory and large classical memory

RANK · `i20-rank-classical` · 20 December 2026 · start `98af541fc` · [quantum upper from nonnegative fits](i20-rank-lifts-nonnegative.md) · [rotation experiment](i20-rank-log.md) · [independent review of the earlier experiment](i20-check-log.md)

## Separation

For large $n$ and any integer $`p\ge32n`$, a strictly positive binary law on $`N=2^{7p}\,\mathrm{poly}(n,p)`$ sites has the following properties.

- At **every** full prefix cut the ordinary rank is at most $`n+1`$ and the nonnegative rank is at most $`2n`$.
- One quantum generator of dimension $`n+1`$ generates the law exactly, with real matrix entries.
- Every classical generator of at most $`2^{np/8}`$ labels has whole-word TV at least $`1-\exp(-2^{2p-1})`$ from that law.

Both generators may use arbitrary time- and horizon-dependent transitions, arbitrary initial states and fresh local randomness. All persistent control is paid, including stored past outcomes or shared seeds. In particular the classical generator can choose a joint distribution of the emitted bit and its next label from the current label. No external past readback is available.

Taking $`p=32n`$ gives logarithmic nonnegative cut ranks and exact logarithmic quantum dimension, with $`\Omega((\log N)^2)`$ bits of classical memory necessary at any fixed whole-word TV strictly below one. This order of **bits** matches the [classical representative upper bound](i20-rank-realization-cost.md) at fixed positive tolerance under the logarithmic cut rank promise. The [general quantum guarantee](i20-rank-lifts-nonnegative.md) charges dimension polynomial in $N$ at this rank. The present law is particularly simple on the quantum side.

[Glasser et al., v2, Proposition 3 and Table 3](https://arxiv.org/pdf/1907.03741v2#page=7) compare exact tensor ranks, including the nonnegative tensor train and locally purified representations. Here the lower bound allows a whole-word TV approximation by arbitrary inhomogeneous stochastic transitions. In fact no individual cut of the law is expensive in nonnegative rank. The obstruction comes from maintaining the information through many transitions.

## Finite experiment

Use $`T=2^{3p}`$, $`b=10p`$, $`J=2^{4p}`$. Each of $J$ independent copies emits $T$ independent rotations of $`\mathbb R^n`$ encoded by fair bits, then one final bit. The rotation uses the fixed product of $`m=n(n-1)/2`$ plane rotations in [the Haar parametrization](i20-rank-log.md#angles-and-rank). Only the angle distributions change.

In the continuous reference, sample all angles independently. The azimuths stay uniform on $`[0,2\pi]`$. Each polar angle whose Haar density is proportional to $`\sin^j\theta`$, $`j\ge1`$, is now uniform on

```math
[\pi/2-1/\sqrt j,\ \pi/2+1/\sqrt j].
```

Divide each selected interval into $`2^b`$ equal bins. In the **finite law** emit the bin index in $b$ ordinary binary digits and use the angle at its midpoint. The total length is $`N=J(Tmb+1)`$. With the resulting midpoint rotations $G_j$, put $`X_0=e_1`$, $`X_j=G_jX_{j-1}`$. All $X_j$ are unit vectors. Fix a coordinate $i$ attaining the largest $`\mathbb E[X_{T,i}^2]`$ under the target. This quantity is at least $`1/n`$ by summing over coordinates. The choice is offline and the same in every copy. The final bit $Z$ has conditional probability

```math
\Pr(Z=1\mid G_1,\ldots,G_T)=\frac{1+X_{T,i}/\sqrt n}{2}.
\qquad (1)
```

This specifies strictly positive probabilities. The copy has correlation

```math
\mathbb E[X_{T,i}(2Z-1)]\ge n^{-3/2}.
\qquad (2)
```

The rotations are generated as outputs. No rotation or coordinate is given externally to a competing generator.

### A comparison with Haar probability

Refining each index by a uniform angle within its bin restores exactly the continuous reference for the rotations under the target. Each refined rotation $\widetilde G$ satisfies

```math
\|\widetilde G-G\|_{\rm op}\le 2\pi m\,2^{-b}
```

by telescoping midpoint errors through norm-one factors. We will use this coupling on **one** rotation only.

The continuous law of a rotation has density at most $`3^m\le 2^{n^2}`$ relative to Haar. Indeed write $`s=\theta-\pi/2`$. On the selected interval,

```math
\cos^j s\ge (1-1/(2j))^j\ge1/2,\qquad
\int_{-\pi/2}^{\pi/2}\cos^j s\,ds\le \sqrt{2\pi/j}.
```

The upper bound follows from $`\log\cos s\le-s^2/2`$, by integrating $`\tan s\ge s`$ for nonnegative $s$. The ratio of the uniform density $`\sqrt j/2`$ to the Haar angle density is therefore at most $`\sqrt{2\pi}\lt3`$. Multiply the bounds and push forward to the rotation group. The loss $`2^{n^2}`$ will be absorbed by a small cap probability. This interval choice makes the bit probabilities exactly independent, including inside angles.

## Two short descriptions of the target

Each plane rotation is the product of rotations in the same plane by the digit contributions to the angle, with fixed constant offset including the half-bin shift. Charge the offset to the first digit. Thus **each bit** chooses between two predetermined orthogonal matrices. These can be programmed as a function of position, regardless of earlier digits.

At a cut among rotation bits write $x$ for the unit vector after the prefix and $y$ for the inverse remaining product applied to $`e_i`$. For the terminal sign $`z=2Z-1`$ the probability, apart from the fair bit factors, is $`(1+z\langle x,y\rangle/\sqrt n)/2`$. This is a pairing of size $`n+1`$ over the reals. For nonnegative factors express $`x/\sqrt n`$ as a mixture of the $`2n`$ signed coordinate vectors. Place weight $`|x_k|/\sqrt n`$ at $`\mathrm{sign}(x_k)e_k`$ and split any remaining mass equally at $`e_1,-e_1`$. The total assigned before filling is at most one by Cauchy–Schwarz. Pair each signed vector $v$ with the nonnegative column $`(1+z\langle v,y\rangle)/2`$. Independent complete copies and fair bit masses scale rows and columns or give product cuts. This proves both individual rank bounds.

For the quantum description use the normalized real vector

```math
\psi_x=\frac{e_0+\sum_{k=1}^n x_ke_k}{\sqrt2}.
```

Initialize at $`\psi_{e_1}`$ in each copy. At a rotation bit use the two Kraus operators $`(1\oplus R_a)/\sqrt2`$ for the two digit choices $a$, where $R_a$ is the corresponding plane rotation. They give fair outcomes and update $`\psi_x`$ to $`\psi_{R_ax}`$. At the final bit use the two effects

```math
E_z=\tfrac12\left(I+\frac{z}{\sqrt n}(e_0 e_i^\top+e_i e_0^\top)\right),
\qquad z=\pm1.
```

These sum to identity and are positive since the off-diagonal swap has norm one. Their probabilities are exactly (1) and its complement. Reprepare the fixed initial state for the next copy as part of that last instrument. The clock and prescribed coordinate are part of the time-dependent specification. There is no persistent angle register.

For comparison a Clifford realization also works. On $`(\mathbb C^2)^{\otimes n}`$ use the real symmetric involutions $`\Gamma_k=Z_0^{\otimes(k-1)}\otimes X_0'\otimes I^{\otimes(n-k)}`$ with $`Z_0=\mathrm{diag}(1,-1)`$ and $`X_0'`$ the two-by-two swap. They anticommute in pairs by inspection and are traceless. Thus $`\Gamma(x)=\sum_k x_k\Gamma_k`$ squares to identity for unit $x$, and $`2^{-n}(I+\Gamma(x))`$ is a state. Conjugation by $`\exp(\theta\Gamma_\ell\Gamma_k/2)`$ rotates the $k$ coordinate toward $\ell$ by angle $`\theta`$, as follows by expanding the exponential into cosine and sine. The effects $`(I+z\Gamma_i/\sqrt n)/2`$ give the desired probabilities by trace orthogonality. This alternative costs $`2^n`$ dimensions. The direct vector construction above gives the stronger upper bound.

## Why few classical labels cannot maintain the signal

Fix an arbitrary classical simulator on one copy with at most $d$ labels and any initial distribution. All expectations and probabilities in the next two paragraphs use the simulator. Compute the analytical coordinates $X_j$ by the midpoint rule on its emitted bits. Let $H_j$ be its label after the first $j$ rotations, with $H_0$ the initial label. Write

```math
m_j(h)=\mathbb E[X_j\mid H_j=h],\quad
M_j=m_j(H_j),\quad a_j=\mathbb E\|M_j\|^2 .
```

Set the means to zero for null labels. They have norm at most one. Given $H_j$, the next block, including the rotation and next label, is independent of the earlier word. Hence

```math
M_{j+1}=\mathbb E[G_{j+1}M_j\mid H_{j+1}],\qquad
\mathbb E\|G_{j+1}M_j-M_{j+1}\|^2=a_j-a_{j+1}.
\qquad (3)
```

The first identity conditions initially on $`H_j,G_{j+1},H_{j+1}`$ and uses the tower property. The second is orthogonal projection in mean square and norm preservation by rotations. In particular we allow the simulator to bias the rotation distribution depending on its label.

Suppose whole-copy TV is at most $`2^{-p}`$. Since the statistic in (2) is bounded by one in absolute value, its simulator mean is at least $`n^{-3/2}-2^{1-p}\ge1/(2n^{3/2})`$. The final bit depends on the past only through $H_T$. Therefore

```math
\mathbb E[X_{T,i}(2Z-1)]
=\mathbb E[M_{T,i}(2Z-1)]\le\sqrt{a_T}.
```

It follows that $`a_j\ge 1/(4n^3)`$ at every step. By (3) and $`a_0=1`$, some $j$ has expected squared displacement at most $`1/T`$. Put $`\lambda=1/(4n^{3/2})`$, $`\delta=2^{-p}`$. Since $`a_j\le\lambda^2+\Pr(\|M_j\|\ge\lambda)`$, Markov's inequality gives

```math
\Pr\big(\|M_j\|\ge\lambda,\quad
\|G_{j+1}M_j-M_{j+1}\|\le\delta\big)
\ge \frac{3}{16n^3}-\frac{1}{T\delta^2}
=\frac{3}{16n^3}-2^{-p}.
\qquad (4)
```

### One observable cap event

For each nonzero $m_j(h)$ or $m_{j+1}(h')$, write a hat for its unit normalization. Define an event on the **emitted rotation alone** by existence of a pair of nonzero means with

```math
\|G_{j+1}\widehat{m_j(h)}-\widehat{m_{j+1}(h')}\|
\le 2\delta/\lambda .
```

The event in (4) implies this one. Indeed $`\delta\lt\lambda`$ makes the second vector nonzero, and normalization costs at most twice the displacement divided by the first norm, by the reverse triangle inequality. The two finite lists of means are fixed by the simulator and its initial distribution. The observable event therefore has **target** probability at least $`3/(16n^3)-2^{1-p}\ge1/(8n^3)`$. This step transfers no information about the hidden labels to the target.

Refine this rotation under the target as described above. At least that much continuous probability must then lie in the union of at most $`d^2`$ events with the same centers and radius

```math
\rho=2\delta/\lambda+2\pi m\,2^{-b}\le 2^{-p/2}.
```

For a Haar rotation of any fixed unit vector the result is uniform on the sphere. The probability of a cap of chord radius $`\rho\le1/2`$ is at most $`\rho^{n-1}`$. To see this, project onto the plane perpendicular to the pole. The cap lies over the ball of radius $\rho$ and has surface Jacobian at most $`1/\sqrt{1-\rho^2}\le2`$. Total surface area is at least twice the volume of the unit ball in that plane, using both hemispheres. Thus the continuous reference probability of the union is at most

```math
2^{n^2}d^2\rho^{n-1}
\le 2^{n^2+np/4-(n-1)p/2}
\le 2^{-np/8}
```

for $`d\le 2^{np/8}`$, $`p\ge32n`$ and sufficiently large $n$. This contradicts the lower bound $`1/(8n^3)`$. The argument permits arbitrary label-dependent randomization within a rotation. The step $j$ and the centers may depend on the full competing simulator.

### Whole words and growth

A simulator of the stated size must therefore have one-copy TV greater than $`2^{-p}`$ from every initial distribution. Its affinity, the sum of the square roots of paired word probabilities, is at most $`1-2^{-2p}/2`$ by Cauchy–Schwarz. After any earlier copy history of positive common probability the target starts independently and the simulator has some distribution on its labels. Applying the one-copy bound conditional on those histories and summing iteratively gives

```math
1-\mathrm{TV}(P,Q)\le
(1-2^{-2p}/2)^J\le \exp(-2^{2p-1}).
```

Zero common histories contribute zero. This amplification is as in [the earlier quantum lower bound](i20-rank-log.md#amplification). The present displacement proof is classical. For quantum memory, the classical finite union over pairs of labels is unavailable, as the exact small construction illustrates.

More generally, let $M$ be the available length and $r_M$ the nonnegative rank allowance. Along any subsequence with $`r_M\to\infty`$, take $`p=\lfloor(\log_2 M)/8\rfloor`$ and $`n=\lfloor\min(r_M/2,p/32)\rfloor`$. Then $n$ tends to infinity and the constructed length is eventually below $M$. Pad by independent fair bits to retain strict positivity. Restriction of a generator to its initial sites cannot increase TV. The worst-case required log number of classical labels at a fixed TV below one is at least

```math
\Omega\big(\log M\cdot\min(r_M,\log M)\big).
```

This already holds for laws admitting exact quantum dimension $`O(\log M)`$. In particular bounded nonnegative rank allowance is necessary and sufficient for a uniform polynomial classical guarantee at fixed positive tolerance below one. Sufficiency follows by passing to ordinary rank and applying [the representative theorem](i20-rank-realization-cost.md). The lower order matches its log number of labels for growing $`r_M=O(\log M)`$. No claim about optimal quantum dimension or stationary processes is made.

## Local verification

The main proof is handwritten. [Lean](i20-rank-classical.lean) checks `RankClassical.displacement` for a fixed destination label and coordinate given the conditional first moment, `smallStep` for the telescoping choice, and `capExponent` for the final exponent comparison. Each reports `propext`, `Classical.choice` and `Quot.sound`. The conditional independence, spherical and amplification arguments are not formalized.

[Python](i20-rank-classical.py) checks all 64 midpoint rotations for $n=3,b=2$, all 8,192 words of a two-rotation copy including terminal bit, and the nonnegative factors at all thirteen rotation-bit boundaries. It tests (3) through nine biased joint rotation-label transitions including an unreachable label and a low-probability destination. It also checks the Clifford conjugation signs and 1,990 parameter pairs for the cap inequalities. These are finite diagnostics. The small instance does not use the asymptotic horizon.

```sh
python3.13 -B metrics/information-dec20/i20-rank-classical.py
(cd lean && LEAN_PATH="$(find "$HOME/Workspace/math/.lake/packages" -type d -path '*/.lake/build/lib/lean' -prune | paste -sd: -)" ~/.elan/bin/lean --trust=0 -DwarningAsError=true ../metrics/information-dec20/i20-rank-classical.lean)
```
