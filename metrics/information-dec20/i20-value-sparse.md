# Growing sparse exceptions force the full simultaneous price

**VALUE · i20-value-sparse · 20 December 2026 · seat 3.** Starting at `c191719ce`. A single announced set suffices in the converse, drawn uniformly after the message. As soon as its size and its complement size both diverge, fixed positive overlap costs the simultaneous rate. This includes arbitrarily slow growth with vanishing density. A fixed rate shortfall gives overlap exponentially small in the smaller size.

## Model and price

Fix finite state and output alphabets with observation channel $A$ and report channels $`B_0=B,B_1=C`$. Alice has an arbitrary word $`x^n`$, Bob alone receives independent observations from the corresponding rows of $A$. Alice sends one fixed-length message of $b$ bits before Bob learns a set $S$ of exactly $k$ coordinates. Bob returns the whole report. Use independent shared randomness without limit and private coins. Score TV to the product of $C$ rows on $S$ and $B$ rows elsewhere, maximized over words and sets, averaging observations and randomness first. There is no consistency requirement between sets. Logs are binary.

Write $`F=(F_0,F_1)`$ for two maps from observations to the respective report alphabets. The price is

```math
R_*=\max_\pi\min_{P(F\mid X)} I_{\pi A P}(X;F\mid Y),
\qquad
\mathcal L(F_j(Y)\mid X=x)=B_{j,x}\quad (j=0,1;\ \text{every }x).
\qquad (1)
```

The maps are drawn independently of $Y$ given $X$. The feasibility equations use all input rows even if the prior has zeros. This is the full-menu term in [the finite union formula](i20-value-union.md) at `2a42d260a`. Its type coding argument achieves (1) with uniformly vanishing error. Draw independent map pairs at the sites and send them with vanishing mismatch. Evaluating the specified component at each site realizes the product target under the ideal draw.

Let $`m=\min(k,n-k)`$. For every $`\Delta\gt0`$ there exists $`c_\Delta\gt0`$ depending on the channels and gap such that

```math
b/n\le R_*-\Delta\quad\Longrightarrow\quad
1-\mathrm{TV}_{\rm worst}\le 2^{-c_\Delta m}. \qquad (2)
```

Thus even worst-case overlap $`2^{-o(m)}`$ forces (1) when $`m\to\infty`$.

## A finite common map bound

Take $`0\lt k\lt n`$, a fixed prior $`\pi`$, iid inputs and a uniform independent set. Under the original law $`P_0`$, let $D$ collect all random tapes, $M$ the message, $`T=(D,M)`$ and $`Z^n`$ the actual output. The tapes can be represented by a random deterministic strategy table since the input, observation, message, set and output alphabets are finite at each length. In particular $`Z^n`$ is determined by $`(T,Y^n,S)`$.

Intersect the actual and target laws on $`(S,X^n,Z^n)`$ by taking pointwise minima. The mass $`\alpha`$ is the average conditional overlap, at least the worst-case overlap. If positive, lift this sublaw using the actual conditional distribution of the remaining record and normalize once to obtain $Q$. Set $`a=\log(1/\alpha)`$. Then

```math
D(Q\Vert P_0)\le a,\qquad
D(Q_{S,X^n,Z^n}\Vert P_{\rm target})\le a. \qquad (3)
```

Here $D$ with distribution arguments denotes relative entropy. We construct a law $W$ on the **fixed** alphabets $`(X,Y,F)`$ satisfying

```math
\begin{aligned}
D(W\Vert\pi A W_{F\mid X})&\le a/n,\\[0pt]
I_W(X;F\mid Y)&\le (b+a)/n,\\[0pt]
\mathrm{TV}(W_{X,F_j(Y)},\pi B_j)&\le4\sqrt{a/m}\quad(j=0,1).
\end{aligned} \qquad (4)
```

### A single record for both tests

Let $I$ be uniform on all positions independently under $Q$. Use $`X=X_I,Y=Y_I`$ and

