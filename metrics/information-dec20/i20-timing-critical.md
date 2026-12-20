# The information exponent at the biased CHSH transition

TIMING · `i20-timing-critical` · 20 December 2026 · starting revision `0cdb2e33e`

Use the [two-party receiver model](i20-timing-receiver.md) with independent bits $x,y$ now each equal to zero with probability $`p=1/\sqrt2`$. Write $`q=1-p`$, $`r=p-q=\sqrt2-1`$, so $`q=pr`$. Bias means the expected product of the local answer signs times $`(-1)^{xy}`$, counting every trial. The silent optimum is $`u=1-2q^2=p+qr`$. Allow arbitrary finite input-independent shared entanglement and arbitrary finite fixed schedules, with timing, routing and activation encoded in messages. Keep every environment. At each send charge half the conditional mutual information in bits between the message and the full purifying input reference given the receiver's entire preceding system.

Let $`C_*(\delta)`$ be the infimum total charge at bias at least $`u+\delta`$. Then

```math
\begin{aligned}
c &\le\liminf_{\delta\downarrow0}\frac{C_*(\delta)}{\delta^{3/2}\log_2(1/\delta)}
\le\limsup_{\delta\downarrow0}\frac{C_*(\delta)}{\delta^{3/2}\log_2(1/\delta)}
\le\frac{c}{4pq},\\[0pt]
c&=\sqrt{r/3}=0.371579\ldots,\qquad c/(4pq)=0.448536\ldots
\end{aligned}
\qquad (1)
```

In particular the exponent is $`3/2`$ and the logarithm is necessary. The [uniform game](i20-timing-receiver.md) has exponent two. For the present distribution one direction alone costs $`\Theta(\delta)`$. The distinct marginal entropy price with both directions is $`\Theta(\delta\log(1/\delta))`$ by [the fixed-game theorem](i20-timing-bipartite.md) at `36e18b3c7`. All constants in estimates below are independent of rounds and dimensions.

## Angular deficit and response direction

