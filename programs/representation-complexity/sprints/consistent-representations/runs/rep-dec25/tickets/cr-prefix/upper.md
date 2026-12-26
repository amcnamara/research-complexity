# One prefix and a final round of weighted counts

Use the [two budgets](lower.md#model-and-notation) and the [physical split](calibration.md#split-by-two-observable-ratios). Let $`\mathcal P`$ denote summation into the disclosed cells. We will construct a single signed cell vector of expected total absolute error at most $`\tau\varepsilon`$ from $`\mathcal Pp`$ for any fixed small $`\tau\gt0`$. Constants below may depend on this fixed target. No choice depends on the unknown input.

## The individual part

At every label take $M$ independent duration-one shots isolating the label. For each hit buy the [randomized calibration](calibration.md#an-unbiased-coefficient-after-a-hit). A miss contributes zero to every estimate. Write $I$ for a trial's hit indicator. Let $`V_i`$ average $`I\widehat G`$ over this site's $M$ trials. These estimates are independent across sites and

```math
 \mathbb E V_i=(1-\chi_i)p_i,\qquad
 \mathrm{Var}(V_i)\le C p_i/M.
```

For zero masses interpret both targets as zero. The sum of cell variances after aggregation is at most $`C/M`$. Therefore the expected total absolute error is at most $`C\sqrt{d/M}`$. We always take $`M\ge C_\tau d/\varepsilon^2`$ with a sufficiently large constant. No step so far uses the partition.

## Usual range, including all tolerances down to the inverse cube

First assume $`\varepsilon\ge n^{-3}`$. On **the same hits** also obtain $`\widehat F`$ and, independently of the calibration, two fresh geometric waits $`K_1,K_2`$ for a duration-one singleton hit. Count the success trial and stop each wait at $`N=\lceil P/u\rceil`$, where $P$ is a large fixed constant. Define

```math
 Z_i=\frac{1}{M T^2}\sum_{\text{trials at }i} I\widehat F K_1 K_2,\quad
 W=\frac{R(1+M u)}{M T^2 u^2},\quad
 Z_i'=\max(-W,\min(W,Z_i)).
```

Here $R$ is fixed after $P$. Equation (6) in the calibration argument charges this entire prefix, including repeated hits, both coefficients and waits, at most $`C n M`$ in worst expectation. We can store the resulting numbers. Neither the number of hits at a label nor the distribution of masses among the cells needs an estimate.

### Accuracy before clipping

Suppress the site index. For $`p\gt0`$, $`\mathbb E K_j=[1-(1-q)^N]/q`$. The slow part of $D$ satisfies

```math
 \eta J\,\mathbb E Z=\chi p [1-(1-q)^N]^2 .
```

In particular the normalization uses the actual hit probability twice through independent waiting times. The attenuation costs at most $`2p e^{-cP p/u}\le C u/P`$ in absolute expectation bias. The transient contributes at most $`C n^{-6}/T^2`$ per site by (4) and $`|\mathbb E Z|\le C/(T^2 q)`$. These deterministic biases total at most $`C\varepsilon/P+o(\varepsilon)`$ uniformly in this range. This calculation concerns the means. Taking absolute errors separately inside every random calibration would lose the gain.

Write $`h=p+u`$. For either wait the first and second moments are at most $`C_P/h`$ and $`C_P/h^2`$ by combining the cap with geometric moments. By independence and the bounded second moment of $`\widehat F`$,

```math
 \mathbb E|Z|\le C_P p/(T^2h^2),\quad
 \mathrm{Var}(Z)\le C_P p/(M T^4 h^4),\quad
 |D|\le C p T^2 h . \qquad (7)
```

The last inequality uses $`u\ge n^{-4}`$ in (4). Thus $`D^2\mathrm{Var}(Z)\le C_P p/M`$. As for the individual part, independence across sites prices the expected total absolute fluctuation of $`\mathcal P(D_i Z_i)_i`$ by $`C_P\sqrt{d/M}`$. There is no independence assumption between the two parts. We add their absolute errors.

### Why clipping a label's total weight is affordable

Take $R$ large enough for $`|\mathbb E Z|\le W/2`$ by (7). On clipping, $`|Z-\mathbb E Z|\ge W/2`$ and $`|Z-Z'|\le|Z-\mathbb E Z|`$. Hence

```math
 |D|\,\mathbb E|Z-Z'|
 \le 2|D|\mathrm{Var}(Z)/W
 \le \frac{C_P u^2p^2}{R h^3}
 \le C_P u/R . \qquad (8)
```

This applies even to labels hit many times. Summing gives the desired small error for large $R$. We also have $`\sum_i p_i\mathbb E |Z_i'|\le C_P n/T^2`$.

### The only measurements that must see the cells

Given the prefix, in each cell use the [signed mask procedure](../cr-early/acquisition.md#common-physical-facts-and-a-way-to-weight-a-count) at each of $`\ell,2\ell,3\ell`$. Independently include a label of the indicated sign with probability $`|Z_i'|/W`$. Multiply the signed difference of fresh counts by $W$, and combine the three durations as for $D$. Skip empty masks at zero cost. Nonempty masks are proper subsets of the sites. Repeat independently $`N_*`$ times per cell and average, with

```math
 N_*=\left\lceil C_\tau d W n/(T\varepsilon^2)\right\rceil .
```

The conditional mean is exactly $`\mathcal P(D_i Z_i')_i`$. Each included-hit indicator is Bernoulli when the fresh mask and shot are averaged together. The expected sum of conditional cell variances is therefore at most

```math
 \frac{C W T}{N_*}\sum_i p_i\mathbb E |Z_i'|
 \le \frac{C_P W n}{T N_*}.
```

This prices the last error by Cauchy–Schwarz. Take $P$, then $R$, then the multipliers in $M$ and $`N_*`$ sufficiently large for all errors together to meet the target. The additional duration is deterministically at most

```math
 C d T N_*\le C'\big(dT+L(1+1/(M u))\big). \qquad (9)
```

In particular one common prefix suffices. The smaller tolerance does not force a separate screen or normalization experiment after disclosure.

## Below the inverse cube

Now $`\varepsilon\lt n^{-3}`$. We have $`z\le\varepsilon`$, $`r\ge10/n`$, so $`H\le L`$ and $`n/(Tu^2)\le L`$ since $`z\le r^2`$. We may wait for disclosure and spend $`O(L)`$ in total. Use $`M=\lceil P/(Tu^2)\rceil`$ with $P$ large, enough for the individual part since $`1/(Tu^2)\ge d/\varepsilon^2`$. This time use the exact $`P_T`$ in (5) for the remaining part. We never divide by the small difference $D$.

At every site form independent estimates $`m_1,m_2,m_3`$ of $`q,q_2,q_T/T`$ with $M$ fresh shots at each of the first two times and $`\lceil M/T\rceil`$ at $T$ for the third, dividing the last mean by $T$. Cost is $`O(nM)`$ and all squared errors have expectation at most $`C p/M`$. Put $`v=(a,b)`$. For a small constant $`\alpha\gt0`$ discard if $`m_1\lt\alpha u`$. Otherwise set $`\widehat v=(m_2,m_3)/m_1`$. Target the conditional mean

```math
 \mu=\frac1T\left(P_T(\widehat v)+
 \nabla P_T(\widehat v)\cdot
 \frac{(q_2,q_T/T)-q\widehat v}{m_1}\right). \qquad (10)
```

Use zero on discard, including at every zero site. The unknown linear part of (10) is obtained through fresh masks below.

On acceptance with $`m_1\ge q/2`$ and positive mass, the ratio error is at most $`C\sum |e_j|/q`$, where $`e_j`$ are the three mean errors. The linear term in (10) is $`(q/m_1)\nabla P_T(\widehat v)\cdot(v-\widehat v)`$ inside the parentheses. Taylor's inequality therefore bounds absolute error from $`\chi p`$ by

```math
 \frac{C}{T}\left(\|\widehat v-v\|^2+
              \frac{|e_1|}{m_1}\|\widehat v-v\|\right).
```

For a uniform bound even at $`q\ll\alpha u`$, use $`\|\widehat v-v\|\le C\sum |e_j|/m_1`$ and $`m_1\ge\max(q/2,\alpha u)`$. The expected contribution is at most $`C/(T M\alpha u)`$. On acceptance with $`m_1\lt q/2`$ the error is at most $`C(1+q/(\alpha u))/T`$ since $`P_T`$ has bounded support and derivatives. This event requires $`q\gt2\alpha u`$ and has probability at most $`C/(M q)`$. Its contribution has the same bound. Discard costs at most $`C\alpha u+C/M`$ in expectation by separating $`q\le2\alpha u`$ and applying the same tail bound otherwise. Thus the per-site error is at most $`C u(\alpha+1/(P\alpha))`$ for $`0\lt\alpha\le1`$. Choose $`\alpha`$ small and then $P$ large.

Write $`w_{it}`$ for the coefficient on $`q_{t,i}/t`$ in (10) at $`t=1,2,T`$, zero on discard. Compact support bounds their magnitudes by $`C/(T m_1)`$ on acceptance. Thus a common ceiling is $`W_0=C/(T\alpha u)`$ and $`\sum_i p_i\mathbb E|w_{it}|\le C' n/T`$. Indeed on the good event $`p/m_1\le C`$ and the other accepted event contributes at most $`C/(M\alpha u)`$ in expectation, bounded by our parameter choices.

For each cell, time and sign use independent masks as above at rate $`|w_{it}|/W_0`$, multiply the count by $`W_0/t`$, and average $`\lceil J_0/t\rceil`$ repetitions with $`J_0=C_\tau d W_0 n/(T\varepsilon^2)`$. Add the known offsets in (10). The expected sum of conditional variances is at most $`C W_0 n/(T J_0)`$ since $`q_t\le Ctp`$. This gives the remaining accuracy by Cauchy–Schwarz at cost $`O(d(J_0+T))=O(L)`$. Including all initial measurements and the individual part still costs $`O(L)`$.

## Fitting the two budgets

For $`\varepsilon\ge n^{-3}`$ take $`M_0=\lceil A H/n\rceil`$ with a sufficiently large absolute $A$. This suffices because $`H/n\ge d/\varepsilon^2`$. We have

```math
 \frac{Ln}{u}=H^2,\qquad dT\le d/u=H^2/B\le H .
```

If $`x\le C_*H`$, ignore the prefix and run the whole procedure with $`M=M_0`$ after disclosure. The worst expected additional cost from (6) and (9) is $`O(H+L)`$. Otherwise let $`M=\lfloor x/(C_0 n)\rfloor`$, with $`C_0`$ an absolute upper bound on the multiplier in (6), and choose $`C_*`$ large enough for $`M\ge M_0`$. The first stage fits $x$. For $`x\le B`$, (9) is $`O(L+H^2/x)`$. The smaller tolerance case already fits with no blind measurements. Thus uniformly for $`0\le x\le B`$,

```math
 Y(x)\le C\max\{L,H^2/(H+x)\}. \qquad (11)
```

The expected total absolute error target implies joint accuracy. For instance take $`\tau\le1/48`$. With probability at least $`11/12`$ the vector has total absolute error at most $`\varepsilon/4`$. Clip negative entries and divide by the total, using a fixed fallback if zero. On this event normalization at most doubles the error and the maximum union error equals TV. Rounding by largest remainders to a histogram of total $`\lceil 2d/\varepsilon\rceil`$ adds at most $`\varepsilon/4`$ in TV, with $`O(d\log(1/\varepsilon))`$ bits by counting histograms.

All costs above are worst expectations except for the stated deterministic final round. Hard bounds of the same orders can be imposed by aborting after a sufficiently large multiple of the expected bound for each nonzero stage. To keep the first cap exactly $x$, first increase $`C_0,C_*`$ by that fixed factor. Markov and a union bound absorb the two abort probabilities within the error allowance. No independence across the two stages is required.