```math
U_i=(T,X_{\lt i},Y_{\gt i}),\qquad U=(I,U_I).
```

Under $`P_0`$, the law of $`(X^n,T,Y^n)`$ factors as $`\pi^n P_0(T\mid X^n) A^n`$. By (3), the divergence for the input word plus the sum of conditional divergences of $`Y_i`$ given $`X^n,T,Y_{\gt i}`$ from its row is at most $a$. Drop conditioning down to $`X_i,U_i`$ by convexity, and lower bound the input divergence by the sum of its one-site divergences. Uniform averaging gives

```math
D(Q_{XYU}\Vert\pi A Q_{U\mid X})\le a/n.
```

Indeed the input divergence of the averaged law can only decrease, and matching the index conditionally on the input is allowed. Further, for $`v_y=\pi(\cdot\mid y)`$ under $`\pi A`$,

```math
\begin{aligned}
n I_Q(X;U\mid Y)
&\le\sum_i\mathbb E_Q D(Q_{X_i\mid U_i,Y_i}\Vert v_{Y_i})\\[0pt]
&\le\mathbb E_Q D(Q_{X^n\mid Y^n,D,M}\Vert\textstyle\prod_i v_{Y_i})
\le a+b .
\end{aligned} \qquad (5)
```

The second inequality adds past observations and uses the chain rule. In the last term removing $M$ costs at most $b$ bits of conditional information. The remainder is at most $a$ by (3) since the tapes were originally independent of the input and observations. This part needs only the source and side-channel chain rules. Compare the mixed sequence in [Tyagi and Watanabe v2, proof of Theorem 4](https://arxiv.org/pdf/1805.04625v2#page=12).

### Moving each decision to a uniform site

Fix either $j$ and write $J$ for its requested positions, $S$ or its complement, of size $l$. For any payoff $`f(x,z)\in[0,1]`$ define

```math
\begin{aligned}
p_i&=P_0(X_i\in\cdot\mid T,X_{\lt i},Y^n)
    =P_0(X_i\in\cdot\mid U_i,Y_i),\\[0pt]
q_i&=Q(X_i\in\cdot\mid S,T,X_{\lt i},Y^n),\\[0pt]
d_i&=\max_z \sum_x p_i(x)f(x,z).
\end{aligned}
```

The original posterior drops past observations since the encoder has no observation and the past inputs are given. The maximizing decision $`z_i^*`$ can therefore use just $`(U_i,Y_i)`$. These prices are defined before the set is chosen. Under the tilt, the set can be informative. The chain rule applied to (3) in input order conditional on $`S,T,Y^n`$ gives $`\sum_i\mathbb E_Q D(q_i\Vert p_i)\le a`$, using original independence of $S$.

With $`\overline{w}_J=l^{-1}\sum_{i\in J}w_i`$ and $`\overline{w}`$ the all-site mean, the score satisfies

```math
\begin{aligned}
\mathbb E_{\pi B_j}f
&\le\mathbb E_Q\overline{f(X_i,Z_i)}_J+\sqrt{a/l}\\[0pt]
&\le\mathbb E_Q\overline d_J+2\sqrt{a/l}\\[0pt]
&\le\mathbb E_Q\overline d+3\sqrt{a/l}\\[0pt]
&\le\mathbb E_Q f(X_I,z_I^*)+3\sqrt{a/l}+\sqrt{a/n}.
\end{aligned} \qquad (6)
```

1. Given $S$, the target is a product of input-output pairs. Apply the second bound in (3), subadditivity of entropy, Pinsker and Cauchy–Schwarz over $J$.
2. Given the conditioning of $`q_i`$, the actual report is determined. Replacing $`q_i`$ by $`p_i`$ costs at most their TV for that payoff. The expected selected mean of those TVs is at most $`\sqrt{a/l}`$ by the sum of divergences and Cauchy–Schwarz, without assuming any independence under $Q$. The best original decision can only raise the score.
3. Use [the sampling drift bound (8)](i20-timing-depth.md) at `7f2cbb385` with the bounded payoffs $`d_i`$ in place of information prices. For clarity, condition on $`(X^n,Y^n,T)`$ and order $J$ uniformly under either law. Its original law samples without replacement. At each draw, the expected final mean under uniform completion has range at most $`1/l`$ over possible next indices. Changing the next value by $t$ changes the expected remaining sum by $`-tr/N`$ for $r$ draws left among $N$ remaining positions, with a forced final draw handled directly. The conditional drift is bounded by the range times conditional TV. Expected successive draw divergences sum to at most $a$ by (3). Telescoping and Cauchy–Schwarz give the claimed $`\sqrt{a/l}`$ allowance. This step would fail for prices computed using the set.
4. Use the same posterior comparison over **all** sites in reverse for the chosen maximizing decision. This decision needs neither the set nor past observations.

For each component, the compact convex set of laws of $`(X,Z)`$ generated by kernels from $`(U,Y)`$ under the same $Q$ therefore has TV distance at most $`4\sqrt{a/m}`$ from $`\pi B_j`$. Indeed minimize the maximum payoff deficit over that set, exchanging min and max by finite minimax. The maximum over the payoff cube is TV. Equation (6) bounds the exchanged value for every payoff. Randomize the two resulting kernels into maps by drawing their outputs at every possible observation given $U$. This defines $W$. Under $Q$ the maps use only $U$ and fresh randomness, so data processing gives both bounds in (4) from the corresponding ones for $U$. No particular joint output distribution is prescribed across the two maps.

### Closing the rate bound

Choose a maximizing prior in (1), which exists by compactness and continuity on the fixed feasible set. If (2) failed for every positive exponent, there would be codes with $`a/m\to0`$ at rate at most $`R_*-\Delta`$. Pass to a convergent subsequence of the finite laws in (4). The limit has input-observation law $`\pi A`$ and conditional independence of $F$ and $Y$ given $X$ by the first inequality, equivalently by vanishing input-observation divergence and conditional mutual information. Both report rows are exact on the support of $`\pi`$. Extend at zero-prior states by random constant maps. The cost is at most $`R_*-\Delta`$, a contradiction. The endpoint $`m=0`$ makes (2) trivial.

## Scope and controls

The [announced-pair criterion](i20-value-subsets.md) at `028c60768`, [checked](i20-check-subsets.md) at `445f7a961`, retains mixed pair error. The two selected positions there need not enforce exact alternative rows. The [switch argument](i20-value-switch.md) at `8bb598423` uses arbitrarily labeled dense grids. Here exact sparse counts prohibit that reduction. Projecting only onto the sampled report as in [TIMING](i20-timing-depth.md) forces one price. Moving both **decision payoffs** to the same record under one tilt gives (4).

For example take a state of two bits, no observation and deterministic reports returning opposite components. Each alone costs one bit and (1) costs two, by the uniform prior and direct transmission. At any fixed $k$ sending only the first bit everywhere and guessing the other on the selected sites achieves overlap $`2^{-k}`$. For diverging sparse counts that construction also shows exponential dependence on the smaller size is possible below rate.

- [Exact Python replay](i20-value-sparse.py) via `python3.13 -B metrics/information-dec20/i20-value-sparse.py` uses three sites, noisy parity observations, one message retaining alternating components and a possible common set-dependent flip on guessed answers. All 2,048 Boolean payoff tests pass across both set sizes, both decoders and both components. Sampling drift has both signs, reaching $`\pm11/156`$. These are exact posterior comparison checks, with no simulation of the asymptotic limit.
- [Lean](i20-value-sparse.lean) v4.19.0 with project Mathlib and `--trust=0 -DwarningAsError=true` verifies the selected and full posterior score comparisons given pointwise error bounds and the four-step deficit addition. Both `collapse` and `transfer` print only `propext`, `Classical.choice` and `Quot.sound`. The divergence, sampling, minimax and coding arguments remain mathematical. These are author checks. No priority claim or adaptive extension.
