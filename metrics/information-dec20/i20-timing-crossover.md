# Receiver information across the biased CHSH transition

TIMING · `i20-timing-crossover` · 20 December 2026 · starting revision `7ab2bc666`

Let Alice and Bob receive independent bits $x,y$ each zero with probability $p$, and set $`q=1-p`$. The bias is the expected product of their two answer signs times $`(-1)^{xy}`$, counting every trial. Use any finite input-independent shared entanglement and any fixed finite schedule with routing, timing and activity encoded on the wires. Retain all environments. Each message costs half its conditional mutual information in bits with the full purifying input reference given the whole receiver memory before arrival. Write $`C_p(\delta)`$ for the infimum total cost at bias at least the silent quantum optimum $`u(p)`$ plus $\delta$.

Put $`p_0=1/\sqrt2`$, $`h=|p-p_0|`$ and $`s=h+\sqrt\delta`$. Uniformly for positive $\delta$ and sufficiently small $s$,

```math
C_p(\delta)\asymp
\begin{cases}
(\delta^2/s)\log_2(1/\delta),&p\le p_0,\\[0pt]
\delta s\log_2(1/s),&p\ge p_0 .
\end{cases} \qquad (1)
```

The constants work simultaneously for every choice of $p$ and $\delta$ in this range. This includes fixed nearby probabilities. At distance $`O(\sqrt\delta)`$ both sides have the [transition law](i20-timing-critical.md) of `7ab2bc666`. Farther away the two sides have different logarithms. For instance at $`h=1/\ln(1/\delta)`$ the side with a quantum advantage costs order $`\delta^2\ln^2(1/\delta)`$ while the classical side costs order $`\delta\ln\ln(1/\delta)/\ln(1/\delta)`$. A shared switch used only on the classical side is responsible for the cheaper upper bound there.

## A deficit identity uniform in the probabilities

Let $`r=p-q`$, $`a=2pq`$ and for $`0\le g\le2`$ set

```math
f(g)=p\sqrt{1-ag}+q\sqrt{r^2+ag},\qquad
g_*=\max\left(0,\frac{q^2-p^2r^2}{a(p^2+q^2)}\right).
```

