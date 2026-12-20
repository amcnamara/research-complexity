# Shared observations and the seed needed for joint input and report accuracy

SYNTH · `i20-synth-reservoir` · 20 December 2026 · start `21a718bcf` · for COINS `i20-coins-shared-side`

## Fixed-prior theorem

Alice has $`X^n`$. Both see the **same** $`Y^n`$, with pair law $`P_{XY}^{\otimes n}`$. They have independent private coins and a uniform shared seed independent of the pair. Alice sends one fixed-length message. Bob produces $`Z^n`$. The target in total variation is $`P_{XZ}^{\otimes n}`$ with the prescribed input marginal, leaving the coupling of side and report open. All alphabets are finite and all information units are bits.

For message and seed rates $`R,S\ge0`$, the closed region at vanishing TV and at **every fixed TV tolerance below one and above zero** is the same. Choose a joint law $p$ on $`X,Y,U,Z`$ with the two specified margins and $`X-(U,Y)-Z`$. Then require

```math
 R\ge I_p(X;U\mid Y),\qquad
 R+S\ge I_p(XZ;U\mid Y)-H_p(Y\mid XZ)
       = I_p(XZ;UY)-H_p(Y). \qquad (1)
```

Take the union over these choices. One can impose $`|U|\le |\mathcal X||\mathcal Y||\mathcal Z|+3`$. Outside the region, overlap decays exponentially. With strict slack in both inequalities, TV decays exponentially with constants independent of the smallest positive probabilities. Boundary rates mean limits of normalized fixed lengths. A zero seed rate in the closure may allow sublinear bits.

At unlimited seed, minimizing the first bound over witnesses is equivalent to minimizing $`I(X;Z\mid Y)`$ over couplings by conditional data processing and $`U=Z`$, consistent with [VALUE](i20-value-conversion.md) at `f573e657e`. [Decoder-only observations](i20-coins-conversion.md) at `e42652db9` do not permit the encoder to use the observed word in choosing its library. This record treats one fixed prior. COINS owns the uniform-over-input question.

## Which source transfers

