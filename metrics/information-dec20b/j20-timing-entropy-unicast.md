# Private Shannon estimation with a separate instruction for each user

TIMING · `j20-timing-entropy-unicast` · 21 December 2026 UTC · start `aeda01f7e`. Hand proof with partial Lean and exact finite controls. Independent verification and priority open.

**The full interactive risk requires and suffices with order $`nS`$ server bits.** For intermediate budgets the improvement is linear in the average number of bits per user until saturation. Repeating a high-precision common announcement to each user is unnecessary. Independent one-bit rounding per coefficient suffices because the repeated answers average out that randomness.

## Model and result

Let $`d=S-1`$, $`\alpha=1/2`$, $`N=n\alpha^2`$ and $`A_0 S\le\log N\le B_0 S`$ for fixed positive constants. There are $n$ fresh users, one independent sample each from an unknown law $p$ on $`\{0,\ldots,d\}`$. The server estimates Shannon entropy $`H(p)=-\sum_i p_i\log p_i`$ with natural logs and the usual continuous convention at zero.

Predetermine a fixed order and a bit cap for each user. The server may use all preceding replies and its random coins to send one individual instruction to the next user. That user sees only the instruction, identity and data-independent public tape in addition to its own sample and independent private randomness. Every resulting reply channel must have event probabilities within a factor $`e^\alpha`$ across letters for each allowed setting. The server retains the replies. Reply lengths, independent randomness and computation are free. Nobody obtains information from timing, silence, ordering, user selection or other users' traffic. All instruction framing is charged. There is no broadcast.

Let $`\mathcal R_B`$ be the infimum of the worst-law mean squared error over these procedures, including choice of caps with sum at most $B$. Uniformly for nonnegative budgets as $S$ grows,

```math
 \mathcal R_B\asymp_{A_0,B_0}
 \frac{\log^2 N}{N}\left(1+\frac{d}{1+B/n}\right).
 \qquad (1)
```

The lower bound also works for a worst-path total or a worst-law expected total of actual instruction lengths within finite individual caps. The upper bound uses fixed lengths. A poor prescribed allocation need not achieve (1). In fact the lower bound discounts each instruction beyond $d$ bits.

Compare the [common broadcast `46945a662`](j20-value-entropy-broadcast.md), [checked at `86b2e5e57`](j20-check-entropy-broadcast.md), and the [serial public version `de60d37ac`](j20-timing-serial-broadcast.md). There order $`S\log S`$ bits sent once to all suffice and are necessary. Here each copy costs separately. The fully interactive risk in this regime is of order $`\log^2 N/N`$ by the [sequential comparison](j20-value-entropy-interaction.md). Dividing (1) by that rate explains the threshold.

## Upper bound by independently rounding the linear query

