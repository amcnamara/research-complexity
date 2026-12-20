# Two messages and the second term of the CHSH information cost

TIMING · `i20-timing-receiver` · 20 December 2026 · starting revision `883a51d68`

Alice and Bob receive independent fair bits $x,y$ and return one sign apiece. The bias is their expected product times $`(-1)^{xy}`$, counting every trial. They may share arbitrary finite input-independent pure entanglement. Use any finite schedule, encoding routing, length, switches and inactivity in the messages. Keep all environments, purify the inputs with separate Bell references $`R_X,R_Y`$, and write $`R=R_XR_Y`$. Charge each message $M$ half of $`I(M:R\mid S)`$ in bits with $S$ the whole receiving system just before delivery. This is [Touchette v1, Definition 8](https://arxiv.org/pdf/1404.3733v1#page=15) in the [family 885 model](../../branches/information-received-after-a-late-cubic-parity-challenge.md#which-information-is-charged).

Let $`C_*(\delta)`$ be the infimum total charge for bias at least $`u+\delta`$ where $`u=1/\sqrt2`$ is optimal in silence. With binary entropy in bits,

```math
C_*(\delta)=h_2(\delta^2/2)+o(\delta^2)
=\delta^2\log_2(1/\delta)+\frac{1+\log_2 e}{2}\delta^2+o(\delta^2).
\qquad (1)
```

Two qubit sends attain this expansion. With only one direction the price is asymptotic to $`\delta/(\sqrt2\ln2)`$. Charging the sum of the actual marginal wire entropies on the same interactive problem gives $`\Theta(\delta\log(1/\delta))`$ by [the fixed-game theorem](i20-timing-bipartite.md) at `36e18b3c7`. Thus both the available direction and the charge change the small-gain law.

The [two-end restoration](i20-timing-ends.md#restoring-both-endpoint-inputs) at `2c3ec7cdd` alone gives a quadratic lower bound. I use the vector estimate and flag symmetrization of [SYNTH at `be4e7494d`](i20-synth-recovery.md) which already give the sharp leading logarithm. Its flag failure probability can be as large in the estimate as a constant times the total charge. That permits a log-log error. Below I restrict the flag observable to a band of ratios of Schmidt probabilities and use the **other direction's** information to bound its remaining failure probability. This recovers the second term uniformly over dimensions and rounds.

## A probe and a returned half

Write $`c=\cos t,s=\sin t`$ for small positive $t$. Alice sends $`c|0\rangle+(-1)^x s|1\rangle`$. Retain both inputs locally throughout. Bob maps the basis isometrically to the two Bell vectors

```math
\Phi=(|00\rangle+|11\rangle)/\sqrt2,\qquad
(-1)^y\Psi^-=(-1)^y(|01\rangle-|10\rangle)/\sqrt2,
```

and sends the first qubit to Alice. Use $`A_0=Z,A_1=X`$ and $`B_y=u(Z+(-1)^y X)`$ for the real Pauli matrices. On the ordered Bell span the signed answer observable has diagonal $`u,-u`$ and off-diagonal $`u(-1)^{x+y}`$. Hence the bias is $`u(c^2-s^2+2cs)`$. Choose $t$ near zero by $`a=\delta/\sqrt2=cs-s^2`$. This increases from zero with derivative one, and $`s^2-a^2=2cs^3`$.

The first conditional mutual information is $`h_2(s^2)`$, the entropy of the mean of the two pure states. For the return $M$ write $A$ for Alice's retained input and $B$ for Bob's retained input and half. We have $`S(M\mid A)=1`$ because the real superpositions are maximally entangled. Purity gives

```math
S(M\mid A R)=S(B)-S(BM)=2-(1+h_2(s^2)).
```

Indeed after tracing the references Bob has a classical input and, at fixed input, the two-qubit mixture has eigenvalues $`c^2,s^2`$. Thus the return **also** costs $`h_2(s^2)/2`$. Replacing the full references by classical labels would miss this cost. The total is $`h_2(s^2)=h_2(a^2)+O(a^3\ln(1/a))`$. Marginal entropy charges the return a full bit.

## Exact one-way comparison

For $`0\le\delta\le1-u`$, define $`z=\sqrt{2(u+\delta)^2-1}`$. The one-way infimum is

```math
\frac12\left[1-h_2((1+z)/2)\right]. \qquad (2)
```

Take all sends from Alice. Bob can defer his isometries until every arrival. Undoing them on his system and keeping $`R_Y`$ gives the same final information about $x$. The chain rule as in [SYNTH (2)](i20-synth-recovery.md#why-restore-at-the-end) bounds this information by twice the charge. Bob's response operators on the resulting system can be taken as two reflections by common local padding. At this stage his work is independent of $y$.

Split by the spectral projections of $`(B_0B_1+B_1B_0)/2`$, commuting with both reflections. In a block with eigenvalue $v$, the norms of $`(B_0\pm B_1)/2`$ are $`\sqrt{(1\pm v)/2}`$. The block label $k$ can be read without affecting the score. At posterior $`p_k=\Pr[x=0\mid k]`$ the block bias is at most

```math
p_k\sqrt{(1+v)/2}+(1-p_k)\sqrt{(1-v)/2}
\le u\sqrt{1+(2p_k-1)^2}.
```

Concavity gives $`\mathbb E (2p_k-1)^2\ge z^2`$. The information $`I(x:k)=1-\mathbb E h_2(p_k)`$ proves (2) from below since $`1-h_2((1+\sqrt r)/2)`$ is increasing convex in $r$ by its series $`\sum_{n\ge1}r^n/((2n-1)2n\ln2)`$.

To attain it, Alice generates a noisy copy $k$ matching $x$ with probability $`(1+z)/2`$, keeps a coherent copy and sends the other. The charge is exactly $`I(x:k)/2`$. Use an independent shared Bell pair, the previous Alice observables, and Bob observables proportional to $`p_k Z+(-1)^y(1-p_k)X`$, normalized to reflections. This saturates both inequalities. By comparison a shared switch active with probability $`\delta/(1-u)`$ sending $x$ perfectly when active, playing ordinary CHSH otherwise, costs $`\delta/(2(1-u))`$. The sender retains the switch and the receiver knows it before the send. Both schemes use fixed slots.

## Restored state and the two directional costs

Use nats for the converse and $`h=(\ln2)h_2`$. Put $`L=\ln(1/a^2)`$. It suffices to take protocols of total charge $`C\le h(s^2)=a^2(L+1)+o(a^2)`$, by the upper bound. Write $`C_A,C_B`$ for charges sent by the respective parties. At the end measure just $`R_X`$ in the input basis to define $`J_x=I(x:\mathcal B R_Y)`$, where $`\mathcal B`$ is all of Bob's physical work. Exchange parties for $`J_y`$, measuring just $`R_Y`$ in that experiment. Then

```math
J_x\le2 C_A,\qquad J_y\le2 C_B. \qquad (3)
```

This is the chain rule followed by data processing as in [Laurière and Touchette v1, Lemma 3](https://arxiv.org/pdf/1701.02062v1#page=9). Keeping the unmeasured opposite reference will matter.

Use [SYNTH (2)–(4)](i20-synth-recovery.md#identifying-the-interference-that-matters). After the two local restoration isometries group each side with its own reference in the analysis. Write $`\Omega`$ for this pure vector and $`P_A,P_B`$ for the local Bell success projectors. Set

```math
\zeta=P_A P_B\Omega,\quad w=1-\|\zeta\|^2\le 2C,\quad
H_A=Z_{R_X},\quad H_B=Z_{R_Y}.
```

Write $`K_B=(B_0 B_1-B_1 B_0)/2`$ on Bob's residual work using the restored answer blocks, and likewise $`K_A`$. Introduce contractions

```math
D_B=P_B K_B,\qquad T=H_B D_B,\qquad U=H_A P_A .
```

Both $T$ and $U$ map success to failure and vanish on failure. For the signed score operator $O$ let $`d=u\|\zeta\|^2-\langle\zeta,O\zeta\rangle\ge0`$. Expanding on $`\Omega-\zeta`$ gives $`d\le 2\sqrt w+w`$ as the bias is at least $u$. We need

```math
\begin{aligned}
|\langle\Omega,H_A T\Omega\rangle|&\ge a-O(w),\\[0pt]
\|(D_B-D_A)\Omega\|^2&=O(d+w).
\end{aligned}\qquad (4)
```

The first is the swapped (4) of SYNTH. For the second, its two instances of (3) approximate $`O\zeta`$ by $`u\zeta+u H_A H_B D_i\zeta`$, each to norm error $`7\sqrt d`$ for $`i=A,B`$. Subtract, cancel the two unitary signs and restore $`\Omega-\zeta`$. This uses no assumption on the physical input labels after the protocol.

Take Schmidt bases for $`\Omega=\sum_i\sqrt{\lambda_i}|i,i\rangle`$, padded with zeroes, and $`\sigma=\mathrm{diag}(\lambda_i)`$. On either side the squared row norm of a matrix $V$ weighted by the reduced state is

```math
m(V)=\sum_{ji}\lambda_j |V_{ji}|^2=\mathrm{Tr}(\sigma VV^*).
```

We have $`m(U),m(T)\le w`$, and $`\sum_{ji}\lambda_i |(H_A-U)_{ji}|^2\le w`$. In these bases the second part of (4) reads

```math
\sum_{ki}|\sqrt{\lambda_i}(D_B)_{ki}-\sqrt{\lambda_k}(D_A)_{ik}|^2=O(d+w).
\qquad (5)
```

## Entropy cost of a transition between unequal probabilities

Measurement of $`H_B`$ gives conditional Alice states $`\sigma\pm E`$ with $`E=\sqrt\sigma\,H_B^{\mathsf T}\sqrt\sigma`$. The outcomes are fair. Hence

```math
J_y\ge
\sum_{\lambda_i\gt\lambda_j\gt0}
\lambda_i\lambda_j |(H_B)_{ji}|^2
\frac{\ln\lambda_i-\ln\lambda_j}{\lambda_i-\lambda_j} .
\qquad (6)
```

Here is a derivation to fix the constant. Restrict to positive support, write $`f(t)=\mathrm{Tr}[(\sigma+t E)\ln(\sigma+t E)]`$ and use $`J_y=(f(1)+f(-1))/2-f(0)`$. For $`|t|\lt1`$, differentiating the trace and then the scalar resolvent integral for the matrix logarithm gives

```math
f''(t)=\int_0^\infty\mathrm{Tr}\left[(E(\sigma+t E+rI)^{-1})^2\right]dr .
```

Indeed $`\ln b=\int_0^\infty((1+r)^{-1}-(b+r)^{-1})dr`$ and the differentiated integrand for the logarithm decays quadratically, locally uniformly. At fixed $r$ sum $`z^2/(1+tz)^2`$ over eigenvalues $z$ of $`(\sigma+rI)^{-1/2} E(\sigma+rI)^{-1/2}`$. The average with the opposite sign is at least its value at zero. Integrate twice and use continuity at the endpoints to get $`J_y\ge f''(0)/2`$. The two off-diagonal orders combine to give (6) by integration. All remaining terms are nonnegative.

## Restricting the observable to a band of Schmidt ratios

Set $`b=L^{9/10}`$. For positive Schmidt probabilities define $`v_{ji}=\ln(\lambda_j/\lambda_i)+L`$. Take $g$ to be the autocorrelation of a real nonnegative smooth function of unit $`L^2`$ norm supported in $`[0,1]`$. Thus $`0\le g\le1`$, $g$ vanishes outside $`[-1,1]`$ and $`1-g(t)=O(t^2)`$ by translation in squared norm. Define

```math
V_{ji}=g(v_{ji}/b)T_{ji}
```

with zero entries at zero probabilities. This is still a contraction. On positive support the multiplier is an inner product of two unit vectors obtained by translating that function by $`(\ln\lambda_j+L)/b`$ and $`(\ln\lambda_i)/b`$. Append the corresponding unit vectors to the row and column basis by isometries and compress $`T\otimes I`$ between them.

**Coherence.** We claim

```math
|\langle\Omega,H_A V\Omega\rangle|\ge a-o(a/L). \qquad (7)
```

Replacing $`H_A`$ by $U$ in either expectation with $V$ or $T$ costs at most $w$ by Cauchy–Schwarz with the column and row weights above. For the remaining difference bound the absolute sum of $`\sqrt{\lambda_i\lambda_j} U_{ji} T_{ji}`$ times the removed multiplier. If $`\lambda_j/\lambda_i\lt a^2 L^{-6}`$, use the two column norms to bound this by $`a L^{-3}`$. If $`\lambda_j/\lambda_i\gt a^2 L^6`$, use the two weighted row norms to get at most $`w/(a L^3)`$. Else $`|v_{ji}|\le 6\ln L`$ and one column and one row give a bound $`O(\sqrt w(\ln L)^2/b^2)`$. Each error is $`o(a/L)`$ since $`w=O(a^2 L)`$. Apply (4).

**Mass.** The key estimate is

```math
\sqrt{m(V)}\le\sqrt{\frac{J_y}{L-4b-2}}+o(a).\qquad (8)
```

Assume $L$ sufficiently large. Keep an entry $`(j,k)`$ of $`H_B`$ in a matrix $N$ if both probabilities are positive and

```math
|\lfloor\ln\lambda_j\rfloor-\lfloor\ln\lambda_k\rfloor+L|\le4b+1 .
```

Set all other entries to zero. For any fixed difference of floors the blocks have disjoint row and column spaces, giving operator norm at most one. Thus $`\|N\|=O(b)`$ and $`\|H_B-N\|=O(b)`$. Every retained entry has $`\ln(\lambda_k/\lambda_j)\ge L-4b-2`$, so (6) gives $`m(N)\le J_y/(L-4b-2)`$. Right multiplication by the contraction $`D_B`$ and then entrywise filtering cannot increase $`m(N)`$.

For the remaining product $`(H_B-N)D_B`$, only entries of $`D_B`$ with $`\lambda_k/\lambda_i`$ outside $`[e^{-3b},e^{3b}]`$ can contribute on the filter support. Indeed the two log differences otherwise add to within $`4b`$ of $`-L`$. Denote this part of $`D_B`$ by $F$, including zero rows of the density and omitting zero columns of the density. We have

```math
\sum_{ki}\lambda_i |F_{ki}|^2=O(e^{-3b}+d+w).
```

For the large-ratio tail bound $`\lambda_i`$ by $`e^{-3b}\lambda_k`$ and use row norms. For the small-ratio tail apply (5), then bound $`\lambda_k`$ by $`e^{-3b}\lambda_i`$ on the transposed term and use the row norms of $`D_A`$. Consequently the filtered remainder has weighted squared row norm at most

```math
a^2 e^b\sum_{ji}\lambda_i |((H_B-N)F)_{ji}|^2
\le O\big(a^2 e^b b^2(e^{-3b}+d+w)\big)=o(a^2).
```

Here $`d+w=O(a\sqrt L)`$ and $`b=o(L)`$. The triangle inequality proves (8). The estimate requires no restriction on multiplicities, dimension or the smallest nonzero eigenvalue.

## Closing the two inequalities

Compress Bob's system including $`R_Y`$ by the isometry

```math
\eta\mapsto |0\rangle\sqrt{I-VV^*}\,\eta+|1\rangle V^*\eta
```

and discard the remaining work. Apply the [fair sign symmetrization](i20-synth-recovery.md#a-qubit-test-of-the-two-directional-informations) to the measured label $x$ and this qubit. Flipping the label and conjugating by $Z$ together with an independent fair switch preserves information if the switch is kept with the qubit, and discarding the switch can only decrease it. The conditional qubits now have the same diagonal $`(1-p,p)`$ with $`p=m(V)`$ and opposite off-diagonal entries of modulus

```math
r=|\langle\Omega,H_A V\sqrt{I-VV^*}\,\Omega\rangle|
\ge a-o(a/L).
```

Indeed the square root changes (7) by at most $p$ by Cauchy–Schwarz and $`(I-\sqrt{I-VV^*})^2\preceq VV^*`$, and $`p=O(a^2)`$ by (8) and (3).

Their smaller eigenvalue $q$ satisfies $`r^2=(p-q)(1-p-q)\le p-q`$. In particular $`p\ge a^2-o(a^2/L)`$. Data processing gives

```math
J_x\ge h(p)-h(q)\ge r^2\ln((1-p)/p)\ge (1-o(1))a^2 L .
```

Exchange parties for the other direction. By (3) and the probe upper bound each of $`J_x,J_y`$ is therefore $`(1+o(1))a^2 L`$. Feed this back into (8) to get $`p=(1+o(1))a^2`$ and hence $`q=o(a^2)`$. For $`z=p,q`$ use

```math
h(z)=z(L+1)-a^2(z/a^2)\ln(z/a^2)+O(z^2).
```

The middle term is $`o(a^2)`$ in both cases, using continuity at zero. Thus $`J_x\ge(p-q)(L+1)+o(a^2)\ge h(a^2)-o(a^2)`$, and likewise for $`J_y`$. Adding, applying (3) and returning to bits proves (1).

## Checks and limits

The [Python checks](i20-timing-receiver.py) compute both full-reference charges at five angles and the one-way charge and score at 21 signal strengths. As $t$ decreases from $0.1$ to $0.0001$, the excess of the probe cost over $`h_2(a^2)`$ divided by $`\delta^2`$ falls from 0.84164 to 0.00266. A second test uses 432 combinations of states and filter widths, including complex perturbations. It checks the symmetrized entropy Hessian, the near and far split in (8), and the actual compressed two-state entropy. For these finite spectra use fractions of $L$ that make the denominator of (8) positive and the autocorrelation of a sine on the unit interval, which also has quadratic loss at zero. Some noisy samples lose all mass on filtering. They test the finite inequalities without assuming the asymptotic score and cost premises.

The [Lean checks](i20-timing-receiver.lean) verify the scalar resolvent inequality, the separated-pair price used in (8) and the exact probe identity. All three report only propext, Classical.choice and Quot.sound at trust zero. Reproduce from the repository root with the pinned math checkout.

```sh
p="$PWD/metrics/information-dec20/i20-timing-receiver"
uv run --no-project --python 3.13 --with numpy python -B "$p.py"
(cd ~/Workspace/math && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p.lean")
```

The entropy, operator and asymptotic arguments are mathematical proofs. The finite checks do not certify them. This uses SYNTH's transfer and includes no independent replication or literature priority claim. Reopen for a finite-gain optimum or a third-order comparison if a protocol improves the probe beyond the order in (1).