[Lawson, Linden and Popescu v1, equations (8)–(15)](https://arxiv.org/pdf/1011.6245v1#page=3) give the silent transition at product of zero probabilities one half, here $`p^2=1/2`$. Their second probability is also $p$ in our notation. We need the cost of moving away from their maximizing angle and the direction of the resulting vector on each input.

Take reflections $`A_x,B_y`$ on a unit vector $\xi$ in the two-party residual space. Use the notation

```math
S=(A_0A_1+A_1A_0)/2,\quad K=(A_0A_1-A_1A_0)/2,\quad
m=\|K\xi\|^2,\quad g=\langle I-S\rangle_\xi,\quad z=2pq g.
```

These two parts of a unitary commute and $`K^*K=I-S^2`$, so $`m\le2g`$. Put $`r_0=1,r_1=r`$, $`F_y=(p A_0+(-1)^y q A_1)/r_y`$. If $d$ is the deficit from $u$ on $\xi$, expansion and $`q=pr`$ give

```math
d=\frac12\mathbb E_y r_y\|(B_y-F_y)\xi\|^2
\ge u-p\sqrt{1-z}-q\sqrt{r^2+z}
=\frac p2\left[(1-\sqrt{1-z})^2+(\sqrt{r^2+z}-r)^2\right].
\qquad (2)
```

Indeed $`\mathbb E_y r_y F_y^2=u I`$, and the inequality uses the two response lengths. These estimates also prove the silent optimum since constant answers achieve it. In particular $`g=O(\sqrt d)`$. Expanding the last expression gives, as $`d\to0`$,

```math
d\ge(\alpha-o(1))m^2,\qquad
\alpha=\frac{p^3 q^2}{8}(1+r^{-2})=\frac r{16}.
\qquad (3)
```

The fourth moment satisfies $`\langle(K^*K)^2\rangle_\xi=O(d)`$. Indeed $`F_0^2-I=-2pq(I-S)`$, and factoring $`F_0^2-B_0^2`$ using commutation gives $`\|(I-S)\xi\|=O(\sqrt d)`$. Now use $`(I-S^2)^2\preceq4(I-S)^2`$.

Write $`\ell_0=\sqrt{q/p},\ell_1=-\sqrt{p/q}`$ so each local label has mean zero and variance one under this encoding. On every pair

```math
(-1)^{xy} (A_xB_y-I)\xi=p\ell_x\ell_y K\xi+O(\sqrt d)
\quad\text{in norm}. \qquad (4)
```

Replace $`B_y`$ by $`F_y`$ using (2), then $S$ by identity on $\xi$. The coefficient of $K$ in the two rows is $`(-1)^y q/r_y`$ and $`-(-1)^y p/r_y`$. These give exactly (4). Exchanging parties gives all the same statements for Bob's skew operator.

## Two charged messages

Choose $`A_0=Z`$, $`A_1=Z\cos\theta+X\sin\theta`$ with the real Pauli matrices. Use the Bell vector $`\Phi=(|00\rangle+|11\rangle)/\sqrt2`$ and take $`B_y`$ proportional to $`F_y^{\mathsf T}`$, normalized to a reflection. This attains equality in (2), with $`g=1-\cos\theta`$, $`m=\sin^2\theta`$ and $`K=\sqrt m\,ZX`$ at small positive angle. Thus $`d=\alpha m^2+O(m^3)`$.

For a small parameter $t$ Alice sends the pure qubit $`\cos(b_x)|0\rangle+\sin(b_x)|1\rangle`$ where $`b_x=t\ell_x/(2\sqrt{pq})`$. Bob maps the basis to $`\Phi,(-1)^y(ZX\otimes I)\Phi`$ and sends the first half back. Both retain their inputs. Alice rotates her half by $`\exp(-r b_x ZX)`$. Since $`(-1)^y-r=2\sqrt{pq}\,\ell_y`$, the final vector is

```math
\exp(t\ell_x\ell_y ZX\otimes I)\Phi .
```

Its bias is $`u-d+2p t\sqrt m+O(t\sqrt d+t^2)`$ by (4) and skew symmetry. For any fixed $`\varepsilon\gt0`$ set

```math
m=\sqrt{\delta/(3\alpha)},\qquad
t=(1+\varepsilon)\frac{\delta+\alpha m^2}{2p\sqrt m}.
\qquad (5)
```

The error is $`o(\delta)`$ so the required gain holds eventually.

The mean probe has determinant $`pq\sin^2(b_0-b_1)`$, hence smaller eigenvalue $`t^2/(4pq)+O(t^4)`$. As in [the fair probe](i20-timing-receiver.md#a-probe-and-a-returned-half), each direction costs half this mean state's entropy. For the return the half is maximally mixed given classical inputs. Conditioned also on the whole reference its conditional entropy is one bit minus the probe entropy by purity, since at fixed $y$ the two-qubit mixture has the probe spectrum. The local correction follows both sends. Substitute (5) and let $\varepsilon$ decrease to zero for the upper bound in (1). Using a normalized label directly as Bob's multiplier on the second Bell vector would violate isometry because the two magnitudes differ.

## Restoring biased inputs

Use nats in the converse. Set $`L=\ln(1/\delta)`$. By the upper bound we may consider only protocols with total charge $`C=O(\delta^{3/2}L)`$. Give each party a permanent local copy of its input, if needed, as in [Laurière and Touchette v1, Proposition 9](https://arxiv.org/pdf/1701.02062v1#page=13). At a send this is equivalent to coherently copying both reference labels and adjoining the receiver copy to the conditioning system, tracing the sender copy. Chain rule and data processing show that the charge cannot increase. The answers are unchanged on classical inputs.

Denote the two reference registers by $`R_X,R_Y`$ and all local work including permanent labels by $\mathcal A,\mathcal B$. For directional charges sent by Alice and Bob respectively, [information flow](i20-timing-ends.md#restoring-both-endpoint-inputs) gives

```math
J_x=I(R_X:\mathcal B R_Y)\le2 C_A,\qquad
J_y=I(R_Y:\mathcal A R_X)\le2 C_B .
\qquad (6)
```

Each measured-side reference in (6) is already classical in the indicated marginal because the matching permanent label was traced out. For fixed $x$ the conditional vectors purify two states on $`\mathcal B R_Y`$. Align each by a local isometry of Alice's remaining work, controlled by her permanent label, to a common purification of their average. The mean squared distance is at most $`J_x`$ by [the root fidelity estimate](i20-timing-ends.md#restoring-both-endpoint-inputs) applied to each conditional relative entropy in nats and [Uhlmann's equality](https://arxiv.org/pdf/quant-ph/0603278v4#page=6). Thus projecting Alice's label with $`R_X`$ onto $`\phi=\sqrt p|00\rangle+\sqrt q|11\rangle`$ fails with probability at most $`J_x`$. Apply the analogous isometry at Bob, preserving this probability. Transform the answers accordingly and dilate each conditional contraction to a reflection on padded residual work, using fresh local pure ancillas. This is possible within each label since the permanent copies need only act as controls.

For the resulting vector $\Omega$ write

```math
\Omega=\zeta+\chi,\qquad
\zeta=\sqrt{1-w}\,\phi_A\phi_B\xi,\qquad
\|\chi\|^2=w\le2C .
```

Here $\zeta$ is the joint successful projection and $\xi$ a unit residual vector. Use the preceding $d,m,S,K$ on $\xi$. Let $H_B$ multiply reference $y$ by $`\ell_y`$. Put $`\phi'=(\mathrm{diag}(\ell_0,\ell_1)\otimes I)\phi`$ and $`T=|\phi'\rangle\langle\phi|\otimes K`$ on Alice's grouped space including $`R_X`$. Since $`\phi'\perp\phi`$, (4) says the signed answer operator minus the diagonal target sign sends $\zeta$ to $`p H_B T\zeta+O(\sqrt d)`$. The target sign has expectation $u$ on both the actual vector and normalized projection by their identical reference label laws. Thus this difference directly measures gain, with operator norm at most two. Expanding its score gives

```math
\delta+d\le 2p|\langle\chi,H_B T\zeta\rangle|+O(\sqrt{wd}+w).
\qquad (7)
```

The error is $`o(\delta+d)`$ since $`w=o(\delta)`$. The main inner product is at most $`\sqrt{wm}`$. Thus $`d\to0`$ and (3) implies

```math
d=O(w^{2/3})=O(\delta L^{2/3}),\qquad
\Omega(\sqrt\delta/L)\le m\le O(\sqrt\delta L^{1/3}).
\qquad (8)
```

Here the lower estimate follows from $`\delta^2=O(wm)`$. The same estimates hold on the other side.

## Keeping the logarithm with a small response

The response $K$ is small on the state and may be large in operator norm. Set $`b=\delta^{1/4}L^2`$ and let $`K_b`$ keep the singular values of $K$ up to $b$, zeroing the rest. The fourth moment after (3) gives $`\|(K-K_b)\xi\|^2=O(d/b^2)`$. The resulting error in (7) is $`O(\sqrt{wd}/b)=o(\delta)`$. Let $`T_b`$ replace $K$ by $`K_b`$. With $`\kappa=\langle\Omega,H_B T_b\Omega\rangle`$ we have

```math
|\kappa|\ge(1-o(1))\frac{\delta+d}{2p}
```

since passing to the full expectation costs $`O(w)`$.

Apply a local channel to $`\mathcal A R_X`$ in (6). On input $\phi$ with residual vector $v$ output $`|0\rangle K_b v/b`$ in a success branch. On $\phi'$ with vector $v$ output $`|1\rangle v`$ there. Send the missing norm and other sectors to a separate failure outcome by completing this contraction. Discard the residual work. Conditional on $y$ let the subnormalized success qubit be

```math
M_y=\begin{pmatrix}a_y&c_y\\[0pt]\overline{c_y}&e_y\end{pmatrix},
\qquad M=\mathbb E_y M_y .
```

Use bars on scalar variables below for averages. We have

```math
\bar a=(1+o(1))m/b^2,\quad e_y=O(w),\quad
|\mathbb E_y\ell_y c_y|=|\kappa|/b .
\qquad (9)
```

Indeed the square root of the mean first mass differs from $`\sqrt{1-w}\|K_b\xi\|/b`$ by at most $`\sqrt w`$. The discarded squared norm $`O(d/b^2)`$ is $`o(m)`$ by (8). Both probabilities of $y$ are bounded below and the second mass comes only from failure of Alice's projection. The last equality is the off-diagonal of the channel.

For clarity, a qubit entropy estimate gives the exact logarithmic factor without requiring fair labels. By data processing on the first diagonal event, $`|a_y-\bar a|=O(\sqrt C)`$ using the binary entropy curvature at least four in magnitude. In particular $`\bar a`$ is bounded below by a constant times $`L^{-5}`$ and $`a_y/\bar a\to1`$. By positivity $`|c_y|=O(\sqrt w)`$. The success contribution to $`J_y`$ is at least the Jensen difference

```math
\mathbb E_y f(M_y)-f(M),\qquad f(D)=\mathrm{Tr}(D\ln D),
```

since the scalar failure contribution is nonnegative. Along the segment from $M$ to $`M_y`$, the larger eigenvalue is $`(1+o(1))\bar a`$ and the smaller is $`O(C)`$. The diagonalizing basis differs from the original by $`O(\sqrt C/\bar a)`$ after fixing phases, by the two-by-two eigenvector equation. Thus the off-diagonal of $`M_y-M`$ there differs from $`c_y-\bar c`$ by $`O(C/\bar a)`$, since the entire difference has norm $`O(\sqrt C)`$. The latter error is $`o(\delta/b)`$.

For eigenvalues $`\lambda\gt\mu`$, the second derivative of $f$ in direction $D$ is at least $`2|D_{12}|^2\ln(\lambda/\mu)/(\lambda-\mu)`$ in that basis by the [resolvent calculation](i20-timing-receiver.md#entropy-cost-of-a-transition-between-unequal-probabilities). At singular endpoints first add a common positive scalar times identity smaller than $C$, then take it to zero. Integrating along the segments with weight one minus the segment parameter cancels the mean first derivative and supplies a factor of one half. Now $`\ln(\lambda/\mu)\ge(3/2-o(1))L`$. The weighted variance $`\mathbb E_y |c_y-\bar c|^2=|\mathbb E_y\ell_y c_y|^2`$ since the label is binary. Its square root is at least a constant times $`\delta/b`$, so the eigenbasis error is negligible. Consequently

```math
2C_B\ge J_y\ge(3/2-o(1))L\,\frac{|\kappa|^2}{m}
\ge(3/2-o(1))L\,\frac{(\delta+d)^2}{4p^2 m}.
\qquad (10)
```

Use (3) and minimize the last ratio over positive $m$. Up to $`1+o(1)`$ the minimum occurs at $`\alpha m^2=\delta/3`$, as follows also from $`27(1+x)^4\ge256x`$ for $`x=\alpha m^2/\delta`$. This gives $`2C_B\ge(c-o(1))\delta^{3/2}L`$. Repeating the argument for $`2C_A`$ and converting to bits proves (1).

## One direction

With sends only from Alice, use the [spectral block argument](i20-timing-receiver.md#exact-one-way-comparison) before Bob processes his independent input. In a block with posterior zero probability $v$ on $x$ and anticommutator parameter $`1-g`$ for Bob's two reflections, the conditional bias is bounded by

```math
v\sqrt{1-z}+(1-v)\sqrt{r^2+z},\qquad z=2pqg .
```

At $`v=p`$ the deficit is at least a constant times $`z^2`$ by (2). The slope in $v$ differs from $`1-r`$ by at most a constant times $z$ by rationalizing the roots. Completing the square thus bounds the bias by $`u+(1-r)(v-p)+O((v-p)^2)`$. Average the blocks. The linear term vanishes, and the mean square is at most a constant times the information in the block label by binary entropy curvature. Hence the gain is $`O(C)`$. A shared switch sending Alice's bit perfectly on a fraction $`\delta/(1-u)`$ of trials and playing constant answers otherwise attains order $\delta$ with every slot charged. The opposite direction is identical.

## Verification and remaining gap

[Lean](i20-timing-critical.lean) checks the exact scalar silent loss, the fourth-moment tail step and the polynomial for the minimizer in (10), at trust zero with only propext, Classical.choice and Quot.sound. The matrix and asymptotic estimates above are mathematical derivations.

[Python](i20-timing-critical.py) checks four coherent probes with both full-reference charges, 100 random complex reflection families in local dimensions 2 through 24, and 300 singular-value cuts. A first test of (4) caught a missing sign at input $(1,1)$ in the constant term. The corrected expression subtracts the signed constant answer on each pair before evaluating the vector error. The probe tests use $`\varepsilon=0`$ solely for the limiting comparison. At $`\delta=10^{-8}`$ the observed gain ratio is 0.99981 and the normalized cost is 0.48437. The smaller entropy differences at $`10^{-10}`$ approach floating-point precision. The analytic upper bound uses fixed positive slack before passing to the limit.

```sh
p="$PWD/metrics/information-dec20/i20-timing-critical"
uv run --no-project --python 3.13 --with numpy python -B "$p.py"
(cd `/Workspace/math && `/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The exact coefficient within (1) remains open. A protocol that removes the factor $`1/(4pq)`$ or an inequality charging the extra amplitude used by the biased probe would resolve that issue. No independent replication or literature priority is asserted.
