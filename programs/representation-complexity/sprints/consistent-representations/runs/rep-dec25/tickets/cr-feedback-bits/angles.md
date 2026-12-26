# Intermediate masses require nearly square-root feedback

MIX · cr-feedback-bits · candidate hand proof

Let $`N=n^{1/4}`$. In the [same experiment as for the small-mass menu test](menu.md), fix any constant $`C_0`$ bounding worst expected total duration in units of $`nN^2`$. I get

```math
 b\ge c(C_0)\,\frac{N^2}{(\log n)^2}. \qquad (5)
```

The dependence on $`C_0`$ matters. A fixed early list could estimate masses of order $`1/n`$ with a sufficiently large constant in the duration. The test below uses order $`1/(n\log n)`$. Simply scaling down a common deterministic sign gap in the nine-site construction would allow repetitions of one favorably selected mask to see that gap. Here each site pair has **its own random imbalance**. Its latent angle can only be learned once, even if one measures the same mask arbitrarily often.

## A smooth path of priors

Fix the partition. Pair $`r=\lfloor n/20\rfloor`$ sites in the first cell with as many in the second. Pair $i$ has one site on each side, with common damping $`3/2`$, and parameters

```math
 w=L\log n,\quad a=1/20,\qquad
 p_{i,\pm}=\frac{1\pm a\cos x_i}{nw},\qquad
 \eta_{i,\pm}=\frac{c_i}{1\pm a\cos x_i}.
```

Here $`L\ge1`$ will be a large constant and $`c_i=3/5`$ for $`S_i=1`$, $`c_i=13/20`$ for $`S_i=-1`$. The $`S_i`$ are independent fair signs. All remaining sites share $`1-2r/(nw)`$ uniformly with fixed nuisances. These are admissible, with exact total mass, legal efficiencies and site cap for large $n$.

Given $S$, draw the angles independently on the circle with densities relative to normalized Lebesgue measure

```math
 \rho_i(x_i)=1+\theta S_i\cos x_i/c_i,\qquad
 -\delta\le\theta\le\delta,\qquad \delta=K w/N .
```

Here $K$ is an absolute large constant and for large $n$ the densities lie between $`1/2`$ and $`3/2`$. The expected first-cell mass relative to its known central value changes by

```math
 \frac{ra}{nw}\,\frac{\theta}{2}\,\mathbb E(S_i/c_i).
```

The last expectation is a positive constant. Choose $K$ so at the two endpoints the offsets are at least $`4/N`$ in magnitude. The variance is $`O(1/(nw^2))`$. Thus thresholding the reported first-cell mass tests the endpoints with error at most $`1/3+o(1)`$ at each. We may abort a whole list before taking it if total planned duration would exceed $`D=100(C_0+1)nN^2`$. This adds at most $`1/100`$ by coupling and Markov at each input, and cannot enlarge the menu. Endpoint TV must still exceed $`1/4`$ for large $n$.

Fix the independent tape, and for bounding that TV include it in the test record. Also include $S$ **after** list selection. Crucially the lists on the menu at this tape are independent of $S$. Separate the two active sides and filler counts within each pool, always passing just the original counts to the algorithm. Now each active count has distinct coordinates. This enhancement uses the same deterministic first list and the same menu of at most $`2^{b+1}`$ second lists. Empty-side counts may be ignored.

## Geometry of one list

For a pool with $k$ active sites on one side at duration $t$, put $`v=t/(nw)`$. Write $`q_{it}=c_i f_{\pm,t}(x_i)`$. Uniformly, $`q_{it}\asymp v`$ and $`q_{it}\le1/2`$ for large $n$. The leading term of $`f_{\pm,t}`$ is independent of $x$. Up through any fixed positive number of derivatives of interest, its nonconstant part is $`O(v^2)`$.