Use [VALUE's pilot and corrections, (4)](j20-value-entropy-interaction.md#upper-bound-by-querying-one-linear-term), as summarized in [the broadcast proof](j20-value-entropy-broadcast.md#upper-bound-by-rounding-differences). This imports the following precise guarantee. A fixed collection of private nonadaptive reports determines pilot coefficients $`|c_i|\le D=O(\log N)`$ and a correction estimating $`H(p)-\sum_i p_i c_i`$ to root mean squared error $`O(S/(\sqrt N(\log S)^{3/2}))`$. The correction can use further fixed batches. A vector estimate $`V_1`$ from those reports independent of the pilot has mean $p$ and covariance at most $`320I/N`$. There are $`\lfloor n/10\rfloor`$ reserved fresh users after the pilot. The required $`N\ge S^2\log S`$ holds eventually. The correction error is $`O(\log N/\sqrt N)`$ here.

For $`B\lt n`$, add $`c^\top V_1`$ with no instructions. Its conditional variance is at most $`320 S D^2/N`$. Sharing reports with the correction is harmless by the triangle inequality for root mean squared error.

For $`B\ge n`$, assign $d$ bits to each of the first $`m=\min\{\lfloor B/d\rfloor,\lfloor n/10\rfloor\}`$ reserved users, zero elsewhere. Conditional on the pilot, independently for each selected user, send a vector of independent signs with

```math
 \mathbb E[Z_i\mid c]=(c_i-c_0)/(2D),\qquad 1\le i\le d .
```

Set $`Z_0=0`$ without transmitting it. A user with letter $i$ returns a single sign $Y$ of conditional mean $`\alpha Z_i/4`$. The worst likelihood ratio is at most $`9/7\le e^{1/2}`$ even conditional on the full instruction. Conditional on the pilot alone, averaging over the new signs, data and private replies gives

```math
 \mathbb E[c_0+(8D/\alpha)Y\mid c]=\sum_i p_i c_i,
 \qquad
 \mathrm{Var}(c_0+(8D/\alpha)\overline Y\mid c)
 \le \frac{64D^2}{m\alpha^2}.
```

Since $`m\gtrsim\min(B/d,n)`$, the averaged estimate and the correction give (1). Rounding just once and copying the result would leave a shared error term in the conditional variance.

## Lower bound by a scalar perturbation with a random direction

Freeze the public tape and the server's independent randomization. Leave all users' private randomness inside their channels. Use a prior independent of the frozen coins. Let $`\sigma_i`$ be independent uniform signs, and draw an independent $u$ on $`[-1,1]`$ with density $`\rho(u)=15(1-u^2)^2/16`$. Take

```math
 g_i=(3+\sigma_i)/16,\qquad
 p_i=N^{-g_i}+u\sigma_i/\sqrt n\quad(1\le i\le d),\qquad
 p_0=1-\sum_{i=1}^d p_i,\qquad F=\sqrt n\,H(p)/\log N .
```

This one-dimensional path for each sign vector is inside the simplex for large $S$. Indeed the perturbations are relatively $`O(N^{-1/4})`$ and the total small-cell mass is $`O(dN^{-1/8})`$. Uniformly,

```math
 \partial_u F=\sum_{i=1}^d \sigma_i\frac{\log p_0-\log p_i}{\log N}
 =\sum_{i=1}^d \sigma_i g_i+o(d),
 \qquad \mathbb E\partial_u F\ge d/32 .
 \qquad (2)
```

The mean of each $`\sigma_i g_i`$ is $`1/16`$. We can disclose the signs to the final estimator for analysis. They are unavailable for designing the menus. Only data-dependent instructions can choose from each user's menu.

### Information at one user

For user $t$ and any possible instruction $w$, let $Q$ be that reply channel's row on zero, and put $`v_i=dQ_i/dQ-1`$ for rows on other letters. Privacy implies $`|v_i|\le1`$ and the actual density $`r=1+\sum_{i=1}^d p_i v_i`$ lies between $`1/2`$ and two. Define its design energy in the sign direction by

```math
 C_{t,w}(\sigma)=\int (\sigma^\top v)^2\,dQ\le d^2 .
```

Conditional on the past, parameters and coins fixed above, the chosen instruction $`W_t`$ is fixed and the sample is fresh. The derivative of the log density in $u$ is $`\sigma^\top v/(\sqrt n\,r)`$. It has conditional mean zero and conditional second moment at most $`2C_{t,W_t}(\sigma)/n`$ by integrating against $`r\,dQ`$. The prior score has second moment $`\int \rho'(u)^2/\rho(u)\,du=10`$. Thus for the joint score $J$ of prior and replies conditional on the signs and frozen coins,

```math
 \mathbb E J^2\le 10+\frac2n\sum_{t=1}^n \mathbb E C_{t,W_t}(\sigma).
 \qquad (3)
```

This uses orthogonality by conditioning on the later user's past. In particular it does not condition on future instructions. At fixed replies the path of instructions is independent of the parameter used to evaluate likelihoods. A common reference can run the same server with letter-zero rows at each step. The finite sets of possible instructions and finite input alphabet allow these densities for arbitrary measurable reply spaces.

### A separate selection price at each user

For any fixed instruction, Jensen over $Q$ followed by a standard normal $Z$ independent of the signs gives

```math
 \begin{aligned}
 \mathbb E_\sigma e^{C_{t,w}(\sigma)/(4d)}
 &\le \int \mathbb E_{\sigma,Z}\exp\left(\frac{Z\sigma^\top v}{\sqrt{2d}}\right)dQ \\[0pt]
 &\le \mathbb E_Z e^{Z^2/4}=\sqrt2 .
 \end{aligned}
```

The second line uses $`\cosh x\le e^{x^2/2}`$ and $`\|v\|_2^2\le d`$. Write $`|w|`$ for the bit length and let

```math
 R_t(\sigma)=\max\left\{0,\max_w\left[\frac{C_{t,w}(\sigma)}{4d}-2|w|\right]\right\}.
```

There are at most $`2^j`$ strings of length $j$ at this user, irrespective of the number of transcripts that could select one. By bounding a maximum by a sum after exponentiating,

```math
 \mathbb E R_t\le\log\mathbb E e^{R_t}
 \le \log\left(1+\sqrt2\sum_{j\ge0}2^j e^{-2j}\right)\le2.
```

For every realization, including any adaptive choice of instruction,

```math
 C_{t,W_t}(\sigma)\le4d\big(R_t(\sigma)+2\min\{|W_t|,d\}\big).
 \qquad (4)
```

For long instructions this follows directly from the bound $`d^2`$. For short ones it is the definition of $`R_t`$. Each $`R_t`$ uses a fixed list given only the independent coins and identity. Even if a user is sent an expensive instruction only when its energy is unusually high, the bound holds. Revealing preceding replies to users could make this list depend on the data even at zero cost, invalidating precisely this step.

### From scores to risk

Restore the coin average. Write $`k=n^{-1}\sum_t\mathbb E\min\{|W_t|,d\}`$, so $`k\le\min\{B/n,d\}`$ for any of the three total budget conventions. Equations (3)–(4) give $`\mathbb E J^2\le10+16d(1+k)\le26d(1+k)`$. Clip the original estimator to $`[0,\log S]`$ and let $T$ denote its rescaling as for $F$. At fixed transcript, signs and coins, $T$ is independent of the parameter in the likelihood. Integration by parts in $u$ gives

```math
 \mathbb E[(T-F)J]=\mathbb E\partial_u F,\qquad
 \mathbb E(T-F)^2\ge\frac{d}{26624(1+k)}.
```

The boundary term vanishes by the prior density. For each fixed problem size the likelihood factors are bounded affine functions of $u$, and the entropy derivative is bounded throughout this prior, justifying the integration. The inequality follows from (2) and Cauchy–Schwarz. Since $`d/(1+k)\ge d/(1+d)\ge1/2`$ and $`n=4N`$, undoing the scaling proves (1). It also shows that if only $`o(n)`$ users receive nonempty instructions then full risk is impossible regardless of how many bits they receive.

## Prior comparison and verification

I knew the [earlier source comparison `1f92ee753`](j20-timing-feedback-status.md) and serial result. Before testing I predicted an order $`nS`$ threshold from selected channel energies, with large expenditures concentrated on few users as a stress test. The scalar sign perturbation replaces the continuous cube used for a common header. Local and primary searches included private Shannon estimation, server-to-user bits, interactive channels, downlink cost and adaptive selection.

* [Barnes, Chen and Özgür, v1, (9)](https://arxiv.org/pdf/2005.10783v1#page=10) supply the conditional Fisher chain rule. [Chen and Özgür, v2, §3.1](https://arxiv.org/pdf/2402.01895v2#page=6) charge client messages or writes on a public blackboard. That communication resource permits a user to see a history which is hidden here.
* [Russo and Zou, v3, Proposition 9](https://arxiv.org/pdf/1511.05219v3#page=13) and [Jiao, Han and Weissman, v2, Theorem 2](https://arxiv.org/pdf/1612.05845v2#page=2) bound adaptive selection bias by information using exponential moments. The length-weighted maximum is an elementary specialization of this principle. The particular scalar derivative and how per-user selection enters (3) are essential to the wire comparison.
* [Issartel, v1, Corollary 3](https://arxiv.org/pdf/2611.25063v1#page=12) treats independent reports. The price in (1) concerns adaptive individualized queries with unrestricted private replies. I found no matching prior statement. The upper bound depends on the earlier pilot and correction estimate. No conclusion is drawn about interaction with repeated users, unequal privacy budgets or jointly visible histories.

[Python](j20-timing-entropy-unicast.py) checks 20,476 sign directions across menus, rare and concentrated spending controls, 508 randomized instruction and reply pairs and 3,844 adaptive transcript prefixes by rational arithmetic. [Lean](j20-timing-entropy-unicast.lean) verifies (4) from the two scalar bounds, the conditional score increment for a finite row, and the last scalar risk implication at trust zero with standard axioms. The selection estimate, van Trees argument and statistical transfer are hand proofs. Reopen on a failure of a parent estimate, a free data-dependent signal outside the specified menu, or a prior matching the costs.

```sh
python3.13 -B metrics/information-dec20b/j20-timing-entropy-unicast.py
p="$PWD/metrics/information-dec20b/j20-timing-entropy-unicast.lean"
(cd "$HOME/Workspace/math" && "$HOME/.elan/bin/lake" env lean --trust=0 -DwarningAsError=true "$p")
```
