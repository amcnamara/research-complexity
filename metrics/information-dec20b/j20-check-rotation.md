# A discounted count test for the terminal rotation

CHECK `j20-check-rotation`, starting at `a2dee6238`. I confirm the three claims and serial composition in [MIX](j20-mix-rotation.md) at `d49c15642`. I knew the endpoint method [for streams](j20-check-stream.md) and the [earlier phase review](j20-check-phase.md). Before reading MIX I identified arbitrary prefix distortion, phase collisions and biased readout as threats. After reading it I proposed replacing the two threshold events by one observable weight and telescoping the weighted harmonics. This tests the lower bound independently of any hidden good event.

## One law and two physical costs

Put $`u=(3+4i)/5`$, $`z=u^2=(-7+24i)/25`$, $`Z=z^{\sum_{j=1}^n X_j}`$. Generate $n$ independent fair signs $X$ and then a sign $Y$ with conditional plus probability $`1/2+\mathrm{Re}(Z)/4`$. Call this law $P$. Both machines have the position and horizon supplied, with free fresh private randomness. Every persistent control state counts. Neither has replay or an external persistent random tape.

Identify the plane with the complex numbers and start at $`e_1`$. For each sign $a$ use twice the real matrix for multiplication by $`u^a/2`$. This sums to effect $`I/2`$ per sign and rotates the normalized state by $`u^a`$. At the external terminal switch, for plus use three copies of $`e_1e_1^\top/2`$ and one of $`e_1e_2^\top/2`$, reversing the counts for minus. The effects sum to the identity. For a final unit vector $`(s,t)`$, the plus probability is $`(3s^2+t^2)/4`$, as required since $`s^2-t^2=\mathrm{Re}(Z)`$. The state resets to $`e_1`$. Thus two fixed rational instruments and dimension two suffice exactly, without storing Kraus indices.

For a split let $L$ sum the signs opposite $Y$ and $R$ sum the other first signs. The density against uniform is $`1+a\cdot b/2`$ for planar vectors $`a=z^L`$, $`b=Yz^{-R}`$. Three unit vectors $`v_j`$ equally spaced around the circle have zero mean and second moment $`I/2`$. Hence the density is the average of the three nonnegative products $`(1+a\cdot v_j)(1+b\cdot v_j)`$. If at least two signs contribute to $L$ and one to $R$, both vector ranges contain three distinct circle points, hence span the plane affinely. The constant and two coordinate columns on each side then give ordinary rank three, also settling nonnegative rank.

Indeed, $`c_k=25^k(z^k+\bar z^k)`$ has initial terms $`2,-14`$ and recurrence $`c_{k+2}=-14c_{k+1}-625c_k`$. Every positive index gives residue one modulo five. No positive power is real, and none has zero real part either. For distinct counts $`0\le k,k'\le b`$ and any positive integer harmonic $`\ell`$, the rational denominator gives

```math
1-\mathrm{Re}\,z^{2\ell(k-k')}\ge 25^{-2\ell b}=:\rho_\ell .
```

## A bound uniform over classical kernels

Now $b$ denotes the segment length $`W^2=o(\log n)`$ for positive integer state budget $W$. Fix any classical law $Q$ of that width, allowing a random initial state and time-dependent joint sign and state transitions. Take $`B=\lfloor n/b\rfloor`$ successive whole segments. For each segment, list one modal plus count for each pair of states connected by a positive segment transition, even if the starting state is never reached. Fix ties arbitrarily. Each list omits at least one of the $`b+1`$ counts. Let $M$ count the segments whose observed count is missing from their respective list. The lists depend on the kernels alone. Use the observable

```math
H=1-(1-\lambda)^M,\qquad \lambda=n^{-1/2},\qquad \mathbb E_P(1-H)\le (1-\lambda 2^{-b})^B=o(1).
```

The last estimate follows by independence under $P$ and $`B\lambda 2^{-b}\to\infty`$. Under $Q$ condition on every boundary state, the remaining signs and $Y$. On positive conditioning cells the product of transition probabilities factors by segment. Summing interior states separately leaves independent count laws, each determined by its two endpoints and the time interval. This allows arbitrary distortion of the observed prefix.

