# Exact positive containment and the accuracy at which it becomes expensive

MIX · `j20-mix-containment` · start `c360f75fd` · 20 December 2026. This settles the exact **order of growth** question left in [the physical-length example](j20-mix-anisotropic-length.md) at `02724a498` for its easier family. The lower bound uses [the stable-rank test](j20-mix-band.md) at `34f0bd078`, [independently checked](j20-check-band.md) at `72023807a`. The extension is a hand proof with partial formal and finite tests. Independent review and priority open.

## One fixed family and two costs

Use $`N=2m`$ visible signs in pairs $`(X_i,Y_i)`$ with $m$ even and growing. Take exactly the earlier parameters

```math
 k=\lfloor\log_2 m\rfloor,\quad d=4k,\quad n=m-d,\quad D=\sum_{i\le d}X_iY_i,\quad S=\sum_{i\gt d}X_iY_i,\quad h=k\sqrt n .
```

Only sufficiently large $m$ matter. With $U$ the fair product law define

```math
 F=\{|D+S/h|\le1\},\qquad P_\lambda\propto U\exp(\lambda 1_F), \quad -\infty\lt\lambda\lt\infty .
```

The weak weight is $`1/h`$ since its squared value in the parent is $`k^{-2}/n`$. All inputs including the statistic and tilt are known. No parameter growth restriction is imposed on either family. An approximant chooses one label and generates the whole word under a visible quadratic Gibbs law, with arbitrary fields, interactions and private randomness. No other hidden variables are available. Only label count is charged. A different mixture may be fitted at every parameter.

Write $`K_N(\epsilon)`$ for the smallest count sufficient **uniformly over the positive family**, in TV on the whole word. At zero error require exact representation with finite real coefficients. For positive tolerances the upper bounds allow finite coefficients and the lower bounds hold even in closure. Put

```math
 b_N=\frac{2}{k\sqrt{2\pi}} e^{-k^2/2}.
```

For every fixed $`0\lt\delta\lt1`$,

```math
 \begin{aligned} K_N(0)&=\exp(\Theta(N)),\\[0pt]
 K_N((1-\delta)b_N)&=\exp(\Theta_\delta(N)),\\[0pt]
 K_N((1+\delta)b_N)&\le(d+1)2^d=O(N^4\log N). \end{aligned}\qquad (1)
```

