# How the union must be distributed

The [two-bank threshold](banks.md) gives a minimum total. A stronger conclusion holds regardless of interleaving. If $`q=d+o(d)`$ and $`R\le(2+o(1))\ell d`$, **two different roles must each contain $`d-o(d)`$ complete available suffixes**. Only $`o(\ell d)`$ positions remain for the third role, fragments and other wiring. The two roles can vary with the length. This conclusion concerns the union. It says nothing about which role a particular execution reads.

Use the notation and model in [banks.md](banks.md#model). Let $`h_i`$ be the cap on complete suffixes in role $i$, as in [the lower bound](banks.md#lower-bound-for-arbitrary-subsets). Order the deficits $`\delta_i=d-h_i`$ so that $`\delta_1\ge\delta_2\ge\delta_3\ge1`$. Put

```math
s=\max(0,q-d),\qquad \eta=\max(0,R/\ell-2d),\qquad
\rho=1-L\,2^{d-1-a}.
```

Then $`1/(2L)\le\rho\le1/2`$ by integrality. The finite estimate is

```math
\delta_2\le 30\bigl(1+s+\eta+9\log_2(3/\rho)\bigr).
\qquad (1)
```

Indeed $`h_2+h_3\ge2d-2\delta_2`$, so at most $`\ell(\eta+2\delta_2)`$ positions lie outside those two sets of complete suffixes. In particular the asserted asymptotic follows since $`\log L=o(d)`$.

## One real experiment with three reference laws

This extends [the earlier reference comparison](https://github.com/amcnamara/research-complexity/blob/6d4db9e4ffe0c66c4eb15953ccc0f8d3b0d1abbf/programs/ppad/sprints/forced-endpoint/runs/ppad-dec28/tickets/bit-adaptive-savings/channel.md#one-change-of-measure-for-each-possible-hit) to arbitrary witness weights. Choose the three words independently and uniformly at the given common colour. Use the adverse digit simulation. Follow the negative path through all verification attempts, truncating at the budgets, termination or an undefined continuation. Draw a role independently with fixed probabilities $`w_1,w_2,w_3`$ on each **fresh** function, use its bit and replay it on any repeat. This real experiment $P$ always uses a partial rule that extends to a legal total rule. The strategy does not see the role. Let $`H_i`$ mean that a proposed name in role $i$ actually equals the input's role-$`i`$ name. If the strategy is correct, $`P(\bigcup_i H_i)=1`$. A simultaneous miss would realize the negative path on one completed print.

For analysis of one target role $i$ write $`w=w_i`$. Generate the response in three possible modes. Draw a base bit from the other two roles in proportion to their weights and let the target bit be that of role $i$. An unused base when $`w=1`$ can be fixed.

| Mode | Probability | Real output | Reference output |
| --- | --- | --- | --- |
| Base | $`\max(0,1-2w)`$ | Base bit | Base bit |
| Half | $`2\min(w,1-w)`$ | Equal mixture of target and base | Base with probability $`4/5`$, opposite otherwise |
| Target | $`\max(0,2w-1)`$ | Target bit | Fair coin |

The total real probability of using the target is $w$. This decomposition preserves the same law of the visible history for every target. The auxiliary draws have the same law in the two experiments and are invisible to the strategy. Keep them in the likelihood calculation.

Under the reference $`Q_i`$ draw a fair independent bit for each new direct digit of the target. Keep other digits real and repeat recorded values. Only the reference can give an illegal answer. It uses the same input law, but conditional on the two other words all visible history is independent of the target word. The list has length at most $L$, so $`Q_i(H_i)\le L2^{-a}`$.

## Bounding a moment instead of a typical path

Consider the likelihood ratio of the augmented real experiment to the augmented reference, including all three words. Take $`\lambda=1/8`$. At a new label, conditional on the words and past, let $Z$ be the one-step likelihood ratio. In base mode $`Z=1`$, and in target mode $`Z=2`$. In half mode it is $`5/4`$ for matching bits and equiprobably $`5/8`$ or $`5/2`$ for differing bits under the real experiment. Its conditional $\lambda$-moment in half mode is therefore at most

```math
m_*=\tfrac12\big((5/8)^\lambda+(5/2)^\lambda\big)
\lt 413/400,
```

by the geometric mean inequality and raising rational bounds to the eighth power. With $`b=2^\lambda`$ this gives

```math
\begin{aligned}
\mathbb E_P[Z^\lambda\mid\text{words, past}]
&\le\begin{cases}
1+2w(m_*-1)&w\le1/2,\\[0pt]
b-2(1-w)(b-m_*)&w\ge1/2
\end{cases}\\[0pt]
&\le 2^{\lambda K(w)},\qquad
K(w)=w-\tfrac15\min(w,1-w).
\end{aligned}
```

For the last step use $`\ln(1+x)\le x`$ at the first endpoint, and after factoring out $b$ at the other. The required comparisons are $`16(m_*-1)/\ln 2\lt4/5`$ and $`16(1-m_*/b)/\ln 2\gt6/5`$. They follow from $`b\gt1.09`$ and $`0.69\lt\ln 2\lt0.70`$. [prices.py](prices.py) uses rationals and the series for twice the inverse hyperbolic tangent at $`1/3`$.

Let $J$ denote the full likelihood ratio. Every direct target digit contributes a factor two and there are at most $`h_i`$ of them. Other reads, cached replies, proposals and decisions cost no likelihood. The per-label estimate applies for arbitrary functions of previous observations. Pad to $q$ calls with unit factors, use the deterministic bound on the read factors and iterate conditional expectations on label steps. This yields $`\mathbb E_P J^\lambda\le2^{\lambda(h_i+qK(w))}`$. By Hölder's inequality applied under $`Q_i`$ to $J$ and the hit indicator, using $`\mathbb E_{Q_i} J^{1+\lambda}=\mathbb E_P J^\lambda`$,

```math
P(H_i)\le\big(L2^{h_i-a+qK(w_i)}\big)^{1/9}.
\qquad (2)
```

If $`w_i=0`$, the label factors are one and $`J\le2^{h_i}`$ on every path. Use the sharper $`P(H_i)\le L2^{h_i-a}\le1-\rho`$.

## Choosing the weights

Keep the largest two deficits. Include the third as well if $`6\delta_3\ge\delta_2`$. Write $E$ for the omitted deficit or zero if all were kept. Let $D$ be the sum of kept deficits, and set $`w_i=\delta_i/D`$ on the kept roles and zero otherwise. The union implies $`D+E\ge d-\eta`$, so $`q-D\le s+\eta+E`$. For a kept role,

```math
\begin{aligned}
qK(w_i)
&\le D K(w_i)+s+\eta+E\\[0pt]
&=\delta_i-\tfrac15\min(\delta_i,D-\delta_i)+s+\eta+E\\[0pt]
&\le\delta_i-\delta_2/30+s+\eta .
\end{aligned}
```

With three kept deficits the minimum is at least $`\delta_2/6`$. With two kept deficits the minimum is $`\delta_2`$ and $`E\lt\delta_2/6`$. Since $`\log_2 L\lt a-d+1`$, violation of (1) would make (2) strictly less than $`\rho/3`$ for each kept role. Their union has probability below $\rho$, and there is at most one omitted role with hit probability at most $`1-\rho`$. This contradicts guaranteed success and proves (1).

The experiment is a proof device for the exact deterministic model. One cannot choose different real witness distributions after seeing which roles were inspected. No independence of different label bits on the same word has been assumed.