Indeed use the integrated oscillator equation in [cr-early](../cr-early/converse.md#within-cell-heterogeneity). Its integral operator with kernel $`(1-e^{-\gamma u})/\gamma`$ has sup norm at most $t$. In a fixed complex strip of $x$ the masses have modulus $`O(1/(nw))`$ and $`1\pm a\cos x`$ are bounded away from zero. The coefficient $`4(\arcsin\sqrt p)^2=4p+O(p^2)`$ is analytic in $p$ there, so the Neumann series converges uniformly for large $n$. After division by $`1\pm a\cos x`$ the linear term in mass is constant in angle, and all remaining terms are $`O(v^2)`$. Differentiation on a smaller strip gives the bounds. In particular

```math
 -\sin x\, f'_{\pm,t}(x)=v^2\sum_{j\ge0}\beta_{\pm,t,j}\cos(jx),\qquad
 |\beta_{\pm,t,j}|\le C(1+j)^{-6}.
```

Evenness and six integrations by parts suffice. For each pool put $`v^3/k`$ on every participating coordinate. Write $`e_i`$ for total such charge in a list. Counting at most four active pools per shot,

```math
 \sum_i e_i\le4D/(nw^3)=:T_0 .
```

Take the diagonal matrix $`J_{ii}=-\sin x_i/c_i`$. On any subset of coordinates to be varied define a matrix $A$ by one row per pool and frequency $`j\ge0`$, with entries at the participating coordinates

```math
 \sqrt{v^3/k}\,(1+j)^{-3}\cos(j x_i).
```

Other entries are zero. **This matrix does not involve $S$.** Its column $`A_i`$ depends only on $`x_i`$. Both $`\|A_i\|^2`$ and $`\|\dot A_i\|^2`$ are at most $`C e_i`$, where the dot differentiates in that angle. Its second derivative exists in the row Hilbert space and multiplies each row entry by $`-j^2`$. All differentiated series below converge by the displayed powers. For a vector $z$ on those coordinates, Cauchy–Schwarz gives

```math
 \sum_{\rm pools}\frac{\big(\sum_i q_{it}' J_{ii} z_i\big)^2}{kv}
 \le C\|A z\|^2 .
```

By [count curvature (3)](curvature.md#one-independent-pool), the conditional Fisher cost of moving the angles at velocity $Jz$ in a fixed list is at most

```math
 C\left(\|Az\|^2+\sum_i e_i z_i^2\right). \qquad (6)
```

The denominator $k$ includes all active sites on the side even if some coordinates are held fixed.

## Remove the most exposed first coordinates

Write $`e_i^{(1)},e_i^{(2)}`$ for the two charges. Reveal also the angles with $`e_i^{(1)}\gt1/\log n`$ to the test, leaving the policy unchanged. There are at most $`T_0\log n`$ such coordinates, fixed by the tape. Their prior score has second moment $`O(T_0\log n)`$ by independence. Condition on those angles and $S$. All remaining vectors below are on the unrevealed coordinates. Each has first charge at most $`1/\log n`$.

Write $X$ for the full enhanced first observations, $Y$ for those in the chosen second list, and $`P_1(X\mid x),P_2(Y\mid X,x)`$ for their probabilities with the other conditioning suppressed. Define $`G=\nabla\log P_1`$. Apply [the simultaneous bound (4)](curvature.md#a-simultaneous-bound-for-the-record) at fixed angles and signs. It gives, with exceptional probability at most $`n^{-40}`$,

```math
 \|G\|_\infty\le C,\qquad
 -J\nabla^2\log P_1\,J\preceq C(I+A_1^T A_1),\qquad
 \mathbb E(\|G\|^2\mid x,S)\le C T_0 . \qquad (7)
```

Here $`A_1`$ uses the first list, and the expectation bound holds without exception. Polynomial size of the capped lists ($`4D\le n^3`$ eventually) makes every exceptional contribution used below negligible.

## A regularized direction for every message

The velocity transporting the remaining prior in $`\theta`$ is $JH$ with

```math
 H_i=S_i/\rho_i,\qquad
 \partial_\theta\rho_i=-\partial_i(\rho_i J_{ii} H_i).
```

At fixed angles, **before seeing the first observations**, the $`H_i`$ are independent, bounded and centered under the conditional law of the signs. Indeed the probabilities of the two signs are proportional to their respective densities, and the two signed numerators cancel. This centering holds along the entire path.

For each possible second list stack its rows below the first rows. Call the full stack $`A_{\rm all}`$. On coordinates with $`e_i^{(2)}\gt1`$ set $`y_i=0`$. There are at most $`T_0`$ such coordinates for any list. On the other, free coordinates let $A$ be the corresponding column restriction of the stack and set

```math
 Q=(I+A^TA)^{-1},\qquad y_{\rm free}=Q H_{\rm free},\qquad
 u=H-y,\qquad r_*=A_{\rm all}y .
```

Thus $y$ minimizes $`\|H-y\|^2+\|A_{\rm all}y\|^2`$ subject to the zeros. The minimum is a quadratic form in $H$ with matrix $`I-Q`$ on the free coordinates and identity on the others. It is a positive contraction of trace at most $`C T_0`$ by the column bounds. At fixed angles its exponential moment at some absolute positive argument is at most $`\exp(C T_0)`$. To see this for a matrix $B$, linearize $`\exp(\alpha H^TBH)`$ with an independent standard normal vector $Z$ using $`\exp(\sqrt{2\alpha}\,Z^TB^{1/2}H)`$. Hoeffding for the signs gives an upper bound $`\mathbb E_Z\exp(C\alpha Z^TBZ)`$, bounded by $`\exp(C'\alpha\,\mathrm{tr} B)`$ for small absolute $`\alpha`$ by diagonalization.

Take a maximum over the menu before integrating the signs. Even for the selected list, with expectation over the entire experiment,

```math
 \mathbb E(\|u\|^2+\|r_*\|^2)\le C(T_0+1+b)=:C R_0. \qquad (8)
```

Also $`\mathbb E\|A_1 H\|^2\le C T_0`$ by centering since that list is fixed. Hence $`\mathbb E\|A_1u\|^2\le C R_0`$. On the selected list $`\sum e_i^{(2)} y_i^2\le C(T_0+\|u\|^2)`$ by the zeros and boundedness of $H$. Formula (6) therefore charges only $`O(R_0)`$ for moving the second likelihood at velocity $Jy$. To replace $JH$ by this velocity after seeing $X$, we still have to control a **posterior** divergence.

## Derivative cost under selection

In angle derivatives hold $X$ fixed. This holds the entire list fixed, even for a discontinuous message rule. The posterior density $p_X$ of the unrevealed angles at the batch boundary given signs, revealed angles and tape is proportional to $`P_1\prod_i\rho_i`$. We need

```math
 \mathbb E\|\nabla u\|_{\rm F}^2\le C R_0. \qquad (9)
```

A pointwise derivative estimate using only the trace of $`A^TA`$ could lose a second factor of the budget. The common frequency for **all** the entries of any one row avoids this problem.

Use free coordinates in the following calculations. Write $`b_i=\partial_i\log\rho_i`$, so $`H_i'=-b_i H_i`$ and $`b_i`$ is uniformly bounded. Put $`l_i=\langle\dot A_i,r_*\rangle`$, and denote the unit coordinate vector by $`d_i`$. Differentiating $`(I+A^TA)y=H`$ on the free coordinates gives

```math
 \partial_i y=Qd_i(H_i'-l_i)-QA^T\dot A_i y_i .
```

Here and in this calculation $`y`$ within a free matrix product is restricted to the free coordinates. Let $`e_i=e_i^{(1)}+e_i^{(2)}\le2`$ there. Then

```math
 Q_{ii}\ge(1+\|A_i\|^2)^{-1}\ge c,\qquad
 1-Q_{ii}\le C e_i,\qquad
 \|A Qd_i\|\le\|A_i\|,\qquad
 \|(I-Q)d_i\|^2\le C e_i .
```

These follow by Cauchy–Schwarz for a positive matrix and its inverse, and functional calculus for $`A^TA`$. Also $`\|QA^T\|\le1`$. Consequently

```math
 \|\nabla u\|_{\rm F}^2
 \le C\left(T_0+\|u\|^2+\sum_{\rm free} l_i^2\right)
```

using $`\sum_{\rm free} e_i y_i^2\le C(T_0+\|u\|^2)`$. Each forced zero contributes just $`|H_i'|^2`$, since those angles do not enter the free matrix.

To bound the $`l_i`$ integrate the sum of $`\partial_i(p_X y_i l_i)`$ over the torus. For fixed $X$ the integral vanishes. The integrand divided by $p_X$ is the sum over free indices of

```math
 (\partial_i y_i)l_i+
 y_i\langle\ddot A_i,r_*\rangle+
 y_i\langle\dot A_i,A\partial_i y\rangle+
 y_i^2\|\dot A_i\|^2+(b_i+G_i)y_i l_i .
```

The second terms sum to $`-\sum_{\rm rows} j^2(r_*)_{\rm row}^2\le0`$. Substituting the derivative of $y$ gives the leading negative term $`-Q_{ii}l_i^2`$. The two terms $`Q_{ii}H_i' l_i+b_i y_i l_i`$ combine to $`b_i((1-Q_{ii})H_i-u_i)l_i`$. This cancellation keeps the charge proportional to the list sizes in (8), even when the number of coordinates is much larger. For clarity, the remaining terms apart from $`G_i y_i l_i`$ and the nonpositive frequency sum are bounded in absolute value by

```math
 C e_i\left(|y_i|(1+|l_i|)+y_i^2\right).
```

Indeed $`|\langle A Qd_i,\dot A_i\rangle|\le C e_i`$ and $`\|AQA^T\|\le1`$. Absorb small multiples of $`\sum l_i^2`$ into the negative term by Young's inequality. Integrating first conditionally, then over the record, gives

```math
 \mathbb E\sum_{\rm free} l_i^2
 \le C\mathbb E\left[T_0+\|u\|^2+\sum_{\rm free} G_i^2 y_i^2\right]\le C' R_0 .
```

In the last step bound $`G_i^2 y_i^2`$ by $`C G_i^2+2G_i^2 u_i^2`$ and use (7)–(8). On the exceptional event $`\|G\|_\infty\le C n^3`$ by the shot bounds and $`\|u\|\le C\sqrt n`$ by contraction, so its contribution is negligible. This proves (9).

## The score of the full record

For a smooth field $V$ put $`\mathcal D_X V=\mathrm{div}(p_X V)/p_X`$. Integration by parts twice gives

```math
 \mathbb E_{p_X}(\mathcal D_X V)^2
 =\mathbb E_{p_X}\left[
 \sum_{i,j}\partial_i V_j\,\partial_j V_i
 - V^T(\nabla^2\log p_X)V\right].
```

For example, integrate one divergence against the other to get $`-\mathbb E_{p_X} V\cdot\nabla(\mathcal D_X V)`$, then integrate the second derivatives of $V$ once more. There are no boundary terms. With $`V=Ju`$, (8)–(9) control the first sum in expectation by $`C R_0`$. The prior log Hessian is bounded and diagonal. The first likelihood Hessian is bounded in the required direction by (7) and $`\mathbb E\|A_1u\|^2\le C R_0`$. On the exceptional event the Hessian has norm at most $`Cn^3`$ and the same polynomial bounds apply. Thus

```math
 \mathbb E(\mathcal D_X(Ju))^2\le C R_0. \qquad (10)
```

To see precisely why this suffices, differentiate the joint probability of $`X,Y`$ conditional on the revealed variables. Differentiation of the remaining prior and integration by parts using the transport identity give its score as the conditional expectation given both records of

```math
 (JH)^T G+(JH)^T\nabla\log P_2 .
```

For the part $`(Ju)^T\nabla\log P_2`$ integrate by parts against $`p_X`$ with $X$ held fixed. The resulting expression for the same score is the conditional expectation of

```math
 (JH)^T G-\mathcal D_X(Ju)+(Jy)^T\nabla\log P_2 .
```

All these identities use finite observation alphabets after capping, positive count probabilities and smooth periodic densities for fixed tape and records. No derivative of the menu rule is taken. The first term costs $`O(T_0)`$ in expected square by (6) and the fixed-list centering calculation. The second costs $`O(R_0)`$ by (10). The third costs $`O(R_0)`$ by (6) and (8) conditional first on the angles and first record for the fresh shots. Conditional Jensen and the earlier revealed-angle score bound therefore give full Fisher information at most

```math
 C(1+b+T_0\log n)
```

uniformly on the path. This proof uses the message only to limit the set over which (8) maximizes. It keeps both complete data records.

## Testing

The derivative of the square-root probability vector has Euclidean norm half the square root of Fisher information. Integrate from $`-\delta`$ to $`\delta`$, then average over the independent tape. Squared Hellinger distance, hence squared TV, is at most

```math
 C\delta^2(1+b+T_0\log n)
 \le C' K^2\left(\frac{w^2(1+b)}{N^2}
                    +\frac{(C_0+1)\log n}{w}\right).
```

The endpoint test demands squared TV above $`1/16`$. Choose $L$ large enough in $`w=L\log n`$ so that the second term including its multiplier is below $`1/32`$. This gives (5).

The log loss here comes from simultaneously controlling the first gradient and observed curvature and paying directly for the revealed coordinates. The argument leaves open a constant-scale replacement for those steps. It already distinguishes the feedback exponent from the information cost of selecting masks on the smallest-mass prior.