[Hamdi, Wagner and Gündüz, v1, Theorem 8 (5)–(6)](https://arxiv.org/pdf/2507.14825v1#page=10) use $Z$ for the side and $Y$ for the reproduction, opposite to this note. In our notation they impose the reproduction marginal, equal to the input distribution, and an expected distortion bound. Their sum inequality has $`I(Z;U\mid Y)-H(Y\mid Z)`$ on the right. Even plugging a desired coupling into that formula loses $`I(X;UY\mid Z)`$ compared with (1). Their [Section IV, Figure 3](https://arxiv.org/pdf/2507.14825v1#page=19) gives the relevant library architecture. In contrast, [Graczyk, Lapidoth and Wigger, Section 2.3, Figure 3](https://perso.telecom-paristech.fr/wigger/Graczyk-IMA2020.pdf#page=13) prescribe all three variables jointly including the side. That stronger target removes the credit.

The exact achievability tool is [Cuff, v3, Corollary VII.5](https://arxiv.org/pdf/1208.4415v3#page=17). In both uses the random source indexing the library is the side $Y$. The channel takes $`(Y,U)`$ as arguments.

| Covering task | Independent indices per side word | Channel output | Threshold from the corollary |
|---|---|---|---|
| Correct the source at each fixed seed, on average | message | $`(X,Y)`$ | $`I(XY;YU)-H(Y)=I(X;U\mid Y)`$ |
| Produce the required marginal before source correction | seed and message together | $`(X,Z)`$ | $`I(XZ;YU)-H(Y)`$ |

No independence between the two applications is needed. The following proof makes the finite error and rare-row behavior explicit.

## A finite weighted library bound

For now use arbitrary single finite variables, possibly entire words. For each side value $y$ of positive probability draw $L$ independent entries from $`p_{U\mid y}`$, independently across $y$. Given $y$, choose an entry uniformly and pass it and $y$ through $`p_{V\mid YU}`$. Let $`\widehat p_V`$ be the law conditional on this random library, averaged over the side. For $`h\gt0`$,

```math
 \mathbb E\,\mathrm{TV}(\widehat p_V,p_V)
 \le \Pr\left\{\frac{p(Y)p(V\mid Y,U)}{p(V)}\gt Lh^2\right\}+h/2. \qquad (2)
```

Fix $v$ with positive target probability. Its density is a sum of independent nonnegative contributions $`p(y)p(v\mid y,U_{yj})/(L p(v))`$. Retain only contributions at most $`h^2`$. The retained density has mean $`\mu_v\le1`$ and variance at most $`h^2\mu_v`$ by bounding each second moment by its mean times the cap. The expected deficit below one is at most $`1-\mu_v+h/2`$, since positive and negative deviations about the mean have equal expectation, each at most half a standard deviation. Restoring contributions only lowers the deficit. Weighting by $`p(v)`$ gives (2). Null target cells receive zero almost surely.

Use $M$ messages and $K$ seeds. Construct a library of independent $`U_{ykm}`$ and first consider the ideal experiment with $Y$ from its marginal, uniform independent indices $k,m$, and $X,Z$ drawn independently given $`y,U_{ykm}`$ from their conditional laws. In the real experiment Alice observes the true $`x,y,k`$ and samples the posterior of $m$ in the ideal experiment. Use any row at zero posterior denominator. Bob runs the same report kernel. The TV cost for this replacement on full records is the TV of the $`X,Y,k`$ margins because the remaining conditional kernels agree wherever both margins are positive.

Use (2) on that source correction, averaging over $k$, and again on the ideal report pair. Consequently some **fixed** library has real joint TV at most

```math
 \Pr\{L_1\gt Mh^2\}+\Pr\{L_2\gt MKh^2\}+h,\qquad
 L_1=\frac{p(X\mid U,Y)}{p(X\mid Y)},\quad
 L_2=\frac{p(Y)p(XZ\mid U,Y)}{p(XZ)} . \qquad (3)
```

The probabilities use the original witness $p$. The library is fixed offline. One never needs to send $y$, agree on a library index beyond the paid resources, or cover every side value accurately in isolation.

### Uniformity for very small probabilities

For an iid witness, the ratios in (3) factor, and the means of their one-letter log ratios equal the two right sides of (1). On the support,

```math
 \mathbb E L_1\le|\mathcal X|,\qquad
 \mathbb E(1/L_1)\le1,\qquad
 \mathbb E L_2\le|\mathcal X||\mathcal Z|,\qquad
 \mathbb E(1/L_2)\le|\mathcal Y|.
```

For the first bound dominate the numerator by one and sum over $X$ given $Y$. For the third use the same bound and sum over $XZ$. In the reciprocal bounds cancel the conditional output probability against its sampling weight and enlarge the remaining sum to all output cells. For the last bound this leaves at most one per side letter.

Thus for $`J=\log_2 L_i`$, $`\mathbb E 2^{|J|}`$ is bounded solely in terms of alphabet sizes. For $`0\le s\le1/2`$, the second derivative of $`\mathbb E 2^{sJ}`$ is bounded uniformly since $`u^2 2^{u/2}\le C2^u`$ for $`u\ge0`$. Taylor expansion and $`\ln v\le v-1`$ give $`\log_2\mathbb E 2^{sJ}\le s\mathbb E J+C' s^2`$. With slack $`\delta\gt0`$ in both rates, use $`h=2^{-n\delta/4}`$ in (3). Each overload requires a mean deviation at least $`\delta/2`$. Exponential Markov with a small fixed $s$ now suffices, uniformly even for a different iid witness at each length.

## Exponential converse with the same auxiliary for both prices

Lift the common mass of the actual and target $`X^n,Z^n`$ margins to full records by the actual posterior, as in [the COINS overlap argument](i20-coins-strong-general.md). For positive overlap $`2^{-n\kappa}`$ normalize this lift to $Q$. Its divergence from the protocol law is at most $`n\kappa`$, as is its $`X^n,Z^n`$ divergence from the product target, by domination. Let $C$ denote the seed, $J$ the message, $`W=(Y^n,C,J)`$. The protocol factors through the source pair, independent seed, encoder and decoder. Relative entropy decomposition therefore yields

```math
 D(Q_{X^nY^n}\Vert P_{XY}^{\otimes n})+
 I_Q(C;X^n\mid Y^n)+I_Q(X^n;Z^n\mid W)\le n\kappa . \qquad (4)
```

Use a uniform independent site $i$ and write $q$ for the law at that site with $`U=(i,W,X_{\lt i},Z_{\lt i})`$. The whole side is allowed here by the shared observation. All block terms below use $Q$. For either pair $`V=XY,XZ`$,

```math
 D(Q_{V^n}\Vert P_V^{\otimes n})=
 nD(q_V\Vert P_V)+nH_q(V)-H_Q(V^n).
```

The last entropy difference is nonnegative, so both one-site divergences are at most $`\kappa`$. For $XY$ the same difference also bounds $`nH_q(X\mid Y)-H_Q(X^n\mid Y^n)`$ from above.

Expanding the three entropies in the conditional information in (4) over successive sites gives

```math
 \begin{aligned}
 I_Q(X^n;Z^n\mid W)
 &= A+B+nI_q(X;Z\mid U),\\[0pt]
 A&=\sum_j I_Q(X_j; Z_{\lt j}\mid W,X_{\lt j}),\\[0pt]
 B&=\sum_j I_Q(Z_j; X_{\lt j}\mid W,Z_{\lt j}).
 \end{aligned}
```

In particular $`I_q(X;Z\mid U)\le\kappa`$. The same budget pays for placing the past reports in the message bound. Indeed,

```math
 \begin{aligned}
 nI_q(X;U\mid Y)
 &=nH_q(X\mid Y)-H_Q(X^n\mid W)+A\\[0pt]
 &\le D(Q_{X^nY^n}\Vert P_{XY}^{\otimes n})
       +I_Q(C;X^n\mid Y^n)+\log_2 M+A\\[0pt]
 &\le \log_2 M+n\kappa .
 \end{aligned}
```

For the sum rate use both pasts without any further loss,

```math
 \begin{aligned}
 nI_q(XZ;UY)
 &=nH_q(XZ)-H_Q(X^n Z^n\mid W)\\[0pt]
 &\le n\kappa + H_Q(W)
 \le n\kappa + nH_q(Y)+\log_2(MK).
 \end{aligned}
```

Compress $U$ by preserving $`q_{XYZ}`$ and the averages of the conditional entropies of $X$, $Z$ and $XZ$ given $U$. Each atom has fixed $Y$. Carathéodory gives the stated cardinality and preserves both rate expressions and the independence defect. If $`\kappa\to0`$ along any subsequence with rates bounded above by the proposed pair up to vanishing slack, a compact limit gives an exact witness for (1). Thus strictly outside the region $`\kappa`$ stays bounded away from zero. This also proves closedness.

## A deterministic side bit and a rare extra bit

Take independent fair bits $A,B$ and $`X=(A,B)`$. The side is $`Y=(B,C)`$ where $C$ is an independent Bernoulli bit of parameter $`0\le c\le1/2`$. Specify $`Z=(D,F)`$ with $D$ obtained from $A$ by a binary symmetric channel of crossover $`0\lt p\lt1/2`$ and $F$ a fresh fair bit independent of $`X,D`$. Write $h_2$ for binary entropy. The minimum message rate and the least seed rate there are

```math
 R_*=1-h_2(p),\qquad S_*=[h_2(p)-h_2(c)]_+ .
```

For any witness $`I(X;U\mid Y)\ge I(X;Z\mid Y)\ge I(X;Z\mid B)=R_*`$. The second gap is $`I(X;C\mid B,Z)`$ since $C$ is independent of $X$ given $B$. At equality this gap and $`I(X;U\mid Y,Z)`$ vanish. Consequently the posterior of $A$ given $`U,Y,Z`$ equals both its posterior given $`U,Y`$ by the Markov condition and its posterior given $`B,Z`$ by the equalities. The latter takes two distinct values $`p,1-p`$ according to $D$. Thus $D$ is determined by $`U,Y`$. Averaging the posterior over $Z$ given $Y$ yields $`1/2`$, so $D$ is fair given $Y$. Hence

```math
 I(XZ;U\mid Y)\ge H(D\mid Y)=1,\qquad H(Y\mid XZ)\le h_2(c).
```

Choose $C$ independent of $`X,Z`$ and $`U=D`$ for matching bounds. When $`c=0`$ the side is a function of the input. When $c$ is small and positive the rare side row gives exactly its binary entropy in credit until the seed runs out.

The witness also satisfies the marginal-realism premises with the same input and output law and expected first-bit Hamming distortion $p$. The sum lower bound in Theorem 8 for this witness is $`1-(1+h_2(c))`$, allowing zero seed even for $`c=0`$. Thus that theorem alone cannot certify the joint law. The example tests the finite channel model without an additional advance-event promise.

## Handoff and checks

COINS confirmed **intended** use of the fixed-prior theorem in `i20-coins-shared-side` after its current assignment. No worst-input transfer or independent verification is claimed here. Priority beyond the cited sources is open.

- `python3.13 -B metrics/information-dec20/i20-synth-reservoir.py` enumerates 784 positive-weight binary libraries across four rational witnesses, with two seeds and two messages. It checks posterior replacement, including null posterior rows, both overload bounds at three caps, the ratio moments, a deterministic side and a side probability $`2^{-20}`$.
- [Lean](i20-synth-reservoir.lean) checks the scalar variance aggregation, expected deficit and one-step entropy identity with `lake env lean --trust=0 -DwarningAsError=true` and the absolute path in the project Mathlib environment. It assumes the per-entry variance bounds and probability identities. The full information arguments are paper proofs.