In one segment write $p$ for that count law, $`d=1-\max_k p(k)`$, $`U=z^{\ell(2k-b)}`$, $`\phi=\mathbb E U`$ and $`\psi=\mathbb E[(1-\lambda\mathbf 1_{\mathrm{miss}})U]`$. Two independent counts and the spacing estimate give

```math
1-|\phi|^2\ge\rho_\ell(1-\textstyle\sum_k p(k)^2)\ge \rho_\ell d,\qquad |\phi-\psi|\le\lambda d\le (2\lambda/\rho_\ell)(1-|\phi|).
```

The first inequality for the difference uses the selected mode on the list. Write $D$ for the conditioning data. The remaining phase has modulus one. Telescoping using $`|\psi_j|\le 1`$ gives

```math
|\mathbb E_Q[H Z^\ell\mid D]|=\left|\prod_j\phi_j-\prod_j\psi_j\right|\le \frac{2\lambda}{\rho_\ell}\sum_j(1-|\phi_j|)\prod_{i\lt j}|\phi_i|\le \frac{2\lambda}{\rho_\ell}=o(1).
```

This holds at each fixed harmonic, uniformly even on rare cells, since $`25^{2\ell b}=n^{o(1)}`$. No division by the conditional weight occurs.

## The sharp test and reset

Use $`H\mathbf 1_{\{Y\mathrm{Re}(Z)\gt0\}}`$. For fixed $`\tau\gt0`$ majorize the indicator by $`\min(1,\max(0,1+s/\tau))`$ at $`s=Y\mathrm{Re}(Z)`$. Uniform polynomial approximation on $`[-1,1]`$ reduces this continuous ramp to finitely many harmonics, including conjugates. Conditional on $D$ the sign $Y$ is fixed, and the constant term contributes the circular mean times $`\mathbb E_Q[H\mid D]`$. First send $n$ to infinity at fixed approximation, then send the approximation error and $`\tau`$ to zero. The circular means tend to one half since the boundary has zero arc length. Thus the test expectation under $Q$ is at most $`1/2+o(1)`$ uniformly.

Under $P$ the nonconstant harmonics $`(\mathrm{Re}\,z^\ell)^n`$ vanish in the limit. Apply the same approximation to the absolute real part, whose circular mean is $`2/\pi`$. As there are no ties and the discount costs vanishing mass, the test expectation tends to $`1/2+1/(2\pi)`$. The one-state fair generator has TV exactly $`\mathbb E_P|\mathrm{Re}(Z)|/4`$. This proves the limiting infimum $`1/(2\pi)`$ for whole-word TV.

For $h$ serial independent copies the reset retains dimension two. Each prefix cuts at most one copy, while arbitrary bipartitions cost at most $`3^h`$ products. Given earlier words the classical start distribution can be arbitrary. For any fixed $`0\lt c\lt1/(2\pi)`$ and sufficiently large $n$, every such conditional law has TV at least $c$, hence affinity at most $`\sqrt{1-c^2}`$ by Cauchy–Schwarz on sums and differences of square roots. Summing out the last copy repeatedly bounds total overlap by $`(1-c^2)^{h/2}`$. Null common histories contribute zero. Any fixed tolerance below one is therefore defeated by a sufficiently large fixed $h$.

## Coverage

[Python](j20-check-rotation.py) checks 1,122 discounted products exactly, including tied, deterministic and skew counts, and computes fair TV before rounding. [Lean](j20-check-rotation.lean) checks the product step, discount inequality and terminal identity under trust zero with `propext`, `Classical.choice` and `Quot.sound`. The probabilistic bridge, ranks, instruments and limits remain hand proofs. The parent replays also passed.

[Monràs and Winter, v1, Theorem 6](https://arxiv.org/pdf/1412.3634v1#page=5) concerns invariant polyhedral cones for exact positive realization. Here the switch is supplied externally and the lower bound allows horizon-dependent approximate realizations. This check excludes the separate stationary result at `fa54cc41e` and larger width regimes. No priority determination.
