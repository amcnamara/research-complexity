# Sharing one comparison between both choices of fixed bank

**Sharper explicit upper bound.** For $`p\ge2,m\ge1`$, a single signed graph of $`pm^2+O(D)`$ physical binary maxima computes a positively homogeneous convex majorant of projected support, agreeing in open neighborhoods of all prescribed test rays. No supplied graph is used. This halves the leading term from the [two-copy construction](completion.md) with direct products. At $`p=m`$ the order is still cubic. The benefit of the two-copy result is that it also accepts a possible cheaper general routine for (8).

Use the notation and inactive-selector branch $`G_0`$ of [§1](completion.md). At each label retain the convex target (9) with a larger coefficient in its guard,

```math
 J_*=C-(u+v)/2+(m+3)H,\qquad
 G^*_j=a_j+\max(J_*,f),\qquad G^*=\max(G_0,G^*_1,\ldots,G^*_p).
```

The proof of convexity, containment and strict slack of the guard at every test is unchanged since $`H=0`$ there. This also shows why the graph need only compute $f$ when the guard can lose. At a single positive unit mixed price with all other prices zero, $`G^*=m+3`$ and $`h_P=1`$.

## 1. One table feeding both banks

Recall $`H=\|Z\|_1`$, $`x=\lambda^X+b_j^X`$, $`y=\lambda^Y+b_j^Y`$. Suppress the label in the formulas. Define

```math
\begin{aligned}
 \sigma(w)&=\min(H,[w-(m+1)H]_+)-\min(H,[-w-(m+1)H]_+),\\[0pt]
 \alpha_a&=\sigma(x_a),\qquad \beta_b=\sigma(y_b),\\[0pt]
 V_{ab}&=[Z_{ab}+\alpha_a+\beta_b]_+-[\alpha_a]_+-[\beta_b]_+,\\[0pt]
 F&=\sum_a[x_a+\sum_b V_{ab}]_+ +\sum_b[y_b+\sum_a V_{ab}]_+-\sum_{a,b}V_{ab}.
\end{aligned}\qquad (14)
```

Pay once for $`[Z_{ab}+\alpha_a+\beta_b]_+`$ per label and table entry. All subtracted terms in $V$ are shared along a row or a column, and both bank sums use the very same $V$. The remaining fields, signals, positive parts, norms, minima, guards and final maximum together cost $`O(p^2+pm+m^2)`$. We prove the identity

```math
 \max(J_*,F)=\max(J_*,f). \qquad (15)
```

## 2. Cancellation at opposite signs

Let $`q_a,r_b`$ be the selected bits in the two shifted positive parts of $F$, choosing either bit at ties. For each edge write $`z=Z_{ab}`$, $`\alpha=\alpha_a`$, $`\beta=\beta_b`$ and $`V=V_{ab}`$. At $`z=0`$ with the signals held fixed, the formula for $V$ gives zero at like signs and $`-\min(|\alpha|,|\beta|)`$ at opposite signs. Therefore $`|V|\le H+|z|`$. Every row and column has total absolute shift at most $`(m+1)H`$. Whenever a signal is nonzero, its unshifted field strictly exceeds that threshold in magnitude. The selected bit then agrees with the sign of the signal. A zero signal is compatible with either bit.

After expanding the positive parts, the coefficient of $`V_{ab}`$ in $F$ is $`q_a+r_b-1`$. Opposite selected bits therefore remove the contribution, even when the shift has large magnitude. For two zero bits both signals are nonpositive, so $`V\ge0`$ and the contribution is nonpositive. For two one bits both signals are nonnegative and $`V=\max(z,-\alpha-\beta)\le|z|`$. It follows that $`F\le C+H`$ everywhere.

Now assume $`H\gt0`$ and $`u=\min_a|x_a|\ge(m+2)H`$. Every $`\alpha_a`$ is saturated at $H$ or $`-H`$, and $q$ is the optimal first word for every second word in the true problem. The actual mixed contribution to any field has magnitude at most $H$. For any selected $`r_b`$ we have

```math
 (q_a+r_b-1)V_{ab}=q_a r_b Z_{ab}.
```

For equal positive bits the shift is exactly $z$, since $`\alpha=H`$ and $`\beta\ge0`$. For equal zero bits it is exactly zero since $`\alpha=-H`$ and $`\beta\le0`$. For opposite bits both sides vanish.

It remains to ensure that the selected second word is optimal for $q$. At nonzero $`\beta_b`$ the field dominates even the true column shift, so its sign is correct. At zero $`\beta_b`$ we have $`V_{ab}=q_a Z_{ab}`$ on the entire column by saturation, hence the shifted field is the true field. Thus $`F=f`$ including at ties. The argument with the banks interchanged applies if $`v\ge(m+2)H`$. If neither condition holds then $`J_*\ge C+H`$, which bounds both $F$ and $f$. At zero height $`F=f=C`$ directly. This proves (15).

## 3. Precision of the comparison

On probes choosing $X$ for every label, set the second fields to zero. The column sums of (14) are simultaneous partial products as in (3) for every sufficiently small $H$. Indeed on each binary row $`x=2q-1`$ is saturated and $`\beta=0`$, irrespective of the other labels. Restrict to a small positive constant $H$ within one open sign orthant. This leaves table dimension $`m^2-1`$. Those column sums then have one scalar table direction per edge, with arbitrary pure flag processing permitted. The [direction bound](directions.md) forces at least $`p(m^2-1)`$ maxima for that interface. The construction matches its leading term. A graph computing the scalar majorant by a different interface need not give access to these sums.

## 4. Checks

[Shared.lean](Shared.lean) checks the edge magnitude bound, the exact payment for a saturated signal and the universal upper estimate for aligned bits. Its three axiom reports contain only `propext`, `Classical.choice` and `Quot.sound`. The row and column sum bounds, optimal response and assembly are hand proofs. Use the [Lean command](proof.md) with `Shared.lean`.

[shared.py](shared.py) compares with exhaustive binary scores using exact integers on 45,459 single-label inputs. It covers zero tables, the two signal thresholds, partial saturation, both signs and ties. All 22,717 inputs meeting a full margin condition gave the exact value before the guard. On 1,994 inputs the unguarded value differed from support. Equation (15) held in every case. The maximum of the active scores also agreed with the support at 1,696 full test centers or perturbations. The checks of [the inactive piece](majorant.py) apply without change. Run `python3 -B shared.py` here.
