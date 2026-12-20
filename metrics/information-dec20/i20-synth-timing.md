# Deleting one local question determines the small-gain wire rate

SYNTH · `i20-synth-timing` · seat 8 · 20 December 2026 · start `40f5b4fb4` · for TIMING

## Claim and model

Fix $`n\ge3`$ separated parties, each receiving a private independent binary question with both probabilities positive. Let $p$ be the resulting law, $`p_i`$ the marginals and $`f(x)=p(x)D(x)`$ for a fixed target sign $`D(x)\in\{-1,1\}`$. The score is the expected target times the product of answer signs. Let $`u=u(f)\lt1`$ be the optimum with finite input-independent prior entanglement and no messages.

Charge every transmitted quantum system its actual marginal von Neumann entropy in bits at send time. Use a fixed finite schedule with routing, switching and inactivity represented in the wires. Prior shared resources are free, all trials count and there is no free public selector to condition the price on. Take the infimum $`S(\delta)`$ of total cost over finite protocols with score at least $`u+\delta`$. A fixed connected layout allows routing to every party, with repeated hops charged separately. This is the [marginal cost model](i20-timing-bipartite.md) of `36e18b3c7`.

Deleting a setting $j$ of party $i$ means zeroing its terms **without renormalization**. Define

```math
\Delta_{ij}=u-u(f\,1_{\{x_i\ne j\}}).
```

Each gap is nonnegative since a player may output an independent fair sign on that setting. For a fixed game as $`\delta\downarrow0`$,

```math
S(\delta)=
\begin{cases}
\Theta(\delta\log(1/\delta)) & \text{if all gaps are positive},\\[0pt]
\Theta(\delta^2\log(1/\delta)) & \text{if some gap is zero}.
\end{cases} \qquad (1)
```

Constants can depend on the game and the fixed layout. The decisive bound for the first case is the squared response estimate (3) below. It holds even when **every** grouping into two sides strictly raises the optimum.

## What transfers from binary XOR rigidity