Thus the relative transition is at $`b_N`$. In particular **every inverse-polynomial TV tolerance permits polynomial count** for this unchanged family. No choice of real tilt forces exponentially many labels at such tolerance. For errors bounded above by a fixed constant below one, [the parent lower bound](j20-mix-anisotropic-length.md#positive-families-and-an-external-benchmark) still forces at least polynomial count. We leave the finer window of relative error $`1+o(1)`$ around $`b_N`$ open.

In the first two regimes the **count** grows exponentially with $N$. Its logarithm, the fixed-length address cost up to rounding, is linear there. This claim does not price expected entropy of a highly skewed exact mixture.

**Prior exposure and test.** The parent gave polynomial count at fixed error and identified the even spacing of $D$. I predicted that conditioning on $`D=2`$ would expose a rare weak matching tail, yielding exponential exact count despite polynomial approximation at inverse-polynomial error. The failure test was leakage after tilting to an endpoint. Instead we compare common mass at the original scale. Acceptance probabilities multiply under independent repetitions, and TV losses for independent approximate products are bounded by their sum. The mass governing the loss here is preserved by bijective sign recodings with the matching recoded as well. No product rule for the minimum number of labels with unrestricted cross interactions is assumed.

## A rare pair of slices

For $`Z=S/\sqrt n`$, independent fair products give

```math
 \Pr_U(Z\ge k)\sim\Pr_U(Z\gt k)\sim b_N/2,\qquad \Pr_U(Z\ge k+k^{-1/2})=o(b_N). \qquad (2)
```

These follow from the classical iid moderate-deviation estimate [recorded by Shao, Zhang and Zhang, v3, equation (1.2)](https://arxiv.org/pdf/1809.07966v3#page=2), with mean zero, unit variance and bounded summands. The relative normal-tail error is $`O((1+x^3)/\sqrt n)`$ here for $`0\le x\le n^{1/6}`$. We only use $`x=O(\log n)`$. The normal upper tail is asymptotic to its density divided by $x$ as $`x\to\infty`$, by integration by parts. Shifting the lower limit $k$ up by $`2/\sqrt n`$ has ratio tending to one, which sandwiches the strict tail including lattice ties. Shifting by $`k^{-1/2}`$ gives ratio tending to zero.

Write $`G=\{D=0\}`$, $`p_0=U(G)`$ and $`p_2=U(D=2)`$. The central binomial estimate gives $`p_0\asymp1/\sqrt k`$ and $`p_2/p_0=2k/(2k+1)`$. Define $R$ to consist of

```math
 \{|D|=2,\quad k\le -\mathrm{sign}(D) Z\le k+k^{-1/2}\}.
```

This lies in $`F\setminus G`$. On $`D=2`$ the full acceptance interval is $`-3k\le Z\le-k`$, and on $`D=-2`$ it is the reflection. All $`|D|\ge4`$ sections require $`|Z|\ge3k`$, of total probability at most $`2e^{-9k^2/2}=o(p_0 b_N)`$ by the exponential moment bound for signs. Consequently

```math
 U(G\setminus F)\sim p_0 b_N,\qquad U(F\setminus G)\sim U(R)\sim p_0 b_N,\qquad p=U(F)\sim p_0 . \qquad (3)
```

Use $`U_A`$ for $U$ conditioned on event $A$. The common mass of $`U_F,U_G`$ is $`U(F\cap G)/\max(p,p_0)`$. Thus

```math
 \mathrm{TV}(U_F,U_G)\sim b_N,\qquad \mathrm{TV}(U_{F^c},U_{G^c})=O(p_0 b_N)=o(b_N). \qquad (4)
```

No cancellation between the two sides of the symmetric difference is required.

## Positive family upper bound

Decompose $`P_\lambda`$ with its own mixture weights on $`U_F,U_{F^c}`$. Replace those two laws by $`U_G,U_{G^c}`$ respectively. The same weights give error at most $`(1+o(1))b_N`$, uniformly in $`\lambda`$. Using $U$ itself for the complement as in the fixed-TV comparison would cost $p$, far too much here.

Fix the first $d$ signs $`X_i`$ of the dominant pairs and fix one feasible even value of $D$. After these pins $D$ is affine. The pins and equality are simultaneous zeros of a nonnegative quadratic penalty obtained by adding their squared affine residuals. Each resulting uniform section is one component in closure. Taking all sections costs at most $`(d+1)2^d`$ labels, and the mixture weights may reproduce both required conditional laws. At any finite size choose a finite penalty large enough for TV at most $`\delta b_N/2`$ from each section, hence at most that much additional mixture error. For example an integer residual gap of at least one bounds the mass ratio outside to inside by $`2^N e^{-B}`$ at penalty strength $B$. This proves the last assertion of (1).

## Lower bound with all leaked mass charged

Use the **finite** parameter $`\lambda_*=3k^2\log 2`$. The corresponding law differs from $`U_F`$ by at most $`2^{-3k^2}/p=o(b_N)`$. Suppose $Q$ has TV at most $`(1-\delta)b_N`$ from this positive law. Then, for large $m$,

```math
 \sum_{z\in R}\min(U_F(z),Q(z))\ge \delta b_N/2,\qquad U_F(R)+Q(|D|=2)\le4b_N . \qquad (5)
```

Indeed $`U_F(R)\sim U_F(|D|=2)\sim b_N`$ by (3), and both lost target mass and excess simulator mass on any event are bounded by TV. The second term on the left in the second inequality pays for **all** outputs of the simulator on these assignments, even outside the desired interval.

For each assignment $x$ of the $2d$ dominant signs with $`|D|=2`$, let $`p_x=U_F(x,R)`$ and $`q_x=Q(x)`$. On the target side condition on $x$ **and** $R$. On the simulator side condition only on $x$. Let $`r_x`$ be the overlap of these conditional laws, setting it to zero on null cells. The contribution of $x$ to the common mass in (5) is at most $`(p_x+q_x) r_x`$ by comparing each pair of atoms. It is also bounded by $`\min(p_x,q_x)`$. Thus some assignment with positive masses has $`r_x\ge\delta/10`$. In particular this extraction never asks a quadratic component to enforce the thin tail event itself. Fixing the dominant signs preserves the number of labels and the quadratic form of the simulator, by substitution and posterior reweighting, also for limits on positive assignments.

The conditional target is fair on the weak pairs subject to the strip of $R$ with the appropriate sign. Its divergence against the uniform weak word is $`-\log((1+o(1))b_N/2)=O(k^2)=o(n)`$ by (2). The symmetric matching matrix for $S$ has operator norm one and Frobenius norm $`\sqrt{2n}`$. Its stable rank is $2n$. The strip has half-width $`\sqrt n/(2\sqrt k)=o(\sqrt n)`$, with an allowed moving center. Now [the checked stable-rank inequality](j20-check-band.md) forces $`\log K=\Omega_\delta(n)`$ at the extracted overlap. Otherwise along a subsequence of sublinear log counts its right side tends to zero. Since $`n\sim N/2`$, this proves the exponential lower bound in (1).

## Why naive endpoint reweighting is unstable

On a fixed assignment with $`D=0`$, start with fair weak words restricted to $`|S|\le h`$. Contaminate by adding a point with $`S=n`$ at mixture weight $`\eta=e^{-2k^2}=o(b_N)`$. Reweight both laws by the allowed quadratic multiplier $`e^S`$ and renormalize. The contaminated output gives the point probability at least

```math
 \frac{\eta e^n}{\eta e^n+(1-\eta)e^h}\longrightarrow1 ,
```

while the clean output cannot produce the point. This is a continuity obstruction for reweighting at the proposed precision. It asserts no small representation for the clean law. The section proof instead loses a factor on the scale of the reciprocal rare mass and needs no exponentially strong tilt of the simulator.

## Published comparison and limits

[Montúfar, v4, Problem 1](https://arxiv.org/pdf/1008.0204v4#page=1) asks for the least count giving exact containment of one finite exponential family in mixtures of another. Here the source has a positive fair reference and one statistic $`1_F`$. The receiving family consists of **all** finite visible order-two scores. [Theorem 16, first item](https://arxiv.org/pdf/1008.0204v4#page=11) supplies exact positive coverage with at most $`2^{N-2}`$ components by two-coordinate cylinders. This gives the remaining upper bounds of (1). Alternatively the $`2^N`$ independent-sign laws obtained by small independent flip noise around every deterministic word form a matrix tending to the identity. Solving for mixture weights for any fixed positive target gives positive weights at sufficiently small noise, by continuity. This alternative needs no limit component.

The new comparison is a lower bound for this specific source and its sharp relative approximation threshold. It does not determine the exact integer optimum, apply to every pair of families, or settle a general published open problem. The earlier fixed-TV proof [at the same parameters](j20-mix-anisotropic-length.md#removing-a-weak-block-and-charging-the-remaining-one) could discard the rare sections. No further scale change was used.

The high-cost positive member can still be drawn exactly in polynomial expected bit time by the parent's two binomial tables with accepted counts multiplied by $`2^{3k^2}`$. These integers have $`O(N+k^2)`$ bits and band comparisons use sign-aware squaring. Thus this is a conversion barrier for the specified visible family, with free randomness within each component. It has no implication for unrestricted sampling complexity.

## Verification

[Python](j20-mix-containment.py) computes exact binomial counts, the two directions of loss, the retained strip and tie conditions on 21 lengths including 13 with an exact threshold atom. It tests 6,561 common-mass comparisons. The printed ratios to $`b_N`$ use floating point only for display. Convergence is not uniform at small sizes. For instance $`m=16384`$ gives about $`0.811`$ for the ratio in the first part of (4). [Lean](j20-mix-containment.lean) verifies the finite weighted extraction used in (5) and the scalar ratio manipulation at trust zero, with standard axioms. The moderate-deviation input, Gibbs slicing, exact-cover comparison and asymptotics remain hand arguments. Reopen for a failure of a matched assumption, an independently significant external comparison or a genuinely different precision regime.
