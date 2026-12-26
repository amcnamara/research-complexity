# Small thresholds lose sign information even after a full-count prefix

MIX · cr-single-setting · [partition](../../../../../../OBLIGATIONS.md) · candidate hand proof

Take the [same experiment](../cr-fixed-sensor/README.md#exact-comparison) at `601ed49db6e15160d7b17e94aabb261c13238d3d` with ten cells, $`T=\lfloor\sqrt n\rfloor`$ and fixed $`0\lt\varepsilon\le 1/4096`$. Give the blind experimenter both **full** counts. After disclosure allow even both counts clipped at $h$, which determine all threshold bits up to and including $h$. Charge $t$ once for each shot. Let $X$ and $Y$ be the worst expected blind and additional durations.

## A single hidden sign

Use [the two-site construction](../cr-click/lower.md#two-physical-sites-per-swap) at `22bb1ca30db6e855e7a8ffa398ba4aa679cc9b0c` with one common fair sign $`\sigma`$ across all five cell pairs. Take $`b'=\lfloor n/10\rfloor`$ and $`N=10b'`$. In each cell pair place $`b'`$ physical pairs of active sites. Independent fair bits $`J_i`$, independent also of $`\sigma`$, assign one member of each physical pair to the first cell and the other to the second. Pad with zeros at fixed locations to balance sizes. The partition reveals $J$. The sign chooses whether all first cells have type $`+`$ or all have type $`-`$, with the opposite type in the second cells.

| Type | Mass | Damping | Efficiency |
|---|---|---|---|
| $`+`$ | $`6/(5N)`$ | 1 | $`1/2`$ |
| $`-`$ | $`4/(5N)`$ | 1 | $`3/4`$ |

Use damping one and efficiency one half on zeros. The cap holds and the masses sum to one. The union of the first cells has mass $`3/5`$ or $`2/5`$, separated by $`1/5`$. The independent fair physical orientations $`U_i=\sigma\oplus J_i`$ determine the whole input. Only $U$ can influence observations before disclosure. The entire assignment precedes drawing the independent policy tape.

For $`v=t/n`$, the two intensities satisfy $`q_{\pm,t}\asymp v`$ and $`|q_{+,t}-q_{-,t}|\le Cv^2`$. Indeed, write $`a=4(\arcsin\sqrt p)^2=4p+O(p^2)`$. For these masses $`0\lt a\lt1/4`$ for large $n$, so the two positive decay rates give $`0\lt Z\le1`$ as in [the large threshold calculation](large.md#what-a-shot-can-resolve). Integrating yields $`1-Z(s)=a\int_0^s(1-e^{-(s-u)})Z(u)\,du\le as`$. Substitution back gives

```math
           q_t=2\eta p(t-1+e^{-t})+O(v^2)
```

uniformly as $`1\le t\le T`$. The two values of $`\eta p`$ coincide and $`t-1+e^{-t}\asymp t`$ here.

## Before disclosure

Condition throughout on the policy tape, averaging costs over it. Equivalently include that tape in the blind record $P$. Write $S$ for the subsequent record. Begin with a finite shot horizon, padding after termination. Supply $J$ to the final test even if disclosure is later than this horizon. Include all actions, times, requests for disclosure and stopping decisions. Blindness and initial independence give

```math
 I(\sigma;P\mid J)\le I(\sigma,J;P)=I(U;P)
 \le \sum_i I(U_i;P\mid U_{-i}).
```

The last inequality expands by chain rule and uses independence to add the remaining coordinates to the conditioning. All information is in nats.

At one common history a pool with $`k\gt0`$ active sites has mean comparable to $kv$. Flipping one physical orientation changes its mean by at most $`Cv^2`$. For positive means $`a,b`$ the Poisson KL from $a$ to $b$ is at most $`(a-b)^2/b`$ by the log tangent. Thus each affected orientation costs at most $`Cv^3/k`$ and at most $k$ orientations affect the pool. A pool with no active sites costs zero. The bound holds in either direction. The two independent outputs together cost at most $`Cv^3`$ summed over orientations.

Indeed, conditional on the other orientations and the history, convexity of KL in its second input bounds information by the average KL to an independent posterior draw of the one remaining bit. After this bound the expectation is over the **actual** orientation and blind history for every summand. Thus the same chosen mask can be used for the sum over $i$, regardless of how much the history revealed. Chain rule and $`t^3\le T^2t`$ give $`I(\sigma;P\mid J)\le C T^2 X/n^3`$.

## After disclosure

Adopt the [stopped arrival inequality, (2)](../../reports/2026-12-26-085058-censoring.md#one-history-for-both-obstructions) at `3adbd96552af9f60f833510b854afe77b10ba00f`, also used in [the steering bound](../cr-steered-threshold/lower.md#expected-duration-and-adaptive-histories) at `a472c4abec2dcd8d97bfd817559db5a9212f7ee7`. For completeness, reveal a Poisson process of rate $a$ up to $`\tau`$, the earlier of time one and arrival number $h$. This determines the clipped count. Its log likelihood ratio against rate $b$ is $`N_\tau\log(a/b)-(a-b)\tau`$ by the arrival densities including any terminal wait. The compensated count martingale at this bounded stop gives $`\mathbb E_a N_\tau=a\mathbb E_a\tau\le h`$. Therefore by data processing

```math
 D(\mathrm{Pois}(a)\wedge h\ \Vert\ \mathrm{Pois}(b)\wedge h)
       \le \frac{(a-b)^2}{b}\min\{1,h/a\}.                            \qquad (7)
```

With $J$ given, a sign flip changes the mean of a pool by at most $`Ckv^2`$. Both means are comparable to $kv$ for $`k\gt0`$. Using the $`h/a`$ term bounds the cost by $`Chv^2`$ **even for an arbitrarily chosen background**. Apply posterior convexity now to the common sign conditional on the swaps, blind record and previous suffix history. Sum over both pools and over the actual shots. Since $`t^2\le Tt`$,

```math
 \begin{aligned}
 I(\sigma;P,S,J)
 &\le C\left(T^2 X/n^3+hTY/n^2\right)\\[0pt]
 &\le C\left(X/n^2+hY/n^{3/2}\right).                             \qquad (8)
 \end{aligned}
```

Here $`\sigma`$ and $J$ are initially independent. The padding, stopping and disclosure decisions contain no further information given the tape and the corresponding histories. For finite expected durations the probability of exceeding a horizon of $L$ shots is at most $`(X+Y)/L`$. Hence the same testing bounds pass to the stopped record as $L$ grows, or take the increasing limit of finite records in (8).

For $`X\le n^{7/4}`$ and $`Y\le c n^{3/2}/h`$ with a small absolute $c$ and large $n$, (8) is at most $`1/128`$. Pinsker bounds the TV of the two sign laws by $`\sqrt{2I}\le1/8`$ since each is compared with their half mixture. Even the best sign test then errs with probability at least $`7/16`$, inconsistent with a successful joint report. We obtain

```math
                       Y\gtrsim n^{3/2}/h.                          \qquad (9)
```

This step makes no assumption on the availability of accurate blind calibration. Even exact knowledge of the two possible response curves and which sites are paired can be granted in the prior. The orientations remain hidden before disclosure.