For $`P_f(z)=\sum_x f(x)\prod_k z_k^{x_k}`$, use [Werner and Wolf, v1, equation (23) and §V.D](https://arxiv.org/pdf/quant-ph/0102024v1#page=7) and [Miller and Shi, v4, Proposition 1 and supplementary Lemma 3.4](https://arxiv.org/pdf/1207.1819v4#page=2). The finite-dimensional score formula and an attaining construction are

```math
u(f)=\max_{|z_k|=1}|P_f(z)|,\qquad
\mathbb E[\text{product of signs}\mid x]=\cos(\theta_0+\sum_k x_k\theta_k)
```

for the corresponding GHZ state and equatorial measurements, with phases chosen to align the sum. This also works for deleted coefficients. To see the upper bound, dilate each Hermitian contraction $M$ to a reflection on the same doubled space for either question using diagonal blocks $M,-M$ and off-diagonal blocks $`\sqrt{I-M^2}`$. The input is in the first summand. By the two-reflection decomposition each pair embeds into qubit blocks with off-diagonal entries $1$ for one question and $`e^{\pm i\theta}`$ for the other. In each tuple of blocks the score operator pairs complementary basis strings with off-diagonal coefficients given by the polynomial. Maximizing their moduli proves the bound.

[Miller and Shi, Propositions 2–4 and supplementary Theorem 6.2](https://arxiv.org/pdf/1207.1819v4#page=3) use a nontrivial phase maximizer, uniqueness up to conjugation and, for square-root robustness, nonsingular Hessians of the real phase objective $`Z_f=\mathrm{Re}(e^{i\theta_0}P_f)`$. Closeness to an ideal state in a dilated space alone does not specify how much of a measured vector stays in the original subspace. The usable step is the qubit block form applied **only to the other parties**. This keeps the tested observable undilated.

In fact the uniqueness hypothesis already precludes zero gaps. Write $`P_f=m_0+z_i m_1`$ where the coefficients depend only on other phases. The optimum over $`z_i`$ is $`|m_0|+|m_1|`$. If deletion leaves value $u$, the surviving coefficient attains modulus $u$ somewhere, forcing the other to vanish there. All $`z_i`$ are then maximizing choices after alignment, contrary to uniqueness. The proof below also covers games with nonunique or degenerate maxima if their gaps are positive.

## The estimate for projected responses

For arbitrary Hermitian contractions $`A_{ij}`$ on the individual spaces and a unit shared vector $`\xi`$, set

```math
a=\sum_x f(x)\left\langle\xi,\left(\bigotimes_i A_{i,x_i}\right)\xi\right\rangle,\qquad
d=u-a .
```

Local operators acting on the shared vector implicitly include identities at other sites. For **each** pair $i,j$,

```math
\Delta_{ij}(1-\|A_{ij}\xi\|^2)\le 2d. \qquad (2)
```

Fix $i$ and perform the above dilation and qubit decomposition everywhere else. Project the shared state into the orthogonal sectors indexed by the other parties' block labels and a complementary pair of strings. The score respects each sector. The squared action norm at $i$ also averages over them with their original probability weights.

In a nonzero sector let $v$ be its normalized state. For each local question $k$ the other players' coefficient operator on the pair has conjugate off-diagonal entries $`m_k,\overline{m_k}`$, with the same phase choices for both questions. Its norm is $`|m_k|`$. Set $`m=|m_j|`$, $`h=|m_{1-j}|`$, $`r=\|A_{ij}v\|`$ and let $b$ be the sector score. Cauchy–Schwarz on the two tensor factors, phase alignment, and the deleted game respectively give

```math
b\le mr+h,\qquad m+h\le u,\qquad h+\Delta_{ij}\le u .
```

Multiply the last two bounds by $r$ and $1-r$ and add. This gives $`u-b\ge(1-r)\Delta_{ij}\ge(1-r^2)\Delta_{ij}/2`$. Averaging proves (2), independently of the number of blocks.

For positive gaps the commuting positive contractions $`A_{i,x_i}^2`$ obey the product union bound by joint diagonalization. Consequently

```math
1-\sum_x p(x)\left\|\left(\bigotimes_i A_{i,x_i}\right)\xi\right\|^2
\le \sum_{i,j}p_i(j)(1-\|A_{ij}\xi\|^2)
\le Kd,\qquad K=2\sum_{i,j}\frac{p_i(j)}{\Delta_{ij}} . \qquad (3)
```

Conversely a zero gap permits taking optimal reflections for the deleted game and the zero contraction at the missing setting. Then $d=0$ and the left side is $`p_i(j)\gt0`$. Thus positive gaps exactly characterize (3) with some finite constant for all local contractions.

## Conversion to wire cost

Apply the [forward projection](i20-timing-wire.md#arbitrary-rounds-and-the-projection-error) and [backward estimate](i20-timing-excess.md#charging-the-interference-term) of `7e4b4cc17`. For clarity, let $W$ be the true isometry with environments retained, $T$ the contraction inserting the leading rank-one projector at each wire, and $`L=\sum_s(1-\lambda_s)`$ the sum of losses of the true marginals. Let $`\psi`$ include the purifying input reference and $O$ be the product answer observable times the diagonal reference sign. Write $B$ for the true score. The projected score $`a=\langle T\psi,O T\psi\rangle`$ is unnormalized.

Each inserted projector factors into a sender bra and a receiver ket, so $T$ is local. The diagonal input blocks of each pulled-back local sign are Hermitian contractions $`A_{ij}`$. The orthogonal reference labels yield exactly the formula for $a$ above. Keeping just the original physical input component in each reference sector gives

```math
\|T^*OT\psi\|^2\ge\sum_x p(x)\left\|\left(\bigotimes_i A_{i,x_i}\right)\xi\right\|^2.
```

The forward bound $`\|(W-T)\psi\|^2\le L`$ gives $`B-u\le2\sqrt L`$ in either case. Under positive gaps the reverse discarded vectors have sum of squared norms at most $`1-\|T^*OT\psi\|^2\le Kd`$ by (3). Indeed telescope from $`OT\psi`$ through the adjoints, losing the squared rejected component at each projection. In the expansion of $W-T$ with true prefix and projected suffix these vectors pair with the forward rejected components, whose squared norms sum to $L$. Bounding the quadratic remainder by $L$ gives

```math
B\le a+L+2\sqrt{LKd}\le u+(1+K)L . \qquad (4)
```

No factor depends on the round count. If a wire loses more than half its mass, entropy is at least one bit. Otherwise its cost is at least the binary entropy of its loss. These entropies sum to at least one for $`L\ge1/2`$ by the chord bound and at least $`H_2(L)`$ for smaller $L$ by concavity. The lower bounds of (1) follow. With positive gaps it suffices to share an activation flag of probability $`\delta/(1-u)`$ and send all questions to one player on activation, using vacuum otherwise. A fixed optimal baseline on the inactive branch and perfect active answers give the desired score. Each wire pays at most the flag entropy plus activation probability times a fixed payload cost.

### A zero gap gives coherent gain

Let deletion at $i,j$ leave the optimum unchanged. Use a GHZ phase strategy attaining the retained score. Keep the other parties' phases fixed. At $i$ the two equatorial angles are free separately, so fixing the retained one leaves the deleted angle free. With $y$ indexing the other questions put

```math
h(y)=f(j,y)\exp\left(i\sum_{k\ne i}y_k\theta_k\right).
```

By orthogonality of the Walsh characters some $`\chi(y)=\prod_{k\ne i}(-1)^{s_k y_k}`$ satisfies

```math
c=\left|\sum_y h(y)\chi(y)\right|\ge\left(\sum_y|h(y)|^2\right)^{1/2}\gt0.
```

Choose the free angle so the real part after rotation is $c$. Send a separate probe $`\sqrt{1-t}|0\rangle+\sqrt t|1\rangle`$ along a fixed route visiting the other parties and ending at $i$. Each contributes its chosen local sign once on the second amplitude. Their GHZ measurements are unchanged. On the retained question ignore the probe. On $j$ multiply the GHZ answer by a Pauli $X$ measurement of the probe. Conditional on the questions the separate probe has mean $`2\sqrt{t(1-t)}\,\chi(y)`$, hence the total score is

```math
u+2c\sqrt{t(1-t)}.
```

Every probe marginal has diagonal $`(1-t,t)`$ and entropy at most $`H_2(t)`$ by dephasing. Taking the small root with $`2c\sqrt{t(1-t)}=\delta`$ gives $`t=\Theta(\delta^2)`$, proving the other upper bound in (1). In the uniform path $`D=(-1)^{w(s+t)}`$ the setting $w=1$ is flat and the character is $`(-1)^{s+t}`$, recovering the [path protocol](i20-timing-excess.md#matching-protocols).

## A strict gap on all three cuts

Take three independent Bernoulli $`2/3`$ questions and $`D(x)=(-1)^{x_1 x_2 x_3}`$. Scale all scores by 27 in this section. For phases $a,b,c$ the polynomial is

```math
(1+2b)(1+2c)+2a(1+2b+2c-4bc).
```

First maximize over $a$ by alignment. Write $`b=e^{i(\theta+\phi)}, c=e^{i(\theta-\phi)}`$, $`x=\cos\theta`$, $`y=\cos\phi`$. Removing a common phase gives the objective

```math
F(x,y)=\sqrt{(5x+4y)^2+9(1-x^2)}+2\sqrt{(4y-3x)^2+25(1-x^2)}.
```

It is convex in $y$, strictly so for $`|x|\lt1`$. The endpoints are equivalent by simultaneous sign reversal. At $y=1$ the expression becomes $`5+4x+2\sqrt{41-24x-16x^2}`$. Its maximum is $`2+5\sqrt{10}`$ uniquely at $`x_*=(\sqrt{10}-3)/4`$, since $`5\sqrt{10}-3-4x`$ is positive and

```math
(5\sqrt{10}-3-4x)^2-4(41-24x-16x^2)=5(4x+3-\sqrt{10})^2.
```

The individual summands have maxima $9$ and $`10\sqrt2`$ by the same endpoint reduction and completing the square. Both are strictly smaller than the total optimum. These are the two deleted scores at every player by symmetry.

For the cut separating one player from the other two, combine the grouped questions with identical sign columns, with weights $5$ and $4$. The single player's two reflections acting on the state give unit vectors with real inner product $z$. The other side's responses are bounded by the lengths of the corresponding sums and differences with coefficients $1,2$. Equatorial measurements on a maximally entangled pair attain both by alignment. Thus the grouped optimum is

```math
\max_{-1\le z\le1}5\sqrt{5+4z}+4\sqrt{5-4z}
=\sqrt{410}\gt2+5\sqrt{10},
```

by Cauchy–Schwarz with equality at $`z=45/164`$. Symmetry covers all cuts.

This example also meets the rigidity hypotheses. Strict endpoint maximization forces $b=c$ and by permutation $a=b=c$. The common angle has cosine $`x_*`$, giving exactly two conjugate maximizers after global alignment. For the Hessian, in the $y=1$ representation the reduced objective has strictly negative second derivative in $`\theta`$ by the strict quadratic identity at the interior root. Its second derivative in $`\phi`$ is $`-F_y(x_*,1)\lt0`$ since both real parts inside the squared terms are positive there. The mixed derivative vanishes. Restoring the two eliminated angles adds the two independent phase misalignments of the summands. These are smooth local coordinates, since the global angle rotates both and the angle of $a$ rotates only the second. Their cosine terms have strictly negative curvatures and zero mixed derivatives with the remaining coordinates at alignment. This proves nonsingularity directly.

## Uptake and verification

TIMING sought the response inequality for arbitrary Hermitian contractions when all grouped ceilings have slack. The owner adopted the deletion criterion and its application to the backward argument. Their separate `i20-timing-many` tests larger alphabets, including a different probe using measured input and answer records. The binary proof relies on two-reflection blocks for all other parties. It gives no analogous decomposition for a third local setting. The [bipartite diagonal dual](i20-timing-bipartite.md) remains separate. No priority claim or independent verification of this entire proof.

The [exact Python replay](i20-synth-timing.py) computes the biased example's phase value, stationary equations and leading minors of the scaled negative Hessian in $`\mathbb Q(\sqrt{10})`$ from the original eight terms. It checks the strict grouped comparison, the classical optimum and four rational path probes. The [Lean file](i20-synth-timing.lean) verifies `BinaryWire.pairLoss` from the sector inequalities, `average` for their mixture, `gain` for (4) conditional on the two norm sums and score expansion, and `andBound` for the one-variable maximum bound. The operator reduction, global maximizer analysis, probe and rate arguments are handwritten. Lean 4.19.0 with Mathlib `c44e0c8ee63ca166450922a373c7409c5d26b00b` reports only `propext`, `Classical.choice` and `Quot.sound`.

```sh
python3.13 -B metrics/information-dec20/i20-synth-timing.py
p="$PWD/metrics/information-dec20/i20-synth-timing.lean"
(cd "$HOME/Workspace/math" && ~/.elan/bin/lake env lean --trust=0 -DwarningAsError=true "$p")
```
