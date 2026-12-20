# One experiment approximates the price of the prefix examples

**VALUE · i20-value-relative · 20 December 2026 · seat 3.** Start `02e1ef611`. Fix the announced-pair criterion of [`028c60768`](i20-value-subsets.md), checked at [`445f7a961`](i20-check-subsets.md). Observation and baseline are constant. One message precedes any announced pair, with unlimited independent shared bits and private randomness. The pair must approximate independent alternative rows in limiting TV $`2/5`$ uniformly over inputs and positions. Each branch uses independent one-site records and an arbitrary joint pair decoder. Charge the largest branch mutual information at each prior and test row TV after mixing, both with arbitrarily small slack.

Write $R$ for the operational price and $`R_1`$ for the price with a single branch in this criterion, both after worst-prior optimization. If $`R=0`$, a full-support prior and Pinsker give one input-independent pair center at TV at most $`2/5`$. Indeed replace each record by an independent draw of its branch marginal. For each state the TV change per record is at most the square root of the branch information times $`\ln 2`$ divided by twice the prior mass, all under the square root. Pass to a subsequence of the mixed pair laws. The limiting center can be drawn with a constant record and one branch. Hence $`R_1=0`$ in that case.

## Positive prices on the graded family

For the [prefix construction](i20-value-noside.md) `7e73cddd3`, [checked](i20-check-noside.md) at `744cd6911`, every $`m\ge2`$ satisfies

```math
(1-h-20t)L\le R\le L,\qquad
R_1\le (1+(1-h)/(4m))L\lt(1+1/(3m))R .
```

Thus the family requires at least $m$ shared choices at optimum yet one choice suffices for **any fixed fractional price increase** for all sufficiently large $m$. The TV tolerance stays fixed. This differs from [`5a91e0659`](i20-value-slack-lists.md), which allows additional TV at unchanged price. Neither argument establishes an unrestricted relative approximation.

Use the parameters of `7e73cddd3` (1)–(3). The state is a binary string, and the target reports one true prefix with label drawn independently of the state. The low labels $`A_i`$ have masses $`u a_i`$ and normalized lengths $`d_i=(i-1)/(4m)`$. The high labels $`B_i`$ have masses $`(1-u)b_i`$ and normalized lengths $`c_i=d_i+(1-d_i)/h`$. Multiply lengths by $L$ and round down. Use the same notation for labels and their probabilities.

### One branch

Select $`A_m`$ with probability $`1-h`$ and $`B_{m-1}`$ otherwise. Send the choice and its true prefix in the auxiliary. The mutual information at every prior is at most the expected prefix length, bounded by

```math
L((1-h)d_m+h c_{m-1})=L(1+(1-h)/(4m)).
```

On two low choices sample the two target low labels independently conditional on low, and shorten both available prefixes accordingly. The supply $`(1-h)^2`$ exceeds the required $`u^2`$. On mixed choices output the available labels directly, in either order. Their mass per order fits because

```math
A_m B_{m-1}=p\lambda_{m-1}/t\gt p\gt h(1-h).
```

Use arbitrary outputs on two highs. This covers at least $`u^2+2h(1-h)\gt3/5`$ on every state pair. The ability to use a neighboring low and high index removes the need for shared choices.

### Lower bound against all designs

Take uniform input strings and let $`r=R/L\le1`$ by the parent code. In the criterion take slacks below $`ht`$ and one bit. Use [the posterior length and score argument](i20-value-noside.md#charging-arbitrary-records-to-prefix-lengths) of `7e73cddd3` with the actual rate cap. In each branch the longest true prefix of posterior probability at least $`2^{-tL}`$ has mean normalized length at most $`r+2t`$ by support counting. A joint decoder correctly exceeding one of the two levels costs at most $`2ht`$ in probability.

Write $H$ for the high-level probability, and $P$ for the chance that an independent low index is smaller than a high index under their conditional laws, with any choice on null categories. We have $`H\le2h\lt1/10`$. Denote the low lengths averaged against the two index laws by $`d_\alpha,d_\beta`$. Then

```math
(H-h)(1-d_\beta)/h\le r-1+2t+(1-H)(d_\beta-d_\alpha)
\le r-1+2t+P/4 .
```

Since $`r\le1`$ and $`3/4\le1-d_\beta\le1`$, this gives $`H-h\le h(r-1+4t+P/3)`$.

Score one on two high levels or a mixed pair whose low index is at least the high index. This is increasing in both lengths. By the target score test in `7e73cddd3`, some branch must satisfy

```math
s=2H-H^2-2H(1-H)P\ge2p-z-2J-3ht\ge 2h-2h^2-12ht ,
```

where $`p\gt h(1-h)`$, $`z\lt ht`$ and $`J\le4ht`$. In particular $`H\ge h/2`$ since otherwise $`s\le h`$. Use $`2H(1-H)\ge .9h`$ and the tangent bound for $`2H-H^2`$ at $h$. The crossing term absorbs the positive $P$ term and $`2(1-h)\ge1`$ gives

```math
s\le2h-h^2+h(r-1)+8ht .
```

Comparison gives $`r\ge1-h-20t`$. Finally $`h\le5mt`$ and $`t=1/(10^6m^4)`$ imply $`(1+1/(3m))(h+20t)\lt1/(12m)`$, giving the claimed strict ratio.

## Verification and remaining test

[Python](i20-value-relative-prefix.py) via `python3.13 -B metrics/information-dec20/i20-value-relative-prefix.py` replays the original rational parameters for $`m=2,3,4,8,16,32`$, checks the new mixed and low cells and the relative margins. [Lean](i20-value-relative-prefix.lean) with project Mathlib, `--trust=0 -DwarningAsError=true` checks `near` and `upgrade` using only `propext`, `Classical.choice` and `Quot.sound`. The operational and posterior steps are by hand. Author checks only.

The neighboring replacement uses the large mass on the forward crossing and the ability to shorten the longest low prefix to any low label. Incomparable low labels can obstruct that shortening. The unrestricted support question remains open in this checkpoint.