The [silent calculation of Lawson, Linden and Popescu v1, (8)–(15)](https://arxiv.org/pdf/1011.6245v1#page=3) gives $`u(p)=f(g_*)`$. Here both zero probabilities in that paper are $p$. Indeed $`q-pr=1-2p^2`$, so $`g_*\asymp h`$ on the interior side $`p\lt p_0`$. On the endpoint side $`p\ge p_0`$ the maximum is at zero with $`-f'(0)\asymp h`$ and $`u(p)=p+qr`$. The negative second derivative is bounded above and below by positive constants uniformly in the stated range, since both roots stay at least $r$.

For reflections $`A_x,B_y`$ on a unit shared vector $\xi$, use $`S=(A_0A_1+A_1A_0)/2`$, $`K=(A_0A_1-A_1A_0)/2`$, $`g=\langle I-S\rangle_\xi`$, $`m=\|K\xi\|^2\le2g`$. Put

```math
c_0=\sqrt{1-ag_*},\quad c_1=\sqrt{r^2+ag_*},\quad
F_y=(pA_0+(-1)^y qA_1)/c_y.
```

The bias deficit $d$ relative to $`u(p)`$ satisfies

```math
d=-f'(g_*)(g-g_*)+\tfrac12\mathbb E_y c_y\|(B_y-F_y)\xi\|^2,\qquad
d\ge f(g_*)-f(g).
\qquad (2)
```

Expand the squares, using $`\mathbb E_y c_y\|F_y\xi\|^2=f(g_*)+2 f'(g_*)(g-g_*)`$. The inequality uses Cauchy–Schwarz separately at each $y$. Both terms of the identity are nonnegative. Consequently

```math
\begin{aligned}
m&=O(h+\sqrt d) && (p\le p_0),\\[0pt]
hm+m^2&=O(d) && (p\ge p_0).
\end{aligned}\qquad (3)
```

Here $m$ is the squared norm of a vector, so $`m^2`$ uses the fourth power of that norm.

The mean-zero unit-variance label is $`(\ell_0,\ell_1)=(\sqrt{q/p},-\sqrt{p/q})`$. Define a table $\lambda$ by

```math
\lambda_{0y}=\frac{p+(-1)^y q(1-g_*)}{c_y},\qquad
\lambda_{1y}=\frac{q+(-1)^y p(1-g_*)}{c_y}.
```

Its mean is $`u(p)`$ by direct addition. Uniformly over all four pairs,

```math
\big((-1)^{xy}A_x B_y-\lambda_{xy} I\big)\xi
=b\ell_x\ell_y K\xi+O(\sqrt d)
\quad\text{in norm},\qquad b=pq(1/c_0+1/c_1)\asymp1.
\qquad (4)
```

To see this, replace $`B_y\xi`$ by $`F_y\xi`$ using (2). Replace $S$ by $`(1-g_*)I`$ on $\xi$ with the same order of error, since $`F_0^2-I=a(S-(1-g_*)I)/c_0^2`$ and $`B_0`$ commutes with $`F_0`$. The skew coefficient is $`\ell_x\sqrt{pq}(-1)^y/c_y`$. Its part constant in $y$ is $`\ell_x\sqrt{pq}(p/c_0-q/c_1)`$, zero on the interior and $`O(h)`$ on the endpoint side. There $`h\sqrt m=O(\sqrt d)`$ by (3), so this extra term is harmless. This table subtraction compensates for the changing baseline on the interior.

## Achieving both scales

Take $`A_0=Z`$ and $`A_1=(1-g)Z+\sqrt{2g-g^2}\,X`$ on real Pauli axes with a Bell pair. Take $`B_y`$ proportional to $`F_y^{\mathsf T}`$ and normalized to a reflection. This gives deficit $`d=f(g_*)-f(g)`$ and skew $`K=\sqrt m\,ZX`$ with $`m=2g-g^2`$. Use the following choices for the desired active gain $D$ and angle.

| Region | $D$ | $g$ | Active probability |
| --- | --- | --- | --- |
| $`p\le p_0`$ | $\delta$ | $`g_*+\sqrt\delta`$ | $1$ |
| $`p\ge p_0`$ | $`s^2`$ | $s$ | $`\delta/s^2`$ |

In both cases $`m\asymp s`$ and $`d=O(D)`$ by the derivative estimates. The [corrected Bell probe](i20-timing-critical.md#two-charged-messages) prepares

```math
\exp(t\ell_x\ell_y ZX\otimes I)\Phi,\qquad
\Phi=(|00\rangle+|11\rangle)/\sqrt2.
```

Explicitly, Alice sends a real qubit at angle $`t\ell_x/(2\sqrt{pq})`$, Bob maps the two basis states to $\Phi$ and $`(-1)^y(ZX\otimes I)\Phi`$ and sends the first half back. Alice subtracts $r$ times her original angle by local rotation. Both retain their input copies. The active charge summed over the two directions is the entropy of the mean probe, of order $`t^2\log(1/t)`$. Each direction contributes half by purity as in the linked proof.

By (4) the active gain is $`-d+2bt\sqrt m+O(t\sqrt d+t^2)`$. Choose $`t=M D/\sqrt s`$ with a sufficiently large fixed $M$. The error is $`o(D)`$ uniformly as $`s\to0`$ since $`D\le s^2`$. The gain is at least $D$. When inactive use the silent optimum and fixed dummy messages. A shared pure switch with a permanent copy on each side makes the conditional information at each receiver the average of the branch costs. Tracing the sender's copy removes all cross terms and the receiver conditions on its own copy. No external scheduling information is free.

The resulting total charge is of order $`(\delta D/s)\log(\sqrt s/D)`$. With $`D=\delta`$ the log is comparable to $`\log(1/\delta)`$ since $`s\ge\sqrt\delta`$. With $`D=s^2`$ it is comparable to $`\log(1/s)`$. This proves both upper bounds.

## A lower bound that retains the scale inside the logarithm

Use nats and let $C$ denote a protocol's total charge. We may assume $C$ at most a fixed multiple of the matching upper scale. In particular $`C/\delta`$ is uniformly small for sufficiently small $s$. Apply [permanent copies and restoration](i20-timing-critical.md#restoring-biased-inputs) with the actual value of $p$. The argument there uses only purity, the information chain rule and independent input laws. We get the final vector

```math
\Omega=\zeta+\chi,\qquad
\zeta=\sqrt{1-w}\,\phi_A\phi_B\xi,\qquad
\|\chi\|^2=w\le2C,\qquad
\phi=\sqrt p|00\rangle+\sqrt q|11\rangle .
```

Each $\phi$ includes the respective input reference. The residual unit vector $\xi$ and the two parties' answer reflections give $d,m$ as in (2). The full signed answer operator minus the diagonal table $\lambda$ measures gain on both the actual and normalized projected vectors, since their reference distributions coincide. Put $`\phi'=(\mathrm{diag}(\ell_0,\ell_1)\otimes I)\phi`$, $`T=|\phi'\rangle\langle\phi|\otimes K`$ on Alice's side and let $`H_B`$ multiply Bob's reference by $`\ell_y`$. By (4) the centered score operator sends $\zeta$ to $`bH_B T\zeta+O(\sqrt d)`$. Expand as in [the transition bound (7)](i20-timing-critical.md#restoring-biased-inputs). With $`\kappa=\langle\Omega,H_B T\Omega\rangle`$,

```math
\delta+d\le 2b|\kappa|+O(\sqrt{wd}+w),\qquad
|\kappa|\le\sqrt{wm}+O(w).
```

Here $\phi'$ is orthogonal to $\phi$ and the operator norms are uniformly bounded. Absorb the errors by smallness of $`C/\delta`$. In particular $C$ is positive, and

```math
|\kappa|\gtrsim\delta+d,\qquad
m\gtrsim(\delta+d)^2/C,\qquad m/C\gtrsim(\delta/C)^2.
\qquad (5)
```

We show that

```math
C\gtrsim\frac{(\delta+d)^2}{m}\ln(m/C).
\qquad (6)
```

The information between Bob's measured label and Alice including her reference is at most $`2C`$ by [directional flow](i20-timing-critical.md#restoring-biased-inputs). Thin the label by accepting zero with probability $`q/p`$ and one always, independently given the label. Acceptance has probability $`2q`$ bounded away from zero and makes the label fair. The two conditional Alice states are unchanged. By the chain rule the fair experiment costs at most $`2C/(2q)`$ in mutual information.

Apply the success contraction of [the transition qubit test](i20-timing-critical.md#keeping-the-logarithm-with-a-small-response) without trimming. On $\phi$ with residual vector $v$ output $`|0\rangle Kv`$, and on $\phi'$ output $`|1\rangle v`$. Put missing mass into one separate failure symbol and discard the residual work. Let $`z_y`$ denote the upper right entry of the subnormalized success state at label $y$. Thus $`|\kappa|=\sqrt{pq}|z_0-z_1|`$. Flip the fair label and conjugate the qubit by $Z$ together with probability one half, then discard the switch as in [SYNTH's symmetrization](i20-synth-recovery.md#a-qubit-test-of-the-two-directional-informations). This cannot increase information. The two success matrices are now

```math
\begin{pmatrix}A&\pm z\\[0pt]\pm\overline z&B\end{pmatrix},
\qquad z=(z_0-z_1)/2,\qquad A\asymp m,\quad B=O(C).
```

Indeed, under the original weights the square root of the first mass differs from $`\sqrt{(1-w)m}`$ by at most $`\sqrt w`$ and the second mass is at most $w$. The change to fair weights costs a bounded factor. Use (5) to make $`m/C`$ uniformly large.

Write $`P=A+B`$ for success probability. Failure has equal probability on both labels. The [two-state entropy drop](i20-synth-recovery.md#a-qubit-test-of-the-two-directional-informations) on normalizing the successes gives mutual information at least $`P(|z|/P)^2\ln(A/B)`$. Indeed the smaller normalized eigenvalue is at most $`B/P-|z/P|^2`$ by the determinant, and the derivative of binary entropy in nats at $`B/P`$ is $`\ln(A/B)`$. Positivity and (5) exclude $`B=0`$. This proves (6). The conditioning on success retains its probability factor in the price.

On the interior side (3) gives $`(\delta+d)^2/m\gtrsim\delta^2/s`$ by splitting at $`d=\delta`$. From the upper scale and (5),

```math
\ln(m/C)\ge 2\ln(\delta/C)-O(1)
\ge \ln(1/\delta)-2\ln\ln(1/\delta)-O(1).
```

On the endpoint side $`hm+m^2=O(d)`$ implies $`\delta sm\lesssim(\delta+d)^2`$ by $`2\sqrt\delta\,m\le\delta+m^2`$. Here (5) and the upper scale give $`\ln(m/C)\ge 2\ln(1/s)-2\ln\ln(1/s)-O(1)`$. Substitution into (6) proves (1) after converting to bits.

## Verification and scope

The [Lean checks](i20-timing-crossover.lean) verify the two scalar scale inequalities after rescaling the response mass, and the real variance identity underlying the off-diagonal thinning. All three report only propext, Classical.choice and Quot.sound at trust zero. The operator, entropy and uniformity arguments are mathematical derivations.

The [Python controls](i20-timing-crossover.py) evaluate 42 paths with a fixed probe multiplier four, including square-root, logarithmic and constant distances. They use both coherent copies of the switch and compute the two actual full-reference charges from singular values. Each direction agrees with its switch-weighted probe price within absolute tolerance. Tiny charges below this tolerance are checked only in absolute terms. The minimum gain divided by the request in these deliberately loose upper bounds exceeded 5.76. Another 300 complex subnormalized qubit pairs check thinning, sign averaging and the entropy bound in (6).

```sh
p="$PWD/metrics/information-dec20/i20-timing-crossover"
uv run --no-project --python 3.13 --with numpy python -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

These bounds concern a common zero probability in a neighborhood of the transition. They leave unequal input laws and exact constants outside the conclusion. A failure of uniform curvature or a vanishing question probability would require a new estimate. No independent replication or priority claim is included.
